"""Validate items/*.json and list.json, and build catalog.json and the list in README.md from them.

python3 scripts/check.py          check (used on pull requests)
python3 scripts/check.py --write  also rebuild catalog.json and README.md (a workflow does this on main)
"""
import datetime
import json
import pathlib
import re
import sys

FIELDS = {"slug", "type", "topic", "tags", "name", "by", "license", "summary", "repo", "install", "agents",
          "needs", "next", "try", "added"}
REQUIRED = ("slug", "type", "topic", "name", "by", "license", "summary", "repo", "install", "added")
COMMANDS = ("claude plugin marketplace add ", "claude plugin install ", "claude mcp add ",
            "npx ", "npm install ", "npm i ", "agent-browser install",
            "uvx mcp-for-blender install-addon")
# Commands for other agents. "other" is for an installer that asks which agent you use.
AGENTS = {
    "codex": ("codex plugin marketplace add ", "codex plugin add ", "codex mcp add ", "npx ",
              "uvx mcp-for-blender install-addon"),
    "cursor": ("/add-plugin ", "npx "),
    "other": ("npx ",),
}
# What using a project involves, as shown in the README
NEEDS = {"key": "needs a key or account", "hooks": "runs hooks", "local": "runs on your computer", "network": "sends data out"}
UNSAFE = r"[;&|`$<>\\]"
START, END = "<!-- list:start -->", "<!-- list:end -->"



def valid_date(text):
    try:
        return datetime.date.fromisoformat(text) <= datetime.date.today() + datetime.timedelta(days=1)
    except ValueError:
        return False


def plain(text):
    return isinstance(text, str) and 0 < len(text) <= 160 and not any(c in text for c in "|<>\n")


def valid_server(text):
    """Cursor has no install command for MCP servers, so its entry is the JSON for .cursor/mcp.json."""
    try:
        servers = json.loads(text)["mcpServers"]
        for server in servers.values():
            parts = [server["url"]] if set(server) == {"url"} else server["args"]
            known = server.get("url", "").startswith("https://") or (
                set(server) == {"command", "args"} and server["command"] in ("npx", "uvx"))
            if not known or any(not isinstance(p, str) or re.search(UNSAFE, p) for p in parts):
                return False
        return len(servers) == 1
    except (ValueError, KeyError, TypeError, AttributeError):
        return False


def load():
    """The items in the order the catalog already has, then new ones by date. Stars come from the weekly job."""
    with open("catalog.json", encoding="utf-8") as f:
        before = {item["slug"]: (place, item) for place, item in enumerate(json.load(f)["items"])}
    items, problems = [], []
    for path in sorted(pathlib.Path("items").glob("[!.]*")):
        try:
            item = json.loads(path.read_text(encoding="utf-8"))
        except ValueError as error:
            problems.append(f"{path}: not valid JSON: {error}")
            continue
        if not isinstance(item, dict) or path.name != f"{item.get('slug')}.json":
            problems.append(f"{path}: the file must be named after its slug, such as my-thing.json")
            continue
        if set(item) - FIELDS:
            problems.append(f"{path}: unknown fields: {', '.join(sorted(set(item) - FIELDS))}")
        old = before.get(item["slug"], (None, {}))[1]
        item["stars"] = old.get("stars") if old.get("repo") == item.get("repo") else None
        if old.get("updated") and old.get("repo") == item.get("repo"):
            item["updated"] = old["updated"]
        items.append(item)
    items.sort(key=lambda i: (0, before[i["slug"]][0], "") if i["slug"] in before else (1, 0, str(i.get("added")) + i["slug"]))
    return items, problems


with open("list.json", encoding="utf-8") as f:
    catalog = json.load(f)
catalog["items"], errors = load()
with open("README.md", encoding="utf-8") as f:
    readme = f.read()

slugs, installs = set(), {}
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
        if not line.startswith(COMMANDS) or re.search(UNSAFE, line):
            errors.append(f"{label}: install line not allowed: {line}")
    if not valid_date(item["added"]):
        errors.append(f"{label}: added must be a date like 2026-12-31, not in the future")
    if "needs" not in item:
        errors.append(f"{label}: add needs, or [] if you checked and it needs nothing")
    elif not isinstance(item["needs"], list) or any(n not in NEEDS for n in item["needs"]):
        errors.append(f"{label}: needs may only hold key, hooks, local, network")
    if "updated" in item and not valid_date(item["updated"]):
        errors.append(f"{label}: updated must be a date like 2026-12-31, not in the future")
    tags = item.get("tags")
    if (not isinstance(tags, list) or not 1 <= len(tags) <= 4
            or any(not isinstance(t, str) or not re.fullmatch(r"[a-z0-9-]{2,24}", t) for t in tags)):
        errors.append(f"{label}: give 1 to 4 tags, using a-z, 0-9 and hyphens")
    step = item.get("next")
    if step is not None and (not isinstance(step, dict) or not set(step) <= {"say", "run"}
            or not plain(step.get("say")) or ("run" in step and not re.fullmatch(r"/[\w:-]+( [\w.-]+)*", str(step["run"])))):
        errors.append(f"{label}: next needs a plain 'say' and, if given, one slash command as 'run'")
    if "try" in item and not plain(item["try"]):
        errors.append(f"{label}: try must be one plain line, up to 160 characters")
    for agent, command in item.get("agents", {}).items():
        if agent not in AGENTS or not isinstance(command, str):
            errors.append(f"{label}: agents may only hold {', '.join(AGENTS)}")
        elif not (agent == "cursor" and valid_server(command)):
            for line in command.split("\n"):
                if not line.startswith(AGENTS[agent]) or re.search(UNSAFE, line):
                    errors.append(f"{label}: {agent} line not allowed: {line}")

kit_slugs = [kit["slug"] for kit in catalog["kits"]]
if len(kit_slugs) != len(set(kit_slugs)):
    errors.append("kits: a slug is used twice")
for kit in catalog["kits"]:
    unknown = [slug for slug in kit["tools"] if slug not in slugs]
    if unknown or len(kit["tools"]) < 2:
        errors.append(f"kit {kit['slug']}: needs two or more listed projects, unknown: {', '.join(unknown) or 'none'}")

projects = {i["slug"]: i for i in catalog["items"] if not [k for k in REQUIRED if not i.get(k)]}


def link(slug):
    return f"[{projects[slug]['name']}]({projects[slug]['repo']})" if slug in projects else slug


def row(item):
    needs = ", ".join(text for need, text in NEEDS.items() if need in item.get("needs", []))
    note = f"<br><sub>{needs[0].upper() + needs[1:]}</sub>" if needs else ""
    return f"| {link(item['slug'])}<br><sub>by {item['by']}</sub> | {item['summary']}{note} | {item['topic']} | {item['license']} |"


groups = {title: [i for i in projects.values() if i["type"] == key] for key, title in catalog["types"].items()}
jump = [f"[{title}](#{title.lower().replace(' ', '-')}) ({len(items)})" for title, items in groups.items()]
lines = [" · ".join(["[Kits](#kits)"] + jump), "",
         "### Kits", "", "Small sets that work well together.", "", "| You want to | Use these |", "| --- | --- |"]
lines += [f"| **{kit['name']}**<br><sub>{kit['summary']}</sub> | {', '.join(link(slug) for slug in kit['tools'])} |" for kit in catalog["kits"]]
lines.append("")
for title, items in groups.items():
    lines += [f"### {title}", "", "| Project | What it does | Topic | Licence |", "| --- | --- | --- | --- |"]
    lines += [row(item) for item in items]
    lines += ["", "<sub>[Back to the list](#the-list)</sub>", ""]
head, rest = readme.split(START)
updated = head + START + "\n" + "\n".join(lines) + END + rest.split(END)[1]

if errors:
    sys.exit("\n".join(errors))
if "--write" in sys.argv:
    with open("catalog.json", "w", encoding="utf-8") as f:
        json.dump(catalog, f, indent=2, ensure_ascii=False)
        f.write("\n")
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(updated)
print(f"{len(slugs)} projects OK")
