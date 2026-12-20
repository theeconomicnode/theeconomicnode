# Container for the read-only research MCP server (tools/mcp/): starts it over stdio, e.g. for MCP directories such as Glama.
# It needs no keys, ports or environment variables and reads only the public website. Source: tools/mcp/worker.js.
FROM node:22-alpine
WORKDIR /app
COPY tools/mcp/package.json tools/mcp/worker.js tools/mcp/stdio.mjs ./
ENTRYPOINT ["node", "stdio.mjs"]
