"""Turn a suggestion made with the issue form into a file in items/, and check it.

Reads the issue from GITHUB_EVENT_PATH. Writes items/<slug>.json, comment.md (the reply on the
issue), commit.txt and pr.md. Exits with 1 if something needs fixing. The issue text comes from
strangers: it is only treated as data here and never reaches a shell.
"""
import datetime
import json
import os
import pathlib
import re
import subprocess
import sys
import urllib.error
import urllib.request

TYPES = {"Skill": "skill", "Plugin": "plugin", "MCP server or tool": "mcp", "UI kit": "ui"}
NEEDS = {"Needs an API key or account": "key", "Runs hooks": "hooks",
         "Runs a program on your computer": "local", "Sends your data out": "network"}
LABELS = ("Project link", "Name", "What it does", "Type", "Topic", "Tags", "Install command",
          "What using it involves", "Why it is good", "Is it yours?")
# Repository names that say nothing without their owner
GENERIC = {"skills", "skill", "agent-skills", "claude-skills", "plugins", "claude-plugins", "plugin", "mcp",
           "mcp-server", "ui", "tools", "claude", "claude-code"}
# Many plugins live in this one repository, so it may be listed more than once
SHARED = {"anthropics/claude-plugins-official"}


def read_form(body):
    """The answers by label. A label that shows up twice keeps its first answer."""
    parts = re.split(r"^### (" + "|".join(map(re.escape, LABELS)) + r")[ \t]*$", body.replace("\r\n", "\n"), flags=re.M)
    answers = {}
    for label, text in zip(parts[1::2], parts[2::2]):
        text = text.strip()
        answers.setdefault(label, "" if text == "_No response_" else text)
    return answers


def ask_github(path, accept="application/vnd.github+json"):
    """The answer as text. None means GitHub says there is no such thing."""
    headers = {"User-Agent": "pluginmeadow", "Accept": accept}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    try:
        with urllib.request.urlopen(urllib.request.Request("https://api.github.com/" + path, headers=headers), timeout=30) as r:
            return r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as error:
        if error.code in (404, 451):
            return None
        raise


def squash(text):
    return " ".join(text.split())


def quote(text):
    """Text from the issue, shown so that it cannot ping people or add links."""
    return "```text\n" + text.replace("`", "'") + "\n```"


def finish(problems, notes=(), item=None):
    if problems:
        text = ("Thank you. A few things need fixing before this can be added. "
                "Edit the issue text above and the check runs again.\n\n" + quote("\n".join(problems)))
    else:
        text = ("Thank you, this passes the automatic check. A person will read it next, "
                "and the pull request is made for you once it is approved.\n\n"
                + quote(json.dumps(item, indent=2, ensure_ascii=False)))
        if notes:
            text += "\n\nFor the reviewer:\n\n" + quote("\n".join(notes))
    pathlib.Path("comment.md").write_text(text + "\n", encoding="utf-8")
    print(text)
    sys.exit(1 if problems else 0)


with open(os.environ["GITHUB_EVENT_PATH"], encoding="utf-8") as f:
    issue = json.load(f)["issue"]
form = read_form(issue["body"] or "")

listed = [json.loads(p.read_text(encoding="utf-8")) for p in sorted(pathlib.Path("items").glob("[!.]*.json"))]
topics = sorted({i["topic"] for i in listed})
problems, notes = [], []

link = re.fullmatch(r"(?:https?://)?(?:www\.)?github\.com/([\w.-]+)/([\w.-]+?)(?:\.git)?/?(?:[/?#]\S*)?", form.get("Project link", ""))
if not link:
    finish(["Project link: give a GitHub link like https://github.com/owner/name"])
answer = ask_github(f"repos/{link[1]}/{link[2]}")
if answer is None:
    finish([f"Project link: GitHub has no public repository {link[1]}/{link[2]}"])
repo = json.loads(answer)
full_name, owner = repo["full_name"], repo["owner"]["login"]
if repo["archived"] or repo["disabled"]:
    problems.append("Project link: the repository is archived")
if full_name.lower() not in SHARED:
    problems += [f"Project link: already on the list as {i['name']}" for i in listed
                 if i["repo"].lower() == f"https://github.com/{full_name}".lower()]

name, summary = squash(form.get("Name", "")), squash(form.get("What it does", ""))
if not re.fullmatch(r"[^\[\]`|<>]{2,50}", name):
    problems.append("Name: 2 to 50 characters, without brackets, backticks or |")
if not re.fullmatch(r"[^\[\]`|<>]{10,160}", summary) or "://" in summary:
    problems.append(f"What it does: 10 to 160 characters of plain text, no links or brackets (now {len(summary)})")
if form.get("Type") not in TYPES:
    problems.append("Type: pick one of " + ", ".join(TYPES))
if form.get("Topic") not in topics:
    problems.append("Topic: pick one of " + ", ".join(topics))

tags = [re.sub(r"[\s_]+", "-", t.strip(" #`")).lower() for t in form.get("Tags", "").split(",") if t.strip()]
known = {t for i in listed for t in i.get("tags", [])}
if set(tags) - known:
    notes.append("New tags, not used on the list yet: " + ", ".join(sorted(set(tags) - known)))

install = "\n".join(squash(line) for line in form.get("Install command", "").split("\n")
                    if line.strip() and not line.strip().startswith("```"))
readme = squash(ask_github(f"repos/{full_name}/readme", "application/vnd.github.raw+json") or "")
notes += [f"Not found word for word in the project's README, look closely: {line}"
          for line in install.split("\n") if line and line not in readme]

ticked = re.findall(r"^- \[[xX]\] (.+?)\s*$", form.get("What using it involves", ""), flags=re.M)
license_id = (repo.get("license") or {}).get("spdx_id")
if license_id in (None, "NOASSERTION"):
    notes.append("GitHub does not recognise the licence, look it up by hand")
mine = form.get("Is it yours?", "").startswith("Yes")

slug = re.sub(r"[^a-z0-9]+", "-", repo["name"].lower()).strip("-")
taken = {i["slug"] for i in listed}
if not slug or slug in GENERIC or slug in taken:
    slug = re.sub(r"[^a-z0-9]+", "-", f"{owner}-{repo['name']}".lower()).strip("-")
if slug in taken or full_name.lower() in SHARED:
    slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
if not slug or slug in taken:
    problems.append("Name: another project already uses this name")

if problems:
    finish(problems)

item = {
    "slug": slug, "type": TYPES[form["Type"]], "topic": form["Topic"], "tags": tags, "name": name, "by": owner,
    "license": {None: "Not stated", "NOASSERTION": "See repo"}.get(license_id, license_id),
    "summary": summary, "repo": f"https://github.com/{full_name}", "install": install,
    "needs": [NEEDS[t] for t in ticked if t in NEEDS], "added": datetime.date.today().isoformat(),
}
path = pathlib.Path("items") / f"{slug}.json"
path.write_text(json.dumps(item, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
# The same rules as for a pull request
check = subprocess.run([sys.executable, "scripts/check.py"], capture_output=True, text=True)
if check.returncode:
    path.unlink()
    finish((check.stderr.strip() or "The check failed").split("\n"))

user = issue["user"]
pathlib.Path("commit.txt").write_text(
    f"Add {name}\n\nSuggested in #{issue['number']}\n\n"
    f"Co-authored-by: {user['login']} <{user['id']}+{user['login']}@users.noreply.github.com>\n", encoding="utf-8")
why = form.get("Why it is good", "")[:1000]
pathlib.Path("pr.md").write_text(
    f"Closes #{issue['number']}. Suggested by @{user['login']}{', who made it' if mine else ''}.\n\n"
    f"{item['repo']}\n\n{quote(why)}\n\n`scripts/check.py` passed before this pull request was opened.\n"
    + ("\nLook at:\n\n" + quote("\n".join(notes)) + "\n" if notes else ""), encoding="utf-8")
finish([], notes, item)
