#!/usr/bin/env python3
"""
x_auth.py: one-time authorisation of the publishing app on The Economic Node's X account (OAuth 2.0 with PKCE).

Run once on your own computer (distribution/SETUP.md, step 4 has the paste-ready command). Standard library only.
It asks for the app's Client ID and Client Secret without echoing them, opens X's authorisation page, catches X's
redirect on 127.0.0.1:8721 (nothing to copy or paste), and writes X_REFRESH_TOKEN and a new random X_TOKEN_KEY to
~/x-theeconomicnode.txt (readable only by you). Both go into GitHub secrets; then delete the file.
Run it again only if the publisher reports that the X refresh failed.
"""
import base64, getpass, hashlib, http.server, json, os, secrets, threading, urllib.parse, urllib.request, webbrowser
REDIRECT = 'http://127.0.0.1:8721/callback'
got = {}


class Catch(http.server.BaseHTTPRequestHandler):
    # Receives X's redirect on this computer, so nothing has to be copied or pasted.
    def do_GET(self):
        q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
        if 'code' in q or 'error' in q:
            got.update({k: v[0] for k, v in q.items()})
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write('<h2>Done. You can close this tab and go back to the terminal.</h2>'.encode())

    def log_message(self, *a):
        pass


try:
    server = http.server.HTTPServer(('127.0.0.1', 8721), Catch)
except OSError:
    raise SystemExit('Port 8721 is busy (an earlier run may still be open). Close other terminals running this and try again.')
print('Paste the OAuth 2.0 Client ID and Client Secret from the X developer console (nothing shows as you paste).')
cid = getpass.getpass('Client ID: ').strip()
csec = getpass.getpass('Client Secret: ').strip()
verifier = secrets.token_urlsafe(64)
challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).rstrip(b'=').decode()
state = secrets.token_urlsafe(16)
url = 'https://x.com/i/oauth2/authorize?' + urllib.parse.urlencode({
    'response_type': 'code', 'client_id': cid, 'redirect_uri': REDIRECT, 'state': state,
    'scope': 'tweet.read tweet.write users.read media.write offline.access',   # media.write: video posts
    'code_challenge': challenge, 'code_challenge_method': 'S256'}, quote_via=urllib.parse.quote)
threading.Thread(target=lambda: [server.handle_request() for _ in range(5) if not got], daemon=True).start()
print('\nA browser tab opens (or open this link yourself). Sign in as @theeconomicnode and click Authorize:\n\n' + url)
webbrowser.open(url)
print('\nWaiting for X (up to 5 minutes)...')
for _ in range(300):
    if got:
        break
    threading.Event().wait(1)
server.server_close()
if not got:
    raise SystemExit('No answer from X within 5 minutes. Run the command again.')
if got.get('state') != state:
    raise SystemExit('The answer is not from this attempt (state does not match). Run the command again.')
if 'code' not in got:
    raise SystemExit('X did not authorise the app: ' + got.get('error', 'unknown error'))
req = urllib.request.Request('https://api.x.com/2/oauth2/token', method='POST', data=urllib.parse.urlencode({
    'grant_type': 'authorization_code', 'code': got['code'], 'redirect_uri': REDIRECT,
    'code_verifier': verifier}).encode(), headers={
    'Content-Type': 'application/x-www-form-urlencoded',
    'Authorization': 'Basic ' + base64.b64encode(f'{cid}:{csec}'.encode()).decode()})
try:
    tok = json.load(urllib.request.urlopen(req, timeout=30))
except urllib.error.HTTPError as e:
    raise SystemExit(f'X refused the exchange ({e.code}): {e.read().decode()[:300]}')
if 'refresh_token' not in tok:
    raise SystemExit('X returned no refresh token; check that offline.access was granted.')
path = os.path.expanduser('~/x-theeconomicnode.txt')
try:
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
except FileExistsError:
    raise SystemExit(f'{path} already exists. Delete it with: shred -u {path}  and run again.')
with os.fdopen(fd, 'w') as f:
    f.write(f'X_REFRESH_TOKEN={tok["refresh_token"]}\n')
    f.write(f'X_TOKEN_KEY={base64.urlsafe_b64encode(os.urandom(32)).decode()}\n')
print(f'\nDone. Two GitHub secrets saved to {path}, readable only by you.')
