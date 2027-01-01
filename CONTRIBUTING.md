# Contributing

Thank you for adding to the list.

## What belongs here

- A skill, plugin, MCP server, tool or UI kit that helps people who work with coding agents.
- Public on GitHub, with a README that says how to install it.
- Maintained, and something you have used. Your own project is welcome; say that it is yours.
- Paid services with closed source are allowed if the entry says so. Put it in the `summary`, such as "Paid hosted service, closed source". If the repository only holds docs or setup files, `license` must describe the service too, such as `Proprietary service, MIT docs`.

## The easy way

[Fill in the form](https://github.com/bishrulhaq/pluginmeadow/issues/new?template=suggest.yml). A check replies on the issue and says what to fix, if anything. Once a person approves it, the pull request is made for you, with you as co-author.

## Add a project by pull request

1. Fork the repository and make a branch.
2. Add one file, `items/my-thing.json`, named after its `slug`:

   ```json
   {
     "slug": "my-thing",
     "type": "skill",
     "topic": "Coding",
     "tags": ["testing", "browser"],
     "name": "My thing",
     "by": "github-owner",
     "license": "MIT",
     "summary": "One or two plain sentences, up to 160 characters.",
     "repo": "https://github.com/github-owner/my-thing",
     "install": "npx skills add github-owner/my-thing",
     "needs": [],
     "added": "2026-12-31"
   }
   ```

   `type` is `skill`, `plugin`, `mcp` or `ui`. Reuse an existing `topic` if one fits. `added` is today's date. Add 1 to 4 `tags` (lowercase, such as `browser` or `react`), and reuse existing tags before inventing one. `needs` lists what using it involves: `key` (needs an API key or account), `hooks` (runs hooks), `local` (runs a program on your computer), `network` (sends your data out). Only list what the project's README or files show, and use `[]` if you checked and none apply. Optional: `next`, a step needed after installing (`{"say": "...", "run": "/setup"}`), and `try`, a harmless example request. Both must come from the project's own docs.
3. Run `python3 scripts/check.py`. Leave `catalog.json` and the list in `README.md` alone: they are built from `items/` after your pull request is merged, and star counts are filled in every week.
4. Open a pull request. One project per pull request.

## Install commands

People's agents run these, so they are read closely.

- Copy the command from the project's own README or official docs.
- One command per line, separated with `\n`. Only `claude plugin`, `claude mcp add`, `npx` and `npm install` are accepted.
- No pipes, chaining, redirects, `curl | sh`, tokens or keys.

## Other agents

A command that starts with `npx` or `npm` is taken to work with any agent. If `install` starts with `claude`, you can add `agents` with the commands the project gives for others:

```json
"agents": {
  "codex": "codex mcp add my-thing -- npx my-thing@latest",
  "cursor": "{\"mcpServers\": {\"my-thing\": {\"command\": \"npx\", \"args\": [\"my-thing@latest\"]}}}"
}
```

- `codex`: `codex plugin`, `codex mcp add` or `npx` commands.
- `cursor`: an `/add-plugin` or `npx` command, or the JSON for `.cursor/mcp.json`.
- `other`: an `npx` installer that asks which agent you use.

## Kits

`kits` in `list.json` are small sets for one job. To suggest one, add a `slug`, `name`, `summary` and the `tools` it holds.

## Remove or fix

Open a pull request or an issue if a project is abandoned, unsafe or described wrongly. Authors may ask for their project to be removed.
