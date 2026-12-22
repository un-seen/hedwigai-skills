---
name: ad-planning
description: "Plan which search phrases to advertise on and keep the results: how many people search each phrase on Google a month, what a click costs, how many advertisers bid, related phrases, who already ranks, and a workbook that records spend and sign-ups per ad each week. Use for Google Ads keyword research, choosing phrases to bid on, search volume, cost per click, splitting an ad budget, or tracking ad results over time. It does not create or change campaigns."
---

# Ad planning

Reads Google's monthly searches and click prices through the `keywords` program in the hedwigai MCP's shell, and keeps weekly results in a workbook.

## Before you start

This skill uses the hedwigai MCP's `bash` and `create_workbook` tools. If they aren't available, tell the user to connect hedwigai: in Claude, from https://claude.ai/directory/hedwigai; in Claude Code, `/plugin marketplace add un-seen/hedwigai-skills` then `/plugin install hedwigai@hedwigai`; anywhere else, add `https://mcp.hedwigai.com/` as a remote MCP server.

`programs list` shows what each program bills. `keywords` bills per call, not per phrase, so ask for the whole list at once.

## Commands

| Question | Command |
| --- | --- |
| Monthly searches, cost of a click, how many bid | `keywords volume "<phrase>" "<phrase>" …` (up to 1,000; `--geo us`) |
| Phrases people type around a subject | `keywords ideas "<seed>" …` (1 to 20 seeds) |
| Who ranks for a phrase without paying | `rank search "<phrase>"` |
| Is the subject rising or falling | `trends` (free; `trends --help`) |

## Choosing phrases

1. Agree the product, the country and the budget.
2. Run `keywords ideas` on two to five seeds, then `keywords volume` on the ones that fit.
3. For each phrase, clicks the budget buys = budget ÷ cost of a click. Drop a phrase where that is too few to learn from.
4. Reply with a table: phrase, searches a month, cost of a click, clicks the budget buys, and why a person typing it would want the product. Put phrases that name the task first; broad phrases with many searches are usually people who want something else.

## Keeping results

1. Look for the tracker first (`find_workbooks`). If there is none, make one with `create_workbook` and `sheets`: week, ad, phrase, spend, clicks, sign-ups, cost per sign-up.
2. When the user brings a weekly export, read the workbook and add that week's rows with `write_workbook`. Writing to a workbook is free.
3. Compare with the weeks before, and say which ads to stop, with the numbers that show it.

## What this does not do

It does not connect to Google Ads or Meta, create or pause campaigns, or read rivals' ads. Say so, and give the user the plan to enter in their ad account, or use an ad platform's own connector if one is connected.

`-` in the searches column means too few to count, not an error. Volumes are Google's rounded averages, not a forecast.
