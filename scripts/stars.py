"""Refresh the star count of every project in catalog.json, and note the ones that are gone,
archived, moved or quiet for a year in problems.md."""
import datetime
import json
import os
import sys
import time
import urllib.error
import urllib.request

# Many plugins live in this one repository, so its stars say nothing about any one of them.
SHARED = {"anthropics/claude-plugins-official"}

with open("catalog.json", encoding="utf-8") as f:
    catalog = json.load(f)

headers = {"User-Agent": "pluginmeadow"}
if os.environ.get("GITHUB_TOKEN"):
    headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]

problems, seen = [], {}
quiet = (datetime.date.today() - datetime.timedelta(days=365)).isoformat()


def look_up(repo):
    """GitHub's record of the repository. None means GitHub says it is gone."""
    request = urllib.request.Request("https://api.github.com/repos/" + repo, headers=headers)
    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                return json.load(response)
        except urllib.error.HTTPError as error:
            if error.code in (404, 451):
                return None
            failure = error
        except OSError as error:
            failure = error
        time.sleep(5 * (attempt + 1))
    sys.exit(f"GitHub did not answer for {repo}: {failure}")


for item in catalog["items"]:
    repo = item["repo"].removeprefix("https://github.com/")
    if repo not in seen:
        seen[repo] = found = look_up(repo)
        if found is None:
            problems.append(f"- **{item['name']}**: {item['repo']} is gone or private")
        elif found["archived"] or found["disabled"]:
            problems.append(f"- **{item['name']}**: {item['repo']} is archived, so it gets no more fixes")
        elif found["full_name"].lower() != repo.lower():
            problems.append(f"- **{item['name']}**: moved to {found['html_url']}")
        elif found["pushed_at"][:10] < quiet:
            problems.append(f"- **{item['name']}**: no changes since {found['pushed_at'][:10]}")
    if repo in SHARED:
        item["stars"] = None
    elif seen[repo]:
        item["stars"] = seen[repo]["stargazers_count"]
        item["updated"] = seen[repo]["pushed_at"][:10]

# The workflow turns this file into an issue
if problems:
    with open("problems.md", "w", encoding="utf-8") as f:
        f.write("The weekly check found projects that need a look. Fix or remove their files in `items/`.\n\n")
        f.write("\n".join(problems) + "\n")
print("\n".join(problems) or f"{len(seen)} repositories OK")

with open("catalog.json", "w", encoding="utf-8") as f:
    json.dump(catalog, f, indent=2, ensure_ascii=False)
    f.write("\n")
