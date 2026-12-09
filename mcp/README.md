# Connect an AI assistant to SIPmind (MCP)

SIPmind exposes the same tools two ways. Both act only on your own account.

## 1. Hosted server — just a URL (recommended)

```
https://sipmind.net/mcp
```

Transport: Streamable HTTP. Authorization: OAuth (your client opens a SIPmind consent page and receives a key) or a `Bearer sk-tenant-…` header.

**Claude (claude.ai / Claude Desktop):** Settings → Connectors → *Add custom connector* → paste the URL above.

**Cursor / VS Code / any client that reads `mcp.json`:**

```json
{
  "mcpServers": {
    "sipmind": {
      "url": "https://sipmind.net/mcp",
      "headers": { "Authorization": "Bearer ${SIPMIND_API_KEY}" }
    }
  }
}
```

## 2. Local single-file server (stdio)

```bash
curl -O https://sipmind.net/mcp/sipmind_mcp.py
SIPMIND_API_KEY=sk-tenant-... python3 sipmind_mcp.py
```

Read the file before you run it — it is plain text on purpose.

## What you can ask

- "Show yesterday's calls that ended without a booking."
- "Create a lead for Maria, +1 305 555 0143, asked about whitening."
- "What does my agent answer when someone asks for opening hours?" (runs a test conversation)
- "Add our new price list to the knowledge base."

The server is listed in the official MCP Registry as `net.sipmind/sipmind`.
