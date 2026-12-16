<h1 align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.webp">
    <img src="assets/banner.webp" alt="Toolmeadow: good tools for coding agents, picked by people" width="100%">
  </picture>
</h1>

[![Check](https://github.com/bishrulhaq/toolmeadow/actions/workflows/check.yml/badge.svg)](https://github.com/bishrulhaq/toolmeadow/actions/workflows/check.yml)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

A community list of good skills, plugins, MCP servers and UI kits for coding agents. **Pull requests are welcome.** Browse it at [bishrulhaq.com/toolmeadow](https://bishrulhaq.com/toolmeadow).

## Let your agent set it up

Paste this into Claude Code or another agent:

```
Read https://raw.githubusercontent.com/bishrulhaq/toolmeadow/main/AGENT.md and help me choose and set up tools.
```

## The list

<!-- list:start -->
### Kits

Small sets that work well together.

- **Build a website:** Frontend Design, shadcn/ui, Impeccable, Playwright MCP
- **Make videos:** Remotion Skills, HyperFrames, MCP for Blender
- **Build a mobile app:** Figma MCP, Expo Skills, Supabase Skills, Context7
- **Add an AI chat:** assistant-ui, AI Elements, Vercel Agent Skills, Context7
- **Ship safer code:** Superpowers, Code Review, Security Guidance, Trail of Bits Skills
- **Research and write:** Last 30 Days, Anthropic Skills, Humanizer, Obsidian Skills

### Skills

| Project | What it does | Topic | Licence |
| --- | --- | --- | --- |
| [Superpowers](https://github.com/obra/superpowers) by obra | A full working method for coding agents: plan first, write tests, then review. | Coding | MIT |
| [Anthropic Skills](https://github.com/anthropics/skills) by anthropics | Anthropic's own skills, including Word, PDF, slides and spreadsheets. | Writing and research | Mixed, see repo |
| [Vercel Agent Skills](https://github.com/vercel-labs/agent-skills) by vercel-labs | Vercel's collection of skills for web and React work. | Coding | MIT |
| [Remotion Skills](https://github.com/remotion-dev/skills) by remotion-dev | Teaches your agent to make videos in React with Remotion. | Video and 3D | Not stated |
| [Humanizer](https://github.com/blader/humanizer) by blader | Removes the signs of AI writing from your text. | Writing and research | MIT |
| [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) by nextlevelbuilder | Design knowledge your agent can search while it builds screens. | Design | MIT |
| [Taste Skill](https://github.com/Leonxlnx/taste-skill) by Leonxlnx | Art direction and a browser check, to avoid the generic AI page look. | Design | MIT |
| [Last 30 Days](https://github.com/mvanhorn/last30days-skill) by mvanhorn | Researches what people said about a topic on Reddit, X, YouTube and more. | Writing and research | MIT |
| [HyperFrames](https://github.com/heygen-com/hyperframes) by heygen-com | Your agent writes HTML and renders it to MP4 video. | Video and 3D | Apache-2.0 |
| [Agent Skills by Addy Osmani](https://github.com/addyosmani/agent-skills) by addyosmani | Skills for each step of building software: spec, plan, build, test, review and ship. | Coding | MIT |
| [Skills by Emil Kowalski](https://github.com/emilkowalski/skills) by emilkowalski | Helps your agent make better choices about animation and interface design. | Design | MIT |
| [Diagram Design](https://github.com/cathrynlavery/diagram-design) by cathrynlavery | Draws clean diagrams for articles and docs, such as flowcharts and timelines. | Design | MIT |
| [Planning with Files](https://github.com/OthmanAdi/planning-with-files) by OthmanAdi | Keeps the plan in Markdown files, so work can continue after the chat is cleared. | Workflow | MIT |
| [Obsidian Skills](https://github.com/obsidianmd/obsidian-skills) by obsidianmd | Teaches your agent to work with Obsidian notes, Bases and Canvas files. | Writing and research | MIT |
| [Marketing Skills](https://github.com/coreyhaines31/marketingskills) by coreyhaines31 | Copywriting, SEO, analytics and growth skills for selling what you build. | Marketing | MIT |
| [Supabase Skills](https://github.com/supabase/agent-skills) by supabase | Supabase's own skills for its products and for good Postgres habits. | Coding | MIT |
| [Expo Skills](https://github.com/expo/skills) by expo | Official skills for building, shipping, upgrading and debugging Expo mobile apps. | Coding | MIT |

### Plugins

| Project | What it does | Topic | Licence |
| --- | --- | --- | --- |
| [Frontend Design](https://github.com/anthropics/claude-plugins-official) by anthropics | Helps Claude design interfaces that do not all look the same. | Design | Apache-2.0 |
| [Code Review](https://github.com/anthropics/claude-plugins-official) by anthropics | Reviews pull requests with several agents at once. | Coding | Apache-2.0 |
| [Caveman](https://github.com/JuliusBrussee/caveman) by JuliusBrussee | Shorter answers and smaller tool output, so you spend fewer tokens. | Workflow | Apache-2.0 |
| [Agents by wshobson](https://github.com/wshobson/agents) by wshobson | A large set of plugins, agents and skills. Pick only the ones you need. | Coding | MIT |
| [Claude HUD](https://github.com/jarrodwatts/claude-hud) by jarrodwatts | Shows context use, active tools, running agents and to-dos below your input. Run /hud after installing. | Workflow | MIT |
| [Compound Engineering](https://github.com/EveryInc/compound-engineering-plugin) by EveryInc | Brainstorm, plan, build and review, then write down what was learned for next time. | Coding | MIT |
| [Security Guidance](https://github.com/anthropics/claude-plugins-official) by anthropics | Checks the code Claude writes for security problems and warns about risky edits. | Security | Apache-2.0 |
| [Trail of Bits Skills](https://github.com/trailofbits/skills) by trailofbits | Security review plugins from an audit firm. This installs the one that reviews code changes. | Security | CC-BY-SA-4.0 |
| [Impeccable](https://github.com/pbakaus/impeccable) by pbakaus | Commands to critique, polish and audit the interfaces your agent builds. Run it in your project folder. | Design | Apache-2.0 |

### MCP and tools

| Project | What it does | Topic | Licence |
| --- | --- | --- | --- |
| [Playwright MCP](https://github.com/microsoft/playwright-mcp) by microsoft | Lets your agent drive a real browser: click, type and check pages. | Browser | Apache-2.0 |
| [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) by ChromeDevTools | Gives your agent the console, network and performance tools of Chrome. | Browser | BSD-3-Clause |
| [Context7](https://github.com/upstash/context7) by upstash | Pulls current library docs into the chat, so the code is not out of date. | Coding | MIT |
| [Desktop Commander](https://github.com/wonderwhy-er/DesktopCommanderMCP) by wonderwhy-er | Terminal control, file search and editing. It can run commands on your machine. | Workflow | MIT |
| [MCP for Blender](https://github.com/ahujasid/mcp-for-blender) by ahujasid | Control Blender from your agent. Needs the Blender add-on too, and runs code inside Blender. | Video and 3D | GPL-3.0 |
| [Agent Browser](https://github.com/vercel-labs/agent-browser) by vercel-labs | A browser your agent controls from the command line. | Browser | Apache-2.0 |
| [Notion MCP](https://github.com/makenotion/notion-mcp-server) by makenotion | Lets your agent search, read and edit your Notion pages. You sign in to Notion in the browser. | Workflow | MIT |
| [Figma MCP](https://github.com/figma/mcp-server-guide) by figma | Gives your agent the layout and styles of a Figma design. You sign in to Figma in the browser. | Design | Figma Developer Terms |

### UI kits

| Project | What it does | Topic | Licence |
| --- | --- | --- | --- |
| [shadcn/ui](https://github.com/shadcn-ui/ui) by shadcn-ui | Accessible components whose code lives in your project, yours to change. | Design | MIT |
| [Magic UI](https://github.com/magicuidesign/magicui) by magicuidesign | Animated components and effects for landing pages. | Design | MIT |
| [React Bits](https://github.com/DavidHDev/react-bits) by DavidHDev | Animated text, backgrounds and interactive pieces for React. | Design | MIT + Commons Clause |
| [daisyUI](https://github.com/saadeghi/daisyui) by saadeghi | Ready-made component classes and themes for Tailwind CSS. | Design | MIT |
| [HeroUI](https://github.com/heroui-inc/heroui) by heroui-inc | React components built on React Aria and Tailwind CSS, with keyboard and screen reader support. | Design | Apache-2.0 |
| [assistant-ui](https://github.com/assistant-ui/assistant-ui) by assistant-ui | React components for adding an AI chat to your app. | Coding | MIT |
| [AI Elements](https://github.com/vercel/ai-elements) by vercel | Vercel's chat and message components for AI apps, built on shadcn/ui. | Coding | Apache-2.0 |
| [coss ui](https://github.com/cosscom/ui) by cosscom | The design system of Cal.com. Built on Base UI, and you copy the code into your project. | Design | MIT |
<!-- list:end -->

## Contribute

Add your project, or one you use and rate. See [CONTRIBUTING.md](CONTRIBUTING.md). Not comfortable with a pull request? [Open a suggestion](https://github.com/bishrulhaq/toolmeadow/issues/new/choose).

## Licence

The list itself is [MIT](LICENSE). Every project on it belongs to its authors and carries its own licence. Nothing is copied here; the list only links to them.
