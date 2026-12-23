import type { ExtensionAPI } from "@earendil-works/pi-coding-agent";

// Connects the hedwigai MCP server. Pi signs in to it over OAuth
// (`/mcp login hedwigai`) and keeps the tokens; this package holds none.
// A `hedwigai` entry in the user's own mcp.json takes precedence.
export default function (pi: ExtensionAPI) {
	pi.registerMcpServer("hedwigai", {
		url: "https://mcp.hedwigai.com/",
		description:
			"Cited data on companies, markets and people (funding, hiring, leads, web traffic, Google rankings, SEC, FDA, US imports, rents, LLM prices), and versioned workbooks that keep results between sessions. Its bash runs hedwigai's data programs on hedwigai's server, not local commands.",
	});
}
