// The server behind the Bluesky custom feed "Bitcoin Economics" by The Economic Node (theeconomicnode.com).
// A Cloudflare Worker (free plan). It answers Bluesky's feed requests from a ready-made post list that a GitHub
// workflow rebuilds every 30 minutes (FEED_SOURCE: {"feed": [{"post": uri}, ...]}). It keeps no record of who asks
// and calls no one but FEED_SOURCE. Source and rules: tools/distribute/bsky_feed.py, distribution/bluesky-feed.toml.

const json = (obj, status = 200) => new Response(JSON.stringify(obj), {
  status, headers: { 'content-type': 'application/json; charset=utf-8', 'access-control-allow-origin': '*' } });

async function current(env) {
  const r = await fetch(env.FEED_SOURCE, { cf: { cacheTtl: 120, cacheEverything: true } });
  if (!r.ok) return { feed: [] };
  try { const d = await r.json(); return Array.isArray(d.feed) ? d : { feed: [] }; } catch { return { feed: [] }; }
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname === '/xrpc/app.bsky.feed.getFeedSkeleton') {
      const limit = Math.max(1, Math.min(100, parseInt(url.searchParams.get('limit') || '30', 10) || 30));
      const start = Math.max(0, parseInt(url.searchParams.get('cursor') || '0', 10) || 0);
      const items = (await current(env)).feed.filter(x => x && String(x.post || '').startsWith('at://'));
      const out = { feed: items.slice(start, start + limit).map(x => ({ post: x.post })) };
      if (start + limit < items.length) out.cursor = String(start + limit);
      return json(out);
    }
    if (url.pathname === '/xrpc/app.bsky.feed.describeFeedGenerator') {
      const d = await current(env);
      return json({ did: env.FEED_DID, feeds: d.feed_uri ? [{ uri: d.feed_uri }] : [] });
    }
    if (url.pathname === '/' || url.pathname === '/health') {
      const d = await current(env);
      return json({ feed: 'Bitcoin Economics, by The Economic Node', site: 'https://theeconomicnode.com/',
                    posts: d.feed.length, updated: d.updated || null });
    }
    return json({ error: 'NotFound', message: 'Not found' }, 404);
  },
};
