<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Website Frontend Engineer Agent: See what your new site would lose before it replaces the live one. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Website Frontend Engineer: see what your new website would lose before you switch

AI website builder agent: an AI agent skill for any AI assistant or agent.

<h3>See what your new site would lose before it replaces the live one.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.3" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/website-frontend-engineer-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of live_diff.py on an invented site: the new version lost a page, a price and a line of legal text and hides from Google." width="100%"></picture></p>

</div>

**Website Frontend Engineer Agent** is a free, open-source AI agent skill. It builds marketing site pages from a component kit with light and dark tones, accessible motion, share images and search metadata, then audits the whole site. It works in any AI assistant or agent that loads the open Agent Skills format, local agents included (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>Each loss comes with its repair</h3>

<img align="right" src="assets/row-1.svg" alt="Each loss comes with its repair: quoted from the worked example" width="470">

You read in plain words what a line costs you and how to put it right.

<br clear="all">

<h3>Readable on a phone, in light and in dark</h3>

<img align="right" src="assets/row-2.svg" alt="Readable on a phone, in light and in dark: quoted from the worked example" width="470">

A real browser measures contrast and width on each page you name, at two sizes.

<br clear="all">

<h3>The page does not jump as it loads</h3>

<img align="right" src="assets/row-3.svg" alt="The page does not jump as it loads: quoted from the worked example" width="470">

It measures speed on a phone before and after, so a change that makes the layout shift is caught and fixed.

<br clear="all">

<h3>Forms built for a phone first</h3>

<img align="right" src="assets/row-4.svg" alt="Forms built for a phone first: quoted from the worked example" width="470">

One column, the right keyboard for each field and only the fields you need.

<br clear="all">

**What it won't do:** screens inside an app (use the [App Frontend Engineer Agent](https://github.com/bhaweshtibrewal/app-frontend-engineer-agent)), robots, sitemap and llms.txt (use the [SEO Implementation Engineer Agent](https://github.com/bhaweshtibrewal/seo-implementation-engineer-agent)) or moving a site to a new platform (use the [Website Migration Specialist Agent](https://github.com/bhaweshtibrewal/website-migration-specialist-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

**The new site looks better. What did it lose?** Before you publish, one command compares it with the site that is live now:

```text
$ python3 scripts/live_diff.py --live scripts/sample-site/live --new scripts/sample-site/new
STOP /glaze-calculator: gone: the new site answers 404. Bring it back or set a redirect
STOP /: noindex is on: Google takes this page out
STOP /pricing: prices differ. Only live: $29. Only new: $19
STOP /privacy: legal text differs: 1 line(s) gone, 1 line(s) new
4 pages compared, taken from the folder. STOP 6, LOOK 5.
DO NOT PUBLISH YET.
```

Shortened, with an invented site. It works with two addresses or with a folder of built pages, needs only Python and changes nothing.
Differences you wanted go into a file, so they stay visible. Run it inside `skills/website-frontend-engineer-agent/`.

The skill walks the agent through a full page build and check:

1. **Set up.** Fresh branch, run the site, shoot the current page at two widths in each tone.
2. **Build with the kit.** Kit components, shared calls to action, phone-first lead forms.
3. **Both tones.** Light and dark overrides with their state rules, contrast computed on every ground.
4. **Motion and charts.** Settled frame under reduced motion, pause off screen, capped pixel ratio.
5. **Search and share.** Canonical, title, description, share image and honest structured data.
6. **Finish audit.** Contrast, tone leftovers, overflow and console errors on every page.
7. **Performance budget.** Core Web Vitals targets, image and font rules and a third-party script budget.
8. **Finish audit script.** `finish_audit.mjs` checks two widths in both tones with the Playwright of your project. It works with a
   theme switch too and says which texts it could not judge. An address that leads to another page is named, not judged. Do not run it
   inside a downloaded project that you do not trust: Playwright is code of that folder.
9. **Page-builder rules.** Restyle, not rewrite; structure before design; hold changes on a branch.
10. **Hand back.** Files, counts, shots and audit results.
11. **Live check.** `live_diff.py` lists lost pages, prices, legal text, forms, trackers and search settings before you publish, each with
    its repair in `references/live-parity-and-status.md`.
12. **Self-setup.** On first use it reads `.crew/profile.md` and `.crew/website-frontend-engineer-agent.md`, detects
    what it can and asks at most 3 questions with defaults (never a secret, never over your edits).

The `references/` folder holds the finish audit, motion and chart rules, the search and share checklist, the
performance budget, page-builder rules and two worked examples. Both scripts are in `scripts/`.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/website-frontend-engineer-agent
cd website-frontend-engineer-agent/skills/website-frontend-engineer-agent
python3 scripts/live_diff.py --live scripts/sample-site/live --new scripts/sample-site/new
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/website-frontend-engineer-agent
```

It works in any AI assistant or agent that loads the open Agent Skills format. The routes are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any AI assistant or agent that speaks MCP with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
npx -y bhaweshtibrewal-crew --only website-frontend-engineer-agent
# the whole crew
npx -y bhaweshtibrewal-crew
```

Add the line as an MCP server in your assistant's settings. Setup lines for each kind of client are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

Install it and ask for a task. The first time, it looks for `.crew/profile.md` (facts every crew member shares) and
`.crew/website-frontend-engineer-agent.md` (this role's answers). If they are missing it detects what it can from your
project, asks at most 3 short questions after the first result and shows what it will save before saving it. Say
"skip" to use the defaults and get the task done now, or "reconfigure" later to change the answers. It never stores a
secret (only the name of an environment variable) and never overwrites a line you edited.

## How it works

1. The skill is one folder: `skills/website-frontend-engineer-agent/SKILL.md` plus 8 reference files that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is Markdown, one Python script (standard library) and one Node script that needs Playwright. No background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- "Nothing is lost" is said only with the line of the script behind it, with the number of pages compared and not compared.
- Never weaken a check to get it green. Change the page, or put the wanted difference into `accepted.txt` where everybody can see it.
- Taste is the founder's. `references/house-look-defaults.md` holds defaults that can each be switched off.
- You do not publish. The founder does, or says so for this one time.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "Build the new features section on the homepage from this design."
- "Port this prototype page into the site using our kit."
- "There are dark leftovers in the light theme. Find and fix them."
- "Audit the whole site for contrast, overflow and console errors before launch."
- "Add share images and structured data to the blog posts."

## Example prompts

```text
I rebuilt my site, it runs on localhost:3000. The old one is live. Can I publish, or do I lose something?
```

```text
Port the prototype at /prototype/features into the homepage features section using our kit. Keep the existing
components and hand back shots in both tones.
```

```text
Run a finish audit on the whole site at 1440 and 390 in light and dark. Report contrast, overflow and console errors.
```

```text
Add canonical tags, share images and structured data to every blog post page.
Run the finish audit script on the homepage and the pricing page, then fix what it finds.
Build the demo request form phone first and keep the homepage inside the performance budget.
```

</details>

<details>
<summary><b>Use it with any AI assistant or agent</b></summary>

## Use it with

Website Frontend Engineer Agent is one folder in the open Agent Skills format (`skills/website-frontend-engineer-agent/SKILL.md`), so any AI assistant or agent that loads that format can use it as a skill. This repo's CI checks the format with the Agent Skills validator.

| Where you work | How to add it |
| --- | --- |
| A coding agent that loads skills | Copy `skills/website-frontend-engineer-agent/` into `.agents/skills/` in the project or `~/.agents/skills/` for every project, or into the skills folder your agent's docs name |
| An assistant with a plugin marketplace | `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install website-frontend-engineer-agent@bhaweshtibrewal` |
| A chat assistant that takes skill uploads | Upload the folder, a `.zip` of it (ready on the [latest release](https://github.com/bhaweshtibrewal/website-frontend-engineer-agent/releases/latest)) or `SKILL.md` as a skill, with code execution on where it asks |
| A chat assistant without skills | Add `SKILL.md` to a project and ask it to follow the file |
| Any assistant that speaks MCP | Add `npx -y bhaweshtibrewal-crew --only website-frontend-engineer-agent` as an MCP server |
| A local agent on a local model | Copy the folder into the agent's skills folder, the same way as a coding agent |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions |

One copy into the shared `.agents/skills/` folder serves every agent that reads it:

```bash
git clone https://github.com/bhaweshtibrewal/website-frontend-engineer-agent
mkdir -p ~/.agents/skills && cp -R website-frontend-engineer-agent/skills/website-frontend-engineer-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. Some hosted assistants give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Website Frontend Engineer Agent?

Website Frontend Engineer Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It builds marketing site pages from a component kit with light and dark tones, accessible motion, share images and search metadata, then audits the whole site.

### Does Website Frontend Engineer Agent work with my AI assistant?

Yes. Website Frontend Engineer Agent is a skill in the open Agent Skills format, so any AI assistant or agent that loads `SKILL.md` folders can use it: coding agents, chat assistants that take skill uploads and local agents. One that does not load skills can follow `AGENTS.md`. Every route is under [Use it with](#use-it-with).

### Can Website Frontend Engineer Agent run with a local model?

Yes, through any local agent that loads skills. Copy the folder into `~/.agents/skills/` (or the folder that agent's docs name), then start the agent on a local model.

### How is Website Frontend Engineer Agent installed?

Run `npx skills add bhaweshtibrewal/website-frontend-engineer-agent`. The other routes are under [Install](#install): a plugin marketplace, a manual copy or `AGENTS.md`.

### Is Website Frontend Engineer Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install website-frontend-engineer-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/website-frontend-engineer-agent
/plugin install website-frontend-engineer-agent@website-frontend-engineer-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/website-frontend-engineer-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/website-frontend-engineer-agent
cp -R website-frontend-engineer-agent/skills/website-frontend-engineer-agent ~/.agents/skills/
```

For one project only, copy into `<project>/.agents/skills/` instead. An agent that reads skills from another folder names it in its docs.

### 5. Any other AI assistant or agent

Copy `skills/website-frontend-engineer-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The routes are
under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/website-frontend-engineer-agent/SKILL.md          the workflow (Agent Skills format)
skills/website-frontend-engineer-agent/references/       playbooks, templates and checklists
skills/website-frontend-engineer-agent/references/live-parity-and-status.md   reference
skills/website-frontend-engineer-agent/references/house-look-defaults.md   reference
skills/website-frontend-engineer-agent/scripts/          live_diff.py with a sample site, finish_audit.mjs
tests/                            standard-library tests: python3 -I tests/run_all.py
AGENTS.md                         the same workflow for other agents
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, tests, gitleaks
CHANGELOG.md                      release notes
assets/                           header, demo and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic: the video-study checks (post ids, view counts, captions) are off
gitleaks detect --source .
pip install skills-ref && agentskills validate skills/website-frontend-engineer-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/website-frontend-engineer-agent/issues/new?template=agent-got-it-wrong.yml&agent=Website%20Frontend%20Engineer%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/website-frontend-engineer-agent/edit/main/skills/website-frontend-engineer-agent/SKILL.md), change it and press the green button. GitHub makes
  your own copy and the pull request.
- **Suggest an agent we do not have:** [open the form](https://github.com/bhaweshtibrewal/ai-agents/issues/new?template=request-an-agent.yml).

Every report gets an answer or a fix within 15 days. [How it works, in one page](https://github.com/bhaweshtibrewal/ai-agents/blob/main/CONTRIBUTING.md).

## About the maker

Built by **Bhawesh Tibrewal**, an AI entrepreneur helping the world adapt to AI. His ventures:

- **[Xtarvrse](https://xtarvrse.com)**: starts and runs AI companies, one for each problem people face with AI.
- **[Quayutec](https://quayutec.com)**: one room where AI agents, tools and people work together.
- **[Xtarwall](https://xtarwall.com)**: agentic security for everything you ship.

Want help getting more from this skill, or a version tuned to your team? Connect with Bhawesh on
[LinkedIn](https://www.linkedin.com/in/bhaweshtibrewal), [GitHub](https://github.com/bhaweshtibrewal) or
[bhaweshtibrewal.com](https://bhaweshtibrewal.com).

## Licence

Apache License 2.0. See `LICENSE` and `NOTICE`. To cite this repo, use `CITATION.cff`.

Website Frontend Engineer Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
