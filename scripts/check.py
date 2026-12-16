"""Validate catalog.json and keep the list in README.md in step with it.

python3 scripts/check.py          check (used on pull requests)
python3 scripts/check.py --write  rewrite the list in README.md
"""
import json
import re
import sys

REQUIRED = ("slug", "type", "topic", "name", "by", "license", "summary", "repo", "install")
COMMANDS = ("claude plugin marketplace add ", "claude plugin install ", "claude mcp add ",
            "npx ", "npm install ", "npm i ", "agent-browser install")
START, END = "<!-- list:start -->", "<!-- list:end -->"

with open("catalog.json", encoding="utf-8") as f:
    catalog = json.load(f)
with open("README.md", encoding="utf-8") as f:
    readme = f.read()

errors, slugs, installs = [], set(), {}
for number, item in enumerate(catalog["items"], 1):
    label = item.get("slug") or f"item {number}"
    missing = [k for k in REQUIRED if not isinstance(item.get(k), str) or not item[k].strip()]
    if missing:
        errors.append(f"{label}: missing {', '.join(missing)}")
        continue
    if not re.fullmatch(r"[a-z0-9-]+", item["slug"]):
        errors.append(f"{label}: slug may only use a-z, 0-9 and hyphens")
    if item["slug"] in slugs:
        errors.append(f"{label}: slug is used twice")
    slugs.add(item["slug"])
    if item["type"] not in catalog["types"]:
        errors.append(f"{label}: unknown type {item['type']}")
    if not re.fullmatch(r"https://github\.com/[\w.-]+/[\w.-]+", item["repo"]):
        errors.append(f"{label}: repo must be https://github.com/owner/name")
    if len(item["summary"]) > 160 or any(c in item["summary"] + item["name"] for c in "|<>\n"):
        errors.append(f"{label}: keep the name and summary plain, summary up to 160 characters")
    if item["install"] in installs:
        errors.append(f"{label}: same install command as {installs[item['install']]}")
    installs[item["install"]] = label
    # People's agents run these lines, so only known installers and no shell tricks.
    for line in item["install"].split("\n"):
        if not line.startswith(COMMANDS) or re.search(r"[;&|`$<>\\]", line):
            errors.append(f"{label}: install line not allowed: {line}")

lines = []
for key, title in catalog["types"].items():
    lines += [f"### {title}", "", "| Project | What it does | Topic | Licence |", "| --- | --- | --- | --- |"]
    lines += [f"| [{i['name']}]({i['repo']}) by {i['by']} | {i['summary']} | {i['topic']} | {i['license']} |"
              for i in catalog["items"] if i.get("type") == key and not [k for k in REQUIRED if not i.get(k)]]
    lines.append("")
head, rest = readme.split(START)
updated = head + START + "\n" + "\n".join(lines) + END + rest.split(END)[1]

if "--write" in sys.argv:
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(updated)
elif updated != readme:
    errors.append("README.md is out of date: run python3 scripts/check.py --write")

if errors:
    sys.exit("\n".join(errors))
print(f"{len(slugs)} projects OK")
