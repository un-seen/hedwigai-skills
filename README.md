# hedwigai skills

[![skills.sh](https://skills.sh/b/un-seen/hedwigai-skills)](https://skills.sh/un-seen/hedwigai-skills)
[![mcptry](https://mcptry.com/badge/com.hedwigai/hedwigai)](https://mcptry.com/servers/com.hedwigai/hedwigai)
[![MCP Registry](https://img.shields.io/badge/MCP_Registry-com.hedwigai%2Fhedwigai-black)](https://registry.modelcontextprotocol.io/v0/servers?search=com.hedwigai/hedwigai)
[![Claude connector](https://img.shields.io/badge/Claude-connector-black)](https://claude.ai/directory/hedwigai)
[![Glama](https://img.shields.io/badge/Glama-hedwigai-black)](https://glama.ai/mcp/connectors/com.hedwigai/hedwigai)
[![mcp.so](https://img.shields.io/badge/mcp.so-hedwigai-black)](https://mcp.so/servers/hedwigai)
[![License](https://img.shields.io/github/license/un-seen/hedwigai-skills?color=black)](LICENSE)

**Notes your AI assistants share, with cited data.** Claude Code, Codex and Cursor save the decisions, figures and next steps that matter, and the next session starts from them. Every project's notes are a workbook you can open, correct and share. Skills for AI agents that turn questions about companies, markets and people into answers grounded in primary records — web traffic and Google rankings, leads and checked emails, hiring, raises, launches, social posts, SEC filings, FDA records, US customs shipments, rents, model prices — with a source cited for every claim. They also check the references in a thesis or paper.

They run on the [hedwigai MCP](https://claude.ai/directory/hedwigai). Larger jobs become **workbooks**: living documents that a research run writes, cites and keeps current, and that tell you when a cited source changes.

## Install one job

Each job is also its own plugin, so you can add only what you need. Every one brings the hedwigai MCP with it, and is paid per request from the account's prepaid credit; new accounts start with $2 free.

Claude Code:

```
/plugin marketplace add un-seen/hedwigai-skills
/plugin install form-d-raises@hedwigai
```

Cursor: add this repository as a plugin marketplace, then pick a job. GitHub Copilot: `plugins/copilot` carries every skill. [pi](https://pi.dev): `pi install npm:pi-hedwigai`. Any agent that reads skills: `npx skills add un-seen/hedwigai-skills`.

| Plugin | Job | Price |
| --- | --- | --- |
| `form-d-raises` | Who raised money | $0.00125 a search |
| `lead-lists` | Lead lists with checked emails | $0.03 or less a search, plus up to $0.03 a contact |
| `hiring-signals` | Who is hiring | $0.0015 a search; job posts free |
| `company-signals` | What a company is doing now | from $0.0003 a lookup, by source |
| `launch-signals` | Launches before they are announced | $0.003 a lookup |
| `web-traffic` | Website traffic estimates | $0.03 or less for up to 1,000 domains |
| `seo-rankings` | Google rankings and who outranks you | $0.00125 a check |
| `ai-answer-visibility` | How ChatGPT and Google AI answer | $0.02 or less an engine asked |
| `ad-planning` | Search phrases to advertise on | $0.188 a list of up to 1,000 phrases |
| `social-listening` | Social listening | $0.025 or less a request |
| `sec-filings` | SEC filings and financials | $0.05 a filing |
| `fda-lookup` | FDA labels, approvals and devices | $0.05 or less a lookup |
| `biotech-diligence` | Biotech diligence memos | $0.05 or less a request |
| `us-importers` | US importers and their suppliers | $0.25 or less a search, less for one already fetched |
| `new-venue-openings` | New bars and restaurants about to open | $0.006 a search |
| `trucking-fleets` | Trucking fleets | $0.0015 a search |
| `rental-market` | Rent comps and rent history | $0.02 or less a search |
| `airport-traffic` | Airport flight movements | $0.05 an airport-day |
| `llm-prices` | LLM prices across providers | $0.003 a lookup |
| `reference-checker` | Reference checker for papers and theses | $0.05 a document |
| `latex-papers` | Compile LaTeX to PDF | free |
| `cited-web-research` | Cited web research | $0.02 or less a request; a live browser $0.005 a minute |
| `email-deliverability` | Email deliverability check | free |
| `package-adoption` | Open-source package adoption | free |
| `excel-workbooks` | Excel workbooks edited like Excel | free |
| `edi-remittance` | EDI 820 and 812 to CSV | free |

The job plugins are generated from `plugins/hedwigai/skills` by `scripts/build_plugins.py`; edit the skill and `plugins/jobs.json`, then rerun it.

## Skills

| Skill | Use it for |
| --- | --- |
| [hedwigai](plugins/hedwigai/skills/hedwigai/SKILL.md) | When to reach for hedwigai, and which skill answers which question |
| [workbook-state](plugins/hedwigai/skills/workbook-state/SKILL.md) | Take notes the next session starts from (decisions, figures, handoffs), and keep trackers and results in versioned, schema-checked workbooks, instead of a loose local file |
| [company-signals](plugins/hedwigai/skills/company-signals/SKILL.md) | What a company is doing now — traffic, rankings, hiring, raises, launches, liens — for competitor teardowns and account research |
| [web-traffic](plugins/hedwigai/skills/web-traffic/SKILL.md) | Estimated monthly Google organic visits for up to 1,000 domains at once |
| [seo-rankings](plugins/hedwigai/skills/seo-rankings/SKILL.md) | Where a site ranks on Google for each keyword, who is above it, and the history |
| [ai-answer-visibility](plugins/hedwigai/skills/ai-answer-visibility/SKILL.md) | What ChatGPT, Gemini and Google's AI answers say to a question, and whether a site is cited |
| [ad-planning](plugins/hedwigai/skills/ad-planning/SKILL.md) | Google searches a month and click prices per phrase, and a workbook of weekly ad results |
| [lead-lists](plugins/hedwigai/skills/lead-lists/SKILL.md) | Companies matching a description, who holds a role, checked work emails, and drafts that are never sent |
| [hiring-signals](plugins/hedwigai/skills/hiring-signals/SKILL.md) | Live job posts for a role this month, and sponsored-hiring filings with wages and new seats |
| [launch-signals](plugins/hedwigai/skills/launch-signals/SKILL.md) | New subdomains, trademark applications, FCC and FDA device registrations — launches before they're announced |
| [form-d-raises](plugins/hedwigai/skills/form-d-raises/SKILL.md) | Private funding rounds from SEC Form D, including this month's filings |
| [social-listening](plugins/hedwigai/skills/social-listening/SKILL.md) | Posts, profiles, comments and search on X, Instagram, YouTube, TikTok and Reddit |
| [sec-filings](plugins/hedwigai/skills/sec-filings/SKILL.md) | 10-K, 10-Q and 8-K text, filing lists, financials, public float and 13F holders |
| [fda-lookup](plugins/hedwigai/skills/fda-lookup/SKILL.md) | Drug labels, approvals and patents; medical device establishment registrations |
| [biotech-diligence](plugins/hedwigai/skills/biotech-diligence/SKILL.md) | Diligence memos on biotech companies: pipeline, lead program data, competitors, PTRS and landscape |
| [us-importers](plugins/hedwigai/skills/us-importers/SKILL.md) | US importers, their overseas suppliers and shipments from customs bills of lading |
| [new-venue-openings](plugins/hedwigai/skills/new-venue-openings/SKILL.md) | Bars, restaurants and food shops newly licensed to open in Chicago, New York, Colorado and Missouri |
| [trucking-fleets](plugins/hedwigai/skills/trucking-fleets/SKILL.md) | US motor carriers, new fleets since a date, and fleets that changed size |
| [rental-market](plugins/hedwigai/skills/rental-market/SKILL.md) | Rent comps in a US ZIP or Indian city, rent history, HUD AMI limits and census tract data |
| [airport-traffic](plugins/hedwigai/skills/airport-traffic/SKILL.md) | Every flight movement at an airport on a day, by terminal and hour |
| [llm-prices](plugins/hedwigai/skills/llm-prices/SKILL.md) | What every provider charges for current language models, cheapest first |
| [email-deliverability](plugins/hedwigai/skills/email-deliverability/SKILL.md) | A domain's SPF, DKIM, DMARC policy, MX and registration age |
| [package-adoption](plugins/hedwigai/skills/package-adoption/SKILL.md) | npm downloads and GitHub stars, issues and last push |
| [latex-papers](plugins/hedwigai/skills/latex-papers/SKILL.md) | Compile LaTeX, Typst or Markdown to a PDF from the agent, with journal classes and BibTeX, and fix compile errors without pasting them back |
| [reference-checker](plugins/hedwigai/skills/reference-checker/SKILL.md) | Every reference in a thesis or paper looked up in Crossref and on the web, and each citing sentence read against the work it cites |
| [cited-web-research](plugins/hedwigai/skills/cited-web-research/SKILL.md) | Web search and reading with every cited page and PDF held under its own link |
| [excel-workbooks](plugins/hedwigai/skills/excel-workbooks/SKILL.md) | Read and edit Excel files with formulas recalculated and references kept |
| [edi-remittance](plugins/hedwigai/skills/edi-remittance/SKILL.md) | X12 820 remittance and 812 adjustment files as CSV with reason codes |

## Install

**Claude Code** — adds the skills and the hedwigai MCP together:

```
/plugin marketplace add un-seen/hedwigai-skills
/plugin install hedwigai@hedwigai
```

You'll be asked to sign in to hedwigai the first time a skill calls the MCP.

Optionally, in Claude Code, also install **hedwigai-ask**. When you ask a question hedwigai can answer from public records, it asks whether hedwigai or Claude should answer it. See [its README](plugins/hedwigai-ask/README.md).

```
/plugin install hedwigai-ask@hedwigai
```

**Claude (web, desktop, mobile)** — connect hedwigai from the [connector directory](https://claude.ai/directory/hedwigai), then ask for what you need, for example *"Write a diligence memo on Alterity Therapeutics"* or *"Compare the organic traffic and recent raises of these five competitors"*.

**Codex, Cursor and other agents** — install the skills with the [skills CLI](https://skills.sh):

```
npx skills add un-seen/hedwigai-skills
```

then add `https://mcp.hedwigai.com/` as a remote MCP server in that agent. To install one skill, add `--skill company-signals` (or any name from the table).

**Any other MCP client** — add `https://mcp.hedwigai.com/` as a remote MCP server. The `SKILL.md` files are plain Markdown and work as instructions for any agent.

## The MCP server

Everything here runs on one remote MCP server, `https://mcp.hedwigai.com` (streamable HTTP, protocol 2025-06-18), published in the official MCP Registry as `com.hedwigai/hedwigai` — its entry is [`mcp/server.json`](mcp/server.json).

- **Sign-in:** OAuth 2.1 with PKCE, against `https://identity.hedwigai.com`; clients discover it from `/.well-known/oauth-protected-resource`. Listing the tools needs no sign-in; calling one does.
- **Tools:** 20, documented in [`docs/tools.md`](docs/tools.md), generated from the live `tools/list`.
- **Connect:** Claude (connector directory), ChatGPT, Cursor, Claude Code (`claude mcp add --transport http hedwigai https://mcp.hedwigai.com`), Codex, VS Code or any MCP client that speaks streamable HTTP — see [hedwigai.com/agents](https://www.hedwigai.com/agents).

The server itself is hosted by hedwigai; its source is not public. This repository is its public face: the registry entry, the tool reference, and the skills that use it.

## What it costs

Reading, searching and editing workbooks is free. Research runs and metered data programs draw on your hedwigai account's credits; your first workbook is covered by sign-up credit. See [hedwigai.com](https://hedwigai.com).

## See it work

- [Biotech diligence source-set benchmark](https://hedwigai.com/blog/biotech-diligence) — how completely the diligence run collects the documents an analyst needs, across 11 companies.

## Contributing

Issues and pull requests are welcome. Each skill is one folder under `plugins/hedwigai/skills/` holding a `SKILL.md`. Keep descriptions specific about when the skill applies, and have skills look things up through the MCP rather than answer from memory.

## License

MIT
