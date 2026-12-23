# pi-hedwigai

[hedwigai](https://hedwigai.com) for the [pi](https://pi.dev) coding agent: cited data on companies, markets and people, and versioned workbooks that keep the results between sessions.

## Install

```
pi install npm:pi-hedwigai
```

Then, inside pi, sign in once:

```
/mcp login hedwigai
```

Your browser opens to sign in to your hedwigai account, or to make one. It needs a pi version with built-in MCP support; it was tested on pi 1.11.

## What you can ask

- "Which US companies raised a Series A this month? Cite the filings."
- "Who is hiring data engineers in Austin, and at what wage?"
- "How much search traffic do these ten domains get?"
- "Keep a decision log for this project that the next session can read."

## What it adds

- The hedwigai MCP server, `https://mcp.hedwigai.com/`. Its tools are named `mcp__hedwigai__<tool>`.
- One skill for each kind of question, such as `form-d-raises`, `hiring-signals`, `lead-lists`, `sec-filings`, `us-importers` and `llm-prices`, and `workbook-state` for keeping logs, trackers and handoffs.

`mcp__hedwigai__bash` is a read-only shell on hedwigai's server. It is not pi's own `bash`, and it cannot see your files.

## What it sends, and what it costs

- The package has no dependencies and runs no code of its own beyond registering the server. Pi stores the sign-in.
- What the agent passes to a hedwigai tool goes to hedwigai: the query, and any text or file it writes to a workbook. Nothing else from your session is sent. See the [privacy policy](https://hedwigai.com/privacy).
- Reading and writing workbooks is free. Data lookups and research runs are paid from your account's prepaid credit; new accounts start with $2 free. [Prices by job](https://github.com/un-seen/hedwigai-skills#install-one-job).

## Turn it off

`pi remove npm:pi-hedwigai`, or turn the server off from `/mcp`.

MIT licensed. Source: [un-seen/hedwigai-skills](https://github.com/un-seen/hedwigai-skills/tree/main/plugins/pi). Problems: [open an issue](https://github.com/un-seen/hedwigai-skills/issues).
