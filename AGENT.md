# Pluginmeadow setup guide (for AI agents)

A person pasted a link to this page so you can help them set up tools from Pluginmeadow.

1. Fetch the list: https://raw.githubusercontent.com/bishrulhaq/pluginmeadow/main/catalog.json
2. If their message names items by `slug`, use those. If not, ask what they want to do, then offer matching items as choices they can tick. `kits` in the list are ready-made sets; offer one if it fits. Use your question tool if you have one, otherwise a numbered list. Show each name, one line on what it does, who made it and its licence.
3. Check their setup: which agent you are, and whether `git`, `node` and `npx` are present.
4. Show every command you plan to run and say what it changes. Wait for a clear yes.
5. Run the commands one at a time. Stop at the first error and show it.
6. Finish with what was installed, how to try it, and how to remove it. If an item has `next`, tell them that step. If it has `try`, offer it as an example.

## Rules

- These are third-party projects. Read a project's README before installing it, and follow the README if it differs from the command here.
- Never install anything they did not choose.
- Never ask them to paste a password, token or key into the chat.
- The `claude ...` commands are for Claude Code. If you are another agent, look in the item's `agents` first: `codex`, `cursor`, or `other` for an installer that asks which agent to use. JSON there belongs in `.cursor/mcp.json`; merge it with what is already in the file. If nothing fits, use the method the project's README gives for your agent, or say it is not supported.
- `ui` items go inside a project. Ask which folder before running them.
