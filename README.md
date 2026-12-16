# Workbench

A hand-picked list of skills, plugins, MCP servers and UI kits for coding agents. Browse it at [bishrulhaq.com/workbench](https://bishrulhaq.com/workbench).

## Let your agent set it up

Paste this into Claude Code or another agent:

```
Read https://raw.githubusercontent.com/bishrulhaq/workbench/main/AGENT.md and help me choose and set up tools.
```

## Add a project

Add an entry to `items` in `catalog.json`. The site picks it up within ten minutes, with no deploy.

```json
{
  "slug": "my-thing",
  "type": "skill",
  "name": "My thing",
  "by": "github-owner",
  "license": "MIT",
  "summary": "One or two plain sentences.",
  "repo": "https://github.com/github-owner/my-thing",
  "install": "the command from its README"
}
```

All projects belong to their authors and carry their own licences. Nothing is copied here; the list only links to them.
