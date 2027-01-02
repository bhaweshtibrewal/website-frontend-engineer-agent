# Changelog

All notable changes to Website frontend engineer are listed here. Versions follow semantic versioning.

## v0.5.3

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.5.2

- The page has a new title: "Website Frontend Engineer: see what your new website would lose before you switch". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.5.1

Fixes to `live_diff.py` and `finish_audit.mjs`, found by an independent review.

- Fixed: when a live page sent visitors to another site, `live_diff.py` followed and compared that page as if it were yours. It could say
  "Nothing is lost". A redirect to another host is named now and never followed. A live page that leads to another address is "Not compared".
- Fixed: `finish_audit.mjs` judged the page it landed on, such as a sign-in page, as the page you asked for. It reports `redirected` now
  and does not count the page as checked.
- Fixed: one broken link or odd structured data on the live site ended `live_diff.py` with an error and exit code 1, the code for "something
  would be lost".
- Fixed: a long row of numbers in a page kept `live_diff.py` busy for minutes and a page with an endless loop held `finish_audit.mjs` for
  ever. The audit gives up after 30 seconds and says so.
- Fixed: text of a page could clear your terminal or print lines that looked like the script's own. It stays on one line without hidden
  signs. Console messages stand in quotes.
- Changed: the audit looks for Playwright beside the script first, then in your project. The help says not to run it inside a downloaded
  project that you do not trust.

## v0.5.0

- New: `scripts/live_diff.py` compares a new site with the live one and lists what would be lost: pages, prices, legal text, forms, contact
  links, trackers and search settings. Python only. Tests and a sample site included.
- Fixed: `finish_audit.mjs` said that Playwright was not installed when it was installed in your project. It looks in the project first and
  uses an installed Chrome or Edge when Playwright has no browser of its own.
- Fixed: on a page with no dark theme it took a black page for granted and reported contrast failures that nobody sees. It reads the colour
  that the browser really paints. See-through layers and faded text are counted, colours such as oklch are read.
- Fixed: a page that answered 404, an empty list of addresses and text over a picture passed without a word. They are named now.
- New: `--theme-attr data-theme=dark` for sites with their own theme switch.
- `SKILL.md` is shorter and gives a first result before it asks anything.

## v0.4.0

- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.3.0

- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.1

- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `website-frontend-engineer-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
