# hedwigai for Hermes

hedwigai gives Hermes notes and workbooks that last between sessions, and public data with its sources. Claude, ChatGPT, Cursor and any other assistant connected to the same hedwigai account read and write the same notes and workbooks.

This package is configuration only (`plugin.json` and `mcp.json`). It adds the hosted hedwigai MCP server, `https://mcp.hedwigai.com/` (Streamable HTTP), to Hermes. It has no local code.

## Install

```bash
hermes plugins install hedwigai
hermes mcp login hedwigai
```

`hermes mcp login hedwigai` opens hedwigai's OAuth sign-in in your browser. Hermes stores and refreshes the token. You need a hedwigai account, which you can make on the same page.

## What it does

| Job | Tools | Cost |
|---|---|---|
| Keep decisions, figures and next steps for the next session | `note`, `read_notes` | Free |
| Keep tables and documents, with every version saved | `create_workbook`, `read_workbook`, `write_workbook`, `find_workbooks` | Free when Hermes writes the content |
| Look things up: company funding, hiring, contacts, Google rankings, SEC and FDA records, US importers, rents, AI model prices | `bash` and the tools named after each question | Priced per request; the answer comes with its sources |
| Have hedwigai do the research and write the workbook | `create_workbook` with `instruction`, `run_workbook` | Billed for what the run uses |
| See the balance | `credits` | Free |

Paid requests come out of a prepaid balance in US dollars. New accounts start with $2 free. `programs list` in the `bash` tool shows the price of each program.

## Example prompts

- "Read my hedwigai notes for the Acme project and tell me what is still open."
- "Find companies in Texas that raised money this month and save them to a workbook."
- "Where does example.com rank on Google for 'rent comps', and who is above it?"

## Disclosure

- Every tool call goes to `mcp.hedwigai.com`, run by hedwigai inc, and is limited to the hedwigai account you sign in with. What Hermes sends in a call, such as notes, workbook text and questions, is stored or processed there. Lookups may be passed to the data provider that answers them.
- Some tools change things. They can create, edit, share and delete workbooks in your hedwigai account, email a workbook to people you name, and write to a Google Drive or Dropbox that you have connected to hedwigai. A deleted workbook can be restored.
- Some tools cost money, and the price depends on the request, so this package does not declare a fixed cost per tool. Spending comes from your prepaid balance. The package marks the server `untrusted`, so Hermes asks before each call unless you choose to allow that tool for the session or always.
- `run_workbook`, `create_workbook` with `instruction`, and `agents` start work on hedwigai's servers that goes on after the chat ends.
- Sign-in uses OAuth. The package stores no credentials and does not read files on your computer.
- The tools are served by the remote server and are not covered by the pinned commit.
- Privacy policy: https://www.hedwigai.com/privacy. Terms: https://www.hedwigai.com/terms. Support: hello@hedwigai.com.
