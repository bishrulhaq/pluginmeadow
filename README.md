<h1 align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="assets/banner-dark.webp">
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/banner.webp">
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark-moving.webp">
    <img src="assets/banner-moving.webp" alt="Pluginmeadow: good tools for coding agents, picked by people. Flowers sway in a meadow." width="100%">
  </picture>
</h1>

<p align="center">
  Skills, plugins, MCP servers and UI kits for Claude Code, Codex, Cursor and other coding agents.<br>
  Each entry shows its maker and licence, and says if it needs a key, runs hooks or sends data out.
</p>

<p align="center">
  <a href="https://pluginmeadow.com"><b>Browse the site</b></a> &nbsp;·&nbsp;
  <a href="#set-it-up-with-your-agent"><b>Set it up</b></a> &nbsp;·&nbsp;
  <a href="#the-list"><b>See the list</b></a> &nbsp;·&nbsp;
  <a href="https://github.com/bishrulhaq/pluginmeadow/issues/new?template=suggest.yml"><b>Add your project</b></a>
</p>

<p align="center">
  <a href="https://github.com/bishrulhaq/pluginmeadow/actions/workflows/check.yml"><img src="https://github.com/bishrulhaq/pluginmeadow/actions/workflows/check.yml/badge.svg" alt="Check"></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-7c3aed.svg" alt="PRs welcome"></a>
</p>

## Set it up with your agent

Paste this into Claude Code or another agent:

```
Read https://raw.githubusercontent.com/bishrulhaq/pluginmeadow/main/AGENT.md and help me choose and set up tools.
```

It asks what you want to do and suggests tools that fit. It shows you every command first and waits for your yes.

Rather pick them yourself? Tick the tools you want on [pluginmeadow.com](https://pluginmeadow.com) and copy one prompt.

<a href="https://pluginmeadow.com"><img src="assets/screenshot.webp" alt="Ready-made kits on the Pluginmeadow page, with two tools ticked" width="100%"></a>

## The list

<!-- list:start -->
[Kits](#kits) · [Skills](#skills) (30) · [Plugins](#plugins) (17) · [MCP and tools](#mcp-and-tools) (24) · [UI kits](#ui-kits) (16)

### Kits

Small sets that work well together.

| You want to | Use these |
| --- | --- |
| **Build a website**<br><sub>Design it, build it from ready parts, polish it and test it in a browser.</sub> | [Frontend Design](https://github.com/anthropics/claude-plugins-official), [shadcn/ui](https://github.com/shadcn-ui/ui), [Impeccable](https://github.com/pbakaus/impeccable), [Playwright MCP](https://github.com/microsoft/playwright-mcp) |
| **Make videos**<br><sub>Write videos in code and bring in 3D scenes.</sub> | [Remotion Skills](https://github.com/remotion-dev/skills), [HyperFrames](https://github.com/heygen-com/hyperframes), [MCP for Blender](https://github.com/ahujasid/mcp-for-blender) |
| **Build a mobile app**<br><sub>From a Figma design to an Expo app with a database, tested on a phone or simulator.</sub> | [Figma MCP](https://github.com/figma/mcp-server-guide), [Expo Skills](https://github.com/expo/skills), [Mobile MCP](https://github.com/mobile-next/mobile-mcp), [Supabase Skills](https://github.com/supabase/agent-skills), [Context7](https://github.com/upstash/context7) |
| **Add an AI chat**<br><sub>Chat screens for your app, with current docs at hand.</sub> | [assistant-ui](https://github.com/assistant-ui/assistant-ui), [AI Elements](https://github.com/vercel/ai-elements), [Vercel Agent Skills](https://github.com/vercel-labs/agent-skills), [Context7](https://github.com/upstash/context7) |
| **Ship safer code**<br><sub>Plan first, then review each change for bugs and security.</sub> | [Superpowers](https://github.com/obra/superpowers), [Code Review](https://github.com/anthropics/claude-plugins-official), [Security Guidance](https://github.com/anthropics/claude-plugins-official), [Trail of Bits Skills](https://github.com/trailofbits/skills) |
| **Research and write**<br><sub>Find what people say, write it up and keep it sounding human.</sub> | [Last 30 Days](https://github.com/mvanhorn/last30days-skill), [Anthropic Skills](https://github.com/anthropics/skills), [Humanizer](https://github.com/blader/humanizer), [Obsidian Skills](https://github.com/obsidianmd/obsidian-skills) |
| **Run a backend**<br><sub>A database, payments and error reports your agent can work with.</sub> | [Supabase MCP](https://github.com/supabase/mcp), [Stripe](https://github.com/stripe/ai), [Sentry](https://github.com/getsentry/plugin-claude), [Context7](https://github.com/upstash/context7) |
| **Work in a big codebase**<br><sub>Find code by symbol and structure, and keep the plan between chats.</sub> | [Serena](https://github.com/oraios/serena), [Codebase Memory](https://github.com/DeusData/codebase-memory-mcp), [Planning with Files](https://github.com/OthmanAdi/planning-with-files) |
| **Make long sessions last**<br><sub>Shorter replies, less tool output and a view of how full the context is.</sub> | [Caveman](https://github.com/JuliusBrussee/caveman), [Context Mode](https://github.com/mksglu/context-mode), [Claude HUD](https://github.com/jarrodwatts/claude-hud) |

### Skills

| Project | What it does | Topic | Licence |
| --- | --- | --- | --- |
| [Superpowers](https://github.com/obra/superpowers)<br><sub>by obra</sub> | A full working method for coding agents: plan first, write tests, then review.<br><sub>Runs hooks</sub> | Coding | MIT |
| [Anthropic Skills](https://github.com/anthropics/skills)<br><sub>by anthropics</sub> | Anthropic's own skills, including Word, PDF, slides and spreadsheets.<br><sub>Runs on your computer</sub> | Writing and research | Mixed, see repo |
| [Vercel Agent Skills](https://github.com/vercel-labs/agent-skills)<br><sub>by vercel-labs</sub> | Vercel's collection of skills for web and React work.<br><sub>Needs a key or account, runs on your computer, sends data out</sub> | Coding | MIT |
| [Remotion Skills](https://github.com/remotion-dev/skills)<br><sub>by remotion-dev</sub> | Teaches your agent to make videos in React with Remotion.<br><sub>Runs on your computer</sub> | Video and 3D | Not stated |
| [Humanizer](https://github.com/blader/humanizer)<br><sub>by blader</sub> | Removes the signs of AI writing from your text. | Writing and research | MIT |
| [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)<br><sub>by nextlevelbuilder</sub> | Design knowledge your agent can search while it builds screens.<br><sub>Runs on your computer</sub> | Design | MIT |
| [Taste Skill](https://github.com/Leonxlnx/taste-skill)<br><sub>by Leonxlnx</sub> | Art direction and a browser check, to avoid the generic AI page look.<br><sub>Runs hooks, runs on your computer</sub> | Design | MIT |
| [Last 30 Days](https://github.com/mvanhorn/last30days-skill)<br><sub>by mvanhorn</sub> | Researches what people said about a topic on Reddit, X, YouTube and more.<br><sub>Runs on your computer, sends data out</sub> | Writing and research | MIT |
| [HyperFrames](https://github.com/heygen-com/hyperframes)<br><sub>by heygen-com</sub> | Your agent writes HTML and renders it to MP4 video.<br><sub>Runs on your computer</sub> | Video and 3D | Apache-2.0 |
| [Agent Skills by Addy Osmani](https://github.com/addyosmani/agent-skills)<br><sub>by addyosmani</sub> | Skills for each step of building software: spec, plan, build, test, review and ship. | Coding | MIT |
| [Skills by Emil Kowalski](https://github.com/emilkowalski/skills)<br><sub>by emilkowalski</sub> | Helps your agent make better choices about animation and interface design. | Design | MIT |
| [Diagram Design](https://github.com/cathrynlavery/diagram-design)<br><sub>by cathrynlavery</sub> | Draws clean diagrams for articles and docs, such as flowcharts and timelines.<br><sub>Runs on your computer</sub> | Design | MIT |
| [Planning with Files](https://github.com/OthmanAdi/planning-with-files)<br><sub>by OthmanAdi</sub> | Keeps the plan in Markdown files, so work can continue after the chat is cleared.<br><sub>Runs hooks</sub> | Workflow | MIT |
| [Obsidian Skills](https://github.com/obsidianmd/obsidian-skills)<br><sub>by obsidianmd</sub> | Teaches your agent to work with Obsidian notes, Bases and Canvas files.<br><sub>Runs on your computer</sub> | Writing and research | MIT |
| [Marketing Skills](https://github.com/coreyhaines31/marketingskills)<br><sub>by coreyhaines31</sub> | Copywriting, SEO, analytics and growth skills for selling what you build.<br><sub>Runs on your computer</sub> | Business and career | MIT |
| [Supabase Skills](https://github.com/supabase/agent-skills)<br><sub>by supabase</sub> | Supabase's own skills for its products and for good Postgres habits.<br><sub>Needs a key or account, runs on your computer, sends data out</sub> | Backend and cloud | MIT |
| [Expo Skills](https://github.com/expo/skills)<br><sub>by expo</sub> | Official skills for building, shipping, upgrading and debugging Expo mobile apps.<br><sub>Needs a key or account, runs on your computer</sub> | Mobile | MIT |
| [Matt Pocock Skills](https://github.com/mattpocock/skills)<br><sub>by mattpocock</sub> | Small engineering skills for planning, testing, debugging and design that you can pick one at a time. | Coding | MIT |
| [Skills CLI](https://github.com/vercel-labs/skills)<br><sub>by vercel-labs</sub> | The npx skills tool, with a skill that helps your agent find and install other skills.<br><sub>Runs on your computer, sends data out</sub> | Workflow | MIT |
| [Google Skills](https://github.com/google/skills)<br><sub>by google</sub> | Google's own skills for its products and technologies, including Google Cloud.<br><sub>Needs a key or account, runs on your computer</sub> | Backend and cloud | Apache-2.0 |
| [Android Skills](https://github.com/android/skills)<br><sub>by android</sub> | Google's skills for Android development, following its current guidance.<br><sub>Runs on your computer</sub> | Mobile | Apache-2.0 |
| [Scientific Agent Skills](https://github.com/K-Dense-AI/scientific-agent-skills)<br><sub>by K-Dense-AI</sub> | A large library of skills for research work, from biology and chemistry to data analysis.<br><sub>Runs on your computer, sends data out</sub> | Writing and research | MIT |
| [Interface Skills](https://github.com/jakubkrehel/skills)<br><sub>by jakubkrehel</sub> | Skills that help your agent get interface details right, such as type, colour and motion. | Design | MIT |
| [Stitch Skills](https://github.com/google-labs-code/stitch-skills)<br><sub>by google-labs-code</sub> | Skills for designing with Google Stitch and turning the screens into code. Needs the Stitch MCP server.<br><sub>Needs a key or account, sends data out</sub> | Design | Apache-2.0 |
| [Archify](https://github.com/tt-a1i/archify)<br><sub>by tt-a1i</sub> | Turns an idea, plan or codebase into an interactive diagram or a one-page answer.<br><sub>Runs on your computer</sub> | Design | Apache-2.0 |
| [career-ops](https://github.com/career-ops-hq/career-ops)<br><sub>by career-ops-hq</sub> | Helps you job hunt: finds openings, scores how well they fit, adjusts your CV and tracks applications. You press submit.<br><sub>Runs on your computer, sends data out</sub> | Business and career | MIT |
| [Avoid AI Writing](https://github.com/conorbronsdon/avoid-ai-writing)<br><sub>by conorbronsdon</sub> | Finds wording that sounds machine-written and rewrites it, or only points it out if you prefer.<br><sub>Runs on your computer</sub> | Writing and research | MIT |
| [VibeSec](https://github.com/BehiSecc/VibeSec-Skill)<br><sub>by BehiSecc</sub> | Teaches your agent to spot and avoid common security holes while it builds or reviews a web app. | Security | Apache-2.0 |
| [HashiCorp agent skills](https://github.com/hashicorp/agent-skills)<br><sub>by hashicorp</sub> | Official guides for Terraform and Packer, tools that set up servers and cloud services from code.<br><sub>Runs on your computer</sub> | Backend and cloud | MPL-2.0 |
| [Qdrant skills](https://github.com/qdrant/skills)<br><sub>by qdrant</sub> | Official advice for Qdrant, a database that searches by meaning: setup, speed, scaling and upgrades. | Backend and cloud | Apache-2.0 |

<sub>[Back to the list](#the-list)</sub>

### Plugins

| Project | What it does | Topic | Licence |
| --- | --- | --- | --- |
| [Frontend Design](https://github.com/anthropics/claude-plugins-official)<br><sub>by anthropics</sub> | Helps Claude design interfaces that do not all look the same. | Design | Apache-2.0 |
| [Code Review](https://github.com/anthropics/claude-plugins-official)<br><sub>by anthropics</sub> | Reviews pull requests with several agents at once.<br><sub>Needs a key or account, sends data out</sub> | Coding | Apache-2.0 |
| [Caveman](https://github.com/JuliusBrussee/caveman)<br><sub>by JuliusBrussee</sub> | Shorter answers and smaller tool output, so you spend fewer tokens.<br><sub>Runs hooks</sub> | Workflow | Apache-2.0 |
| [Agents by wshobson](https://github.com/wshobson/agents)<br><sub>by wshobson</sub> | A large set of plugins, agents and skills. Pick only the ones you need. | Coding | MIT |
| [Claude HUD](https://github.com/jarrodwatts/claude-hud)<br><sub>by jarrodwatts</sub> | Shows context use, active tools, running agents and to-dos below your input. Run /hud after installing.<br><sub>Runs hooks, runs on your computer</sub> | Workflow | MIT |
| [Compound Engineering](https://github.com/EveryInc/compound-engineering-plugin)<br><sub>by EveryInc</sub> | Brainstorm, plan, build and review, then write down what was learned for next time.<br><sub>Runs on your computer</sub> | Coding | MIT |
| [Security Guidance](https://github.com/anthropics/claude-plugins-official)<br><sub>by anthropics</sub> | Checks the code Claude writes for security problems and warns about risky edits.<br><sub>Runs hooks, runs on your computer, sends data out</sub> | Security | Apache-2.0 |
| [Trail of Bits Skills](https://github.com/trailofbits/skills)<br><sub>by trailofbits</sub> | Security review plugins from an audit firm. This installs the one that reviews code changes. | Security | CC-BY-SA-4.0 |
| [Impeccable](https://github.com/pbakaus/impeccable)<br><sub>by pbakaus</sub> | Commands to critique, polish and audit the interfaces your agent builds. Run it in your project folder.<br><sub>Runs hooks, runs on your computer</sub> | Design | Apache-2.0 |
| [Skill Creator](https://github.com/anthropics/claude-plugins-official)<br><sub>by anthropics</sub> | Helps you write new skills, improve them and test how well they work.<br><sub>Runs on your computer</sub> | Workflow | Apache-2.0 |
| [Feature Dev](https://github.com/anthropics/claude-plugins-official)<br><sub>by anthropics</sub> | A step-by-step way to build a feature: read the code, design it, build it and review it. | Coding | Apache-2.0 |
| [Ponytail](https://github.com/DietrichGebert/ponytail)<br><sub>by DietrichGebert</sub> | Pushes your agent to write the least code that does the job.<br><sub>Runs hooks</sub> | Coding | MIT |
| [I Have ADHD](https://github.com/ayghri/i-have-adhd)<br><sub>by ayghri</sub> | Makes your agent put the answer first and keep replies easy to scan.<br><sub>Runs hooks</sub> | Workflow | MIT |
| [Claude-Mem](https://github.com/thedotmack/claude-mem)<br><sub>by thedotmack</sub> | Saves what your agent did and brings the useful parts back in later sessions.<br><sub>Runs hooks, runs on your computer, sends data out</sub> | Workflow | Apache-2.0 |
| [Context Mode](https://github.com/mksglu/context-mode)<br><sub>by mksglu</sub> | Keeps large tool output out of the context window, so long sessions last longer.<br><sub>Runs hooks, runs on your computer</sub> | Workflow | Elastic-2.0 |
| [Codex for Claude Code](https://github.com/openai/codex-plugin-cc)<br><sub>by openai</sub> | OpenAI's plugin to get a Codex review or hand it a task from Claude Code. Needs a Codex account.<br><sub>Needs a key or account, runs hooks, runs on your computer, sends data out</sub> | Coding | Apache-2.0 |
| [PM Skills](https://github.com/phuryn/pm-skills)<br><sub>by phuryn</sub> | Product management skills. This installs the one for discovery; the repo has more. | Business and career | MIT |

<sub>[Back to the list](#the-list)</sub>

### MCP and tools

| Project | What it does | Topic | Licence |
| --- | --- | --- | --- |
| [Playwright MCP](https://github.com/microsoft/playwright-mcp)<br><sub>by microsoft</sub> | Lets your agent drive a real browser: click, type and check pages.<br><sub>Runs on your computer</sub> | Browser | Apache-2.0 |
| [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp)<br><sub>by ChromeDevTools</sub> | Gives your agent the console, network and performance tools of Chrome.<br><sub>Runs on your computer, sends data out</sub> | Browser | BSD-3-Clause |
| [Context7](https://github.com/upstash/context7)<br><sub>by upstash</sub> | Pulls current library docs into the chat, so the code is not out of date.<br><sub>Needs a key or account, runs on your computer, sends data out</sub> | Docs and code search | MIT |
| [Desktop Commander](https://github.com/wonderwhy-er/DesktopCommanderMCP)<br><sub>by wonderwhy-er</sub> | Terminal control, file search and editing. It can run commands on your machine.<br><sub>Runs on your computer</sub> | Workflow | MIT |
| [MCP for Blender](https://github.com/ahujasid/mcp-for-blender)<br><sub>by ahujasid</sub> | Control Blender from your agent; it runs code inside Blender. Install uv first, then add the add-on: uvx mcp-for-blender install-addon<br><sub>Runs on your computer</sub> | Video and 3D | GPL-3.0 |
| [Agent Browser](https://github.com/vercel-labs/agent-browser)<br><sub>by vercel-labs</sub> | A browser your agent controls from the command line.<br><sub>Runs on your computer</sub> | Browser | Apache-2.0 |
| [Notion MCP](https://github.com/makenotion/notion-mcp-server)<br><sub>by makenotion</sub> | Lets your agent search, read and edit your Notion pages. You sign in to Notion in the browser.<br><sub>Needs a key or account, sends data out</sub> | Workflow | MIT |
| [Figma MCP](https://github.com/figma/mcp-server-guide)<br><sub>by figma</sub> | Gives your agent the layout and styles of a Figma design. You sign in to Figma in the browser.<br><sub>Needs a key or account, sends data out</sub> | Design | Figma Developer Terms |
| [GitHub MCP Server](https://github.com/github/github-mcp-server)<br><sub>by github</sub> | GitHub's official server for repositories, issues and pull requests. Needs a GitHub token.<br><sub>Needs a key or account, sends data out</sub> | Coding | MIT |
| [Serena](https://github.com/oraios/serena)<br><sub>by oraios</sub> | Lets your agent find and edit code by symbol, like an IDE does.<br><sub>Runs on your computer</sub> | Docs and code search | MIT and GPL-3.0 |
| [Supabase MCP](https://github.com/supabase/mcp)<br><sub>by supabase</sub> | Connects your agent to your Supabase projects. It can change data, so use a test project.<br><sub>Needs a key or account, sends data out</sub> | Backend and cloud | Apache-2.0 |
| [Sentry](https://github.com/getsentry/plugin-claude)<br><sub>by getsentry</sub> | Lets your agent read your Sentry errors and help fix them.<br><sub>Needs a key or account, sends data out</sub> | Backend and cloud | MIT |
| [Stripe](https://github.com/stripe/ai)<br><sub>by stripe</sub> | Stripe's own tools and skills for adding payments.<br><sub>Needs a key or account, runs hooks, sends data out</sub> | Backend and cloud | MIT |
| [Cloudflare MCP](https://github.com/cloudflare/mcp)<br><sub>by cloudflare</sub> | Cloudflare's server for working with its API. It can change your account.<br><sub>Needs a key or account, sends data out</sub> | Backend and cloud | Apache-2.0 |
| [Atlassian MCP](https://github.com/atlassian/atlassian-mcp-server)<br><sub>by atlassian</sub> | Atlassian's official server for Jira and Confluence.<br><sub>Needs a key or account, sends data out</sub> | Workflow | Apache-2.0 |
| [Firecrawl](https://github.com/firecrawl/firecrawl-mcp-server)<br><sub>by firecrawl</sub> | Searches, scrapes and crawls web pages. Needs a Firecrawl account for most uses.<br><sub>Needs a key or account, sends data out</sub> | Browser | MIT |
| [Exa](https://github.com/exa-labs/exa-mcp-server)<br><sub>by exa-labs</sub> | Web search and page fetching made for agents, through Exa's service.<br><sub>Sends data out</sub> | Writing and research | MIT |
| [Mobile MCP](https://github.com/mobile-next/mobile-mcp)<br><sub>by mobile-next</sub> | Lets your agent drive iOS and Android apps on simulators, emulators and real devices.<br><sub>Runs on your computer</sub> | Mobile | Apache-2.0 |
| [MobileBuild MCP](https://github.com/getsentry/MobileBuildMCP)<br><sub>by getsentry</sub> | Builds, runs and debugs iOS and macOS apps from your agent. Needs a Mac with Xcode.<br><sub>Runs on your computer</sub> | Mobile | MIT |
| [n8n MCP](https://github.com/czlonkowski/n8n-mcp)<br><sub>by czlonkowski</sub> | Helps your agent build and check n8n workflows. It can edit live workflows if you connect them.<br><sub>Runs on your computer</sub> | Workflow | MIT |
| [Codebase Memory](https://github.com/DeusData/codebase-memory-mcp)<br><sub>by DeusData</sub> | Indexes your code into a local graph, so your agent can look things up without reading every file.<br><sub>Runs on your computer</sub> | Docs and code search | MIT |
| [Leadsets](https://github.com/leadsets/leadsets-mcp)<br><sub>by leadsets</sub> | Paid hosted service, closed source, with a small free allowance. Searches B2B people and companies, enriches contacts, verifies emails and scrapes websites.<br><sub>Needs a key or account, sends data out</sub> | Business and career | Proprietary service, MIT docs |
| [aikstockdata](https://github.com/na77tech-creator/aikstockdata)<br><sub>by na77tech-creator</sub> | Korean stock data for AI agents: prior-day closes for 2,780 stocks and DART disclosures, no key. Data is for non-commercial use.<br><sub>Sends data out</sub> | Writing and research | MIT code, non-commercial data |
| [CorpusIQ](https://github.com/CorpusIQ/corpusiq-docs)<br><sub>by CorpusIQ</sub> | Paid hosted service, closed source, 30-day trial. Read-only access to 40+ business systems like QuickBooks, Stripe and GA4, with every answer citing its source.<br><sub>Needs a key or account, sends data out</sub> | Business and career | Proprietary |

<sub>[Back to the list](#the-list)</sub>

### UI kits

| Project | What it does | Topic | Licence |
| --- | --- | --- | --- |
| [shadcn/ui](https://github.com/shadcn-ui/ui)<br><sub>by shadcn-ui</sub> | Accessible components whose code lives in your project, yours to change. | Design | MIT |
| [Magic UI](https://github.com/magicuidesign/magicui)<br><sub>by magicuidesign</sub> | Animated components and effects for landing pages. | Design | MIT |
| [React Bits](https://github.com/DavidHDev/react-bits)<br><sub>by DavidHDev</sub> | Animated text, backgrounds and interactive pieces for React. | Design | MIT + Commons Clause |
| [daisyUI](https://github.com/saadeghi/daisyui)<br><sub>by saadeghi</sub> | Ready-made component classes and themes for Tailwind CSS. | Design | MIT |
| [HeroUI](https://github.com/heroui-inc/heroui)<br><sub>by heroui-inc</sub> | React components built on React Aria and Tailwind CSS, with keyboard and screen reader support. | Design | Apache-2.0 |
| [assistant-ui](https://github.com/assistant-ui/assistant-ui)<br><sub>by assistant-ui</sub> | React components for adding an AI chat to your app. | AI chat and voice | MIT |
| [AI Elements](https://github.com/vercel/ai-elements)<br><sub>by vercel</sub> | Vercel's chat and message components for AI apps, built on shadcn/ui. | AI chat and voice | Apache-2.0 |
| [coss ui](https://github.com/cosscom/ui)<br><sub>by cosscom</sub> | The design system of Cal.com. Built on Base UI, and you copy the code into your project. | Design | MIT |
| [Mantine](https://github.com/mantinedev/mantine)<br><sub>by mantinedev</sub> | A full React component library with hooks, forms and charts. | Design | MIT |
| [Chakra UI](https://github.com/chakra-ui/chakra-ui)<br><sub>by chakra-ui</sub> | Accessible React components for building web apps quickly. | Design | MIT |
| [shadcn-vue](https://github.com/unovue/shadcn-vue)<br><sub>by unovue</sub> | The Vue version of shadcn/ui: you copy the components into your project. | Design | MIT |
| [shadcn-svelte](https://github.com/huntabyte/shadcn-svelte)<br><sub>by huntabyte</sub> | The Svelte version of shadcn/ui: you copy the components into your project. | Design | MIT |
| [React Native Reusables](https://github.com/founded-labs/react-native-reusables)<br><sub>by founded-labs</sub> | shadcn/ui style components for React Native and Expo apps. | Mobile | MIT |
| [Cult UI](https://github.com/nolly-studio/cult-ui)<br><sub>by nolly-studio</sub> | Animated React components you add through the shadcn tool. | Design | MIT |
| [Prompt Kit](https://github.com/ibelick/prompt-kit)<br><sub>by ibelick</sub> | Ready parts for AI chat screens, such as inputs, messages and streaming text. | AI chat and voice | MIT |
| [ElevenLabs UI](https://github.com/elevenlabs/ui)<br><sub>by elevenlabs</sub> | Components for voice and audio apps, such as players, waveforms and voice buttons. | AI chat and voice | MIT |

<sub>[Back to the list](#the-list)</sub>
<!-- list:end -->

## Add a project

Made something good, or use something you rate? **[Fill in the form](https://github.com/bishrulhaq/pluginmeadow/issues/new?template=suggest.yml)**, no pull request needed.

1. You answer a few questions on GitHub.
2. A check replies in a minute or two and says if anything needs fixing.
3. A person reads it. Once it is approved, the pull request is made for you, with you as co-author.

Rather write the pull request yourself? See [CONTRIBUTING.md](CONTRIBUTING.md).

## Something wrong?

If a project here is abandoned or described wrongly, [open an issue](https://github.com/bishrulhaq/pluginmeadow/issues/new/choose). If it looks unsafe, [report it privately](SECURITY.md).

## Licence

The list itself is [MIT](LICENSE). Every project on it belongs to its authors and carries its own licence. Nothing is copied here; the list only links to them.
