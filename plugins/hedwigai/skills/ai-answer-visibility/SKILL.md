---
name: ai-answer-visibility
description: "Check what ChatGPT, Gemini, Google AI Mode, Bing AI Mode and Google's AI Overview answer to a question, which sites they cite, and whether a brand or site is among them. Use when the user asks how their brand shows up in ChatGPT or AI answers, who AI assistants recommend in a market, or for AEO, GEO or AI search visibility."
---

# AI-answer visibility

Puts a question to five answer engines through the `aeo` program in the hedwigai MCP's shell and prints each answer with the pages it cites.

## Before you start

This skill uses the hedwigai MCP's `bash` and `create_workbook` tools. If they aren't available, tell the user to connect hedwigai: in Claude, from https://claude.ai/directory/hedwigai; in Claude Code, `/plugin marketplace add un-seen/hedwigai-skills` then `/plugin install hedwigai@hedwigai`; anywhere else, add `https://mcp.hedwigai.com/` as a remote MCP server.

`programs list` shows what each program bills. Run `<program> --help` before the first call; don't guess flags.

## Commands

| Question | Command |
| --- | --- |
| What does each engine answer, and does it name this site? | `aeo ask "<question>" --domain <site>` |
| Only some engines | add `--engines chatgpt,gemini,aimode,bing,ai_overview` (any of the five) |
| Read answers that were still being written | `aeo read <task>` |
| Where the site ranks on Google for the same words | `rank keywords <site> "<phrase>"` |
| How many people search the phrase | `keywords volume "<phrase>"` |

## Steps

1. Agree the site and three to five questions a buyer would ask. Leave the brand out of the question, or the answer only proves the engine read it.
2. Run `aeo ask` for each. An answer takes 20 to 60 seconds.
3. Reply with a table: question, engine, named or not, and the sites cited instead. Quote the engine's words where it mentions the brand.
4. Name the pages that were cited most: they are where a mention would count.
5. If the user will check again, offer to save the table as a workbook (`create_workbook` with `sheets`), with the date in each row, so the next check can be compared.

## Read it right

- An engine may answer the same question differently next time. Report what it said on that day, not a fixed position.
- An engine that failed says so. That is not the same as the brand being absent.
- Google shows no AI Overview for many questions.
