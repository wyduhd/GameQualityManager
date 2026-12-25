"""Generate the README release history from Git. Only --publish writes upstream."""
import argparse
from datetime import datetime, timedelta, timezone
from html import escape
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import quote

START = "<!-- versions:start -->"
END = "<!-- versions:end -->"
BOT = "41898282+github-actions[bot]@users.noreply.github.com"
SYNC = "chore: 同步 README 版本记录"
ZONE = timezone(timedelta(hours=8))
NOTES = Path(__file__).with_name("version_notes.json")


def git(*args):
    result = subprocess.check_output(["git", *args])
    return result.decode("utf-8", errors="replace").rstrip("\n")


def commits():
    """Append side-branch commits at their first merge, preserving earlier numbers."""
    for row in git("log", "--reverse", "--first-parent", "--format=%H %P", "HEAD").splitlines():
        sha, *parents = row.split()
        if len(parents) > 1:
            yield from git("rev-list", "--reverse", "--topo-order",
                           parents[0] + ".." + sha).splitlines()
        else:
            yield sha


def changes(sha):
    # -z keeps Unicode, tabs and newlines in filenames intact. Compare merges to parent 1.
    parent = git("show", "-s", "--format=%P", sha).split()
    revs = [parent[0], sha] if parent else [sha]
    raw = git("diff-tree", "-r", "--root", "--no-commit-id", "--no-renames",
              "--name-status", "-z", *revs)
    fields = raw.split("\0")
    return dict(zip(fields[1::2], fields[::2]))


def bump(version, subject, body, files):
    major, minor, patch = version
    if re.match(r"^[\w-]+(?:\([^)]*\))?!:", subject) or re.search(
            r"^BREAKING[ -]CHANGE:", body, re.M):
        return major + 1, 0, 0
    feature = re.match(r"^feat(?:\([^)]*\))?:", subject, re.I)
    new_topic = any(status == "A" and path.startswith(("docs/", "templates/"))
                    for path, status in files.items())
    if feature or new_topic:
        return major, minor + 1, 0
    return major, minor, patch + 1


def versions():
    """Index both annotated and lightweight tags, without moving existing tags."""
    tagged = {}
    names = set()
    refs = git("for-each-ref", "--format=%(refname:strip=2) %(objectname) %(*objectname)",
               "refs/tags/v*")
    for row in refs.splitlines():
        name, *objects = row.split()
        if re.fullmatch(r"v\d+\.\d+\.\d+", name):
            sha = objects[-1]
            if sha in tagged:
                raise ValueError(f"同一提交存在多个三段版本标签 {sha}")
            tagged[sha] = name
            names.add(name)
    return tagged, names


def text(value):
    # Treat commit messages and paths as text in Markdown tables and HTML summaries.
    value = escape(" ".join(value.split()), quote=False)
    return re.sub(r"[\\|`\[\]*_~!@]", lambda m: f"&#{ord(m[0])};", value)


def section_names(sha, path):
    """Find the nearest section for edited lines, including edits below unchanged titles."""
    diff = git("show", "--format=", "--first-parent", "--no-renames",
               "-U0", sha, "--", ":(literal)" + path)
    offsets = set()
    for start, count in re.findall(r"^@@ -[0-9,]+ \+(\d+),?(\d*) @@", diff, re.M):
        start = max(1, int(start))
        offsets.update(range(start, start + max(1, int(count or 1))))
    lines = git("show", f"{sha}:{path}").splitlines()
    headings = {}
    section = ""
    in_code = False
    for i, line in enumerate(lines, 1):
        if line.startswith(("```", "~~~")):
            in_code = not in_code
        if not in_code and re.match(r"^#{1,3} +", line):
            section = line.lstrip("# ")
        if i in offsets and section:
            headings[section] = None
    return "、".join(list(headings)[:3])[:110]


def file_rows(sha, files, notes, project, title):
    rows = []
    for path in dict.fromkeys([*notes, *files]):
        if path not in files:
            continue
        code = files[path]
        action = {"A": "新增", "D": "删除", "T": "类型变更"}.get(code, "更新")
        label, detail = notes.get(path, (path, ""))
        if not detail:
            stats = git("show", "--format=", "--numstat", "--first-parent",
                        "--no-renames", sha, "--", ":(literal)" + path)
            counts = stats.split("\t", 2)
            if len(counts) == 3 and counts[0].isdigit():
                detail = f"增加 {counts[0]} 行，移除 {counts[1]} 行。"
            else:
                detail = "在提交差异中查看文件变动。"
            sections = section_names(sha, path) if code != "D" and path.lower().endswith(".md") else ""
            detail = (sections or title) + "。" + detail
        ref = git("rev-parse", sha + "^1") if code == "D" else sha
        link = f"{project}/blob/{ref}/{quote(path)}"
        rows.append(f"| [{text(label)}]({link}) | {action} | {text(detail)} |")
    if not rows:
        rows.append(f"| [提交记录]({project}/commit/{sha}) | 记录 | 没有文件差异。 |")
    return rows


def generate(project):
    manual = json.loads(NOTES.read_text(encoding="utf-8"))
    tagged, names = versions()
    previous = (0, 0, 0)
    pending, history = {}, []
    for sha in commits():
        epoch, email, subject, body = git(
            "show", "-s", "--format=%ct%x00%ce%x00%s%x00%b", sha
        ).split("\0", 3)
        files = changes(sha)
        if email == BOT and subject == SYNC and files == {"README.md": "M"}:
            continue

        if sha in tagged:
            name = tagged[sha]
            number = tuple(map(int, name[1:].split(".")))
            if number <= previous:
                raise ValueError(f"版本顺序冲突，保留已有标签 {name}")
        else:
            number = bump(previous, subject, body, files)
            name = "v" + ".".join(map(str, number))
            if name in names:
                raise ValueError(f"标签已由其他提交使用 {name}")
            pending[name] = sha
        previous = number

        entry = manual.get(sha, {})
        notes = dict(entry.get("files", {}))
        for row in body.splitlines():
            if row.startswith("Change: "):
                parts = [v.strip() for v in row[8:].split("|", 2)]
                if len(parts) == 3 and all(parts):
                    notes[parts[0]] = parts[1:]
        title = re.sub(r"^[\w-]+(?:\([^)]*\))?!?:\s*", "", subject) or "提交记录"
        title = entry.get("title", title)
        rows = file_rows(sha, files, notes, project, title)
        title = text(title)
        stamp = datetime.fromtimestamp(int(epoch), ZONE)
        summary = (f"| [**{name}**]({project}/tree/{name}) | "
                   f"[`{sha[:7]}`]({project}/commit/{sha}) | "
                   f"{stamp:%Y-%m-%d} | {stamp:%H:%M:%S} | {title} |")
        details = [f"<summary><strong>{name}</strong>　{title}</summary>", "",
                   "| 文档或文件 | 操作 | 核心内容 |", "| --- | --- | --- |", *rows,
                   "", "</details>", ""]
        history.append((name, summary, details))

    history.reverse()
    block = [f"**当前版本 [{history[0][0]}]({project}/tree/{history[0][0]})**", "",
             "| 版本 | 提交 | 提交日期 | 时间（UTC+8） | 变更主题 |",
             "| --- | --- | --- | --- | --- |",
             *(v[1] for v in history), "", "### 各版本变更清单", ""]
    for i, (_, _, details) in enumerate(history):
        block.extend(["<details open>" if i == 0 else "<details>", *details])
    return "\n".join(block), pending

def update(project, publish=False):
    if git("rev-parse", "--is-shallow-repository") != "false":
        raise ValueError("需要完整 Git 历史和版本标签")
    if publish and (git("branch", "--show-current") != "main" or
                    git("status", "--porcelain", "--untracked-files=no")):
        raise ValueError("发布前需在 main 分支，且已跟踪文件无未提交改动")

    readme = Path("README.md")
    original = readme.read_text(encoding="utf-8")
    if original.count(START) != 1 or original.count(END) != 1 or original.index(START) > original.index(END):
        raise ValueError("README 中的版本区标记缺失或重复")
    block, pending = generate(project)
    updated = original.split(START)[0] + START + "\n\n" + block + "\n" + END + original.split(END)[1]
    if updated != original:
        readme.write_text(updated, encoding="utf-8")
    for name, sha in pending.items():
        print(name, sha)
    if not publish or (updated == original and not pending):
        return
    if updated != original:
        git("add", "--", "README.md")
        git("-c", "user.name=github-actions[bot]", "-c", "user.email=" + BOT,
            "commit", "-m", SYNC, "--", "README.md")
    # Publish tags and the index together. A racing writer can never be overwritten.
    refs = [f"{sha}:refs/tags/{name}" for name, sha in pending.items()]
    git("push", "--atomic", "origin", "HEAD:refs/heads/main", *refs)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--publish", action="store_true", help="提交版本区并推送到 origin/main")
    args = parser.parse_args()
    update("https://github.com/wyduhd/GameQualityManager", args.publish)
