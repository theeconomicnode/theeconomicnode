#!/usr/bin/env python3
"""The server behind the Bluesky custom feed "Bitcoin Economics" by The Economic Node (theeconomicnode.com).

Runs as a free Hugging Face Space (Docker). It answers Bluesky's feed requests from a ready-made post list that a
GitHub workflow rebuilds every 30 minutes (FEED_SOURCE, a JSON file {"feed": [{"post": uri}, ...]}). It stores
nothing about who asks and calls no one but FEED_SOURCE. Source: tools/distribute/ in
https://github.com/theeconomicnode/theeconomicnode. Standard library only.
"""
import json, os, threading, time, urllib.parse, urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

SOURCE = os.environ.get('FEED_SOURCE', '')
DID = os.environ.get('FEED_DID', 'did:web:theeconomicnode.com')
SERVICE = os.environ.get('FEED_SERVICE', '')        # this server's own address, for /.well-known/did.json
CACHE_SECONDS = 120
_cache = {'at': 0.0, 'data': {'feed': []}}
_lock = threading.Lock()


def current():
    with _lock:
        if time.time() - _cache['at'] > CACHE_SECONDS and SOURCE:
            try:
                with urllib.request.urlopen(SOURCE, timeout=15) as r:
                    data = json.loads(r.read().decode('utf-8'))
                if isinstance(data.get('feed'), list):
                    _cache['data'] = data
            except Exception as e:  # keep serving the last good list
                print('source fetch failed:', type(e).__name__, str(e)[:200], flush=True)
            _cache['at'] = time.time()
        return _cache['data']


def skeleton(query):
    q = urllib.parse.parse_qs(query)
    try:
        limit = max(1, min(100, int((q.get('limit') or ['30'])[0])))
    except ValueError:
        limit = 30
    try:
        start = max(0, int((q.get('cursor') or ['0'])[0]))
    except ValueError:
        start = 0
    items = [x for x in current().get('feed', []) if isinstance(x, dict) and str(x.get('post', '')).startswith('at://')]
    page = [{'post': x['post']} for x in items[start:start + limit]]
    out = {'feed': page}
    if start + limit < len(items):
        out['cursor'] = str(start + limit)
    return out


class Handler(BaseHTTPRequestHandler):
    def send_json(self, code, obj):
        body = json.dumps(obj, separators=(',', ':')).encode()
        self.send_response(code)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path, _, query = self.path.partition('?')
        if path == '/xrpc/app.bsky.feed.getFeedSkeleton':
            return self.send_json(200, skeleton(query))
        if path == '/xrpc/app.bsky.feed.describeFeedGenerator':
            uri = current().get('feed_uri')
            return self.send_json(200, {'did': DID, 'feeds': [{'uri': uri}] if uri else []})
        if path == '/.well-known/did.json' and SERVICE:
            return self.send_json(200, {'@context': ['https://www.w3.org/ns/did/v1'], 'id': DID, 'service': [
                {'id': '#bsky_fg', 'type': 'BskyFeedGenerator', 'serviceEndpoint': SERVICE}]})
        if path in ('/', '/health'):
            d = current()
            return self.send_json(200, {'feed': 'Bitcoin Economics, by The Economic Node', 'site': 'https://theeconomicnode.com/',
                                        'posts': len(d.get('feed', [])), 'updated': d.get('updated')})
        return self.send_json(404, {'error': 'NotFound', 'message': 'Not found'})

    def log_message(self, fmt, *args):  # no request logs: nothing about who asks is kept
        pass


if __name__ == '__main__':
    ThreadingHTTPServer(('0.0.0.0', int(os.environ.get('PORT', '7860'))), Handler).serve_forever()
