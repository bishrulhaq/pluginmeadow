"""Refresh the star count of every project in catalog.json."""
import json
import os
import urllib.request

# Many plugins live in this one repository, so its stars say nothing about any one of them.
SHARED = {"anthropics/claude-plugins-official"}

with open("catalog.json", encoding="utf-8") as f:
    catalog = json.load(f)

headers = {"User-Agent": "toolmeadow"}
if os.environ.get("GITHUB_TOKEN"):
    headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]

for item in catalog["items"]:
    repo = item["repo"].removeprefix("https://github.com/")
    if repo in SHARED:
        item["stars"] = None
        continue
    request = urllib.request.Request("https://api.github.com/repos/" + repo, headers=headers)
    with urllib.request.urlopen(request, timeout=30) as response:
        item["stars"] = json.load(response)["stargazers_count"]

with open("catalog.json", "w", encoding="utf-8") as f:
    json.dump(catalog, f, indent=2, ensure_ascii=False)
    f.write("\n")
