# SIPmind examples

[![mcptry](https://mcptry.com/badge/net.sipmind/sipmind)](https://mcptry.com/servers/net.sipmind/sipmind)

[SIPmind](https://sipmind.net) puts AI employees on a business's real phone lines and messengers: they answer calls, WhatsApp, Instagram, Telegram and web chat 24/7, book appointments, hand over to a person when it matters and write every conversation into a built-in CRM.

This repository shows how to drive SIPmind from code and from AI assistants:

| Folder | What it shows |
|---|---|
| [`mcp/`](mcp/) | Connect Claude, ChatGPT, Cursor or any MCP client to your SIPmind account — hosted server at `https://sipmind.net/mcp` (OAuth) or the single-file local server |
| [`api/`](api/) | REST API calls with `curl` and Python: read calls, create leads, test your agent |

## Get an API key

1. Start a free 7-day trial at [sipmind.net](https://sipmind.net/dashboard/register).
2. In the dashboard, open **Account → API keys** → *Create*. The key starts with `sk-tenant-` and is shown once.
3. Export it: `export SIPMIND_API_KEY=sk-tenant-...`

Full reference: [sipmind.net/developers](https://sipmind.net/developers) · OpenAPI: [`/api/v1/openapi.json`](https://sipmind.net/api/v1/openapi.json)

## Links

- Website: https://sipmind.net
- Official MCP Registry: [`net.sipmind/sipmind`](https://registry.modelcontextprotocol.io/v0/servers?search=sipmind)
- Security: https://sipmind.net/security
- Company: TECHDAB LLC, Florida, USA — https://sipmind.net/about

## License

MIT
