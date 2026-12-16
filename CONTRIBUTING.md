# Contributing

Thank you for adding to the list.

## What belongs here

- A skill, plugin, MCP server, tool or UI kit that helps people who work with coding agents.
- Public on GitHub, with a README that says how to install it.
- Maintained, and something you have used. Your own project is welcome; say that it is yours.

## Add a project

1. Fork the repository and make a branch.
2. Add an entry to `items` in `catalog.json`:

   ```json
   {
     "slug": "my-thing",
     "type": "skill",
     "topic": "Coding",
     "name": "My thing",
     "by": "github-owner",
     "license": "MIT",
     "summary": "One or two plain sentences, up to 160 characters.",
     "repo": "https://github.com/github-owner/my-thing",
     "install": "npx skills add github-owner/my-thing",
     "stars": null
   }
   ```

   `type` is `skill`, `plugin`, `mcp` or `ui`. Reuse an existing `topic` if one fits.
3. Run `python3 scripts/check.py --write` to update the README, then `python3 scripts/check.py`.
4. Open a pull request. One project per pull request.

## Install commands

People's agents run these, so they are read closely.

- Copy the command from the project's own README or official docs.
- One command per line, separated with `\n`. Only `claude plugin`, `claude mcp add`, `npx` and `npm install` are accepted.
- No pipes, chaining, redirects, `curl | sh`, tokens or keys.

## Remove or fix

Open a pull request or an issue if a project is abandoned, unsafe or described wrongly. Authors may ask for their project to be removed.
