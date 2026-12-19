// Runs the research MCP server over stdio (newline-delimited JSON-RPC), for MCP clients and directories that start a
// server as a local process. It uses the same message handler as the Cloudflare Worker (worker.js), so the tools are
// identical, and it reads only the public website. No keys, accounts or state.
// Usage: node tools/mcp/stdio.mjs          (optional: SITE=https://theeconomicnode.com)
import readline from 'node:readline';
import { handleMessage } from './worker.js';

const env = { SITE: process.env.SITE || 'https://theeconomicnode.com' };
const send = (obj) => process.stdout.write(JSON.stringify(obj) + '\n');

const rl = readline.createInterface({ input: process.stdin });
const pending = new Set();
rl.on('line', (line) => {
  if (!line.trim()) return;
  const job = (async () => {
    let msg;
    try { msg = JSON.parse(line); } catch (_) {
      return send({ jsonrpc: '2.0', id: null, error: { code: -32700, message: 'Parse error' } });
    }
    const { body } = await handleMessage(env, msg);
    if (body) send(body);
  })().catch((e) => process.stderr.write(`error: ${e && e.message}\n`)).finally(() => pending.delete(job));
  pending.add(job);
});
rl.on('close', async () => { await Promise.all(pending); process.exit(0); });
