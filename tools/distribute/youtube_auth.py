#!/usr/bin/env python3
"""
youtube_auth.py: one-time authorisation of the publishing app on The Economic Node's YouTube channel (OAuth 2.0, PKCE).

Run once on your own computer (distribution/SETUP.md, "YouTube" has the paste-ready command). Standard library only.
It asks for the Google OAuth client's ID and secret without echoing them, opens Google's consent page, catches the
redirect on 127.0.0.1:8722 (nothing to copy or paste), and writes YOUTUBE_REFRESH_TOKEN to ~/youtube-theeconomicnode.txt
(readable only by you). It goes into a GitHub secret with the ID and secret; then delete the file.
Scope: youtube.upload only (upload videos; it cannot delete or edit anything else on the channel).

  python3 youtube_auth.py --analytics

makes a second, separate authorisation that can only READ: the channel's video list and its YouTube Analytics numbers
(scopes youtube.readonly and yt-analytics.readonly). It writes YOUTUBE_ANALYTICS_REFRESH_TOKEN to
~/youtube-analytics-theeconomicnode.txt. The weekly metrics report uses it (tools/distribute/yt_stats.py); it cannot
upload, edit or delete anything. The upload authorisation is not changed.
"""
import base64, getpass, hashlib, http.server, json, os, secrets, sys, threading, urllib.parse, urllib.request, webbrowser
ANALYTICS = '--analytics' in sys.argv[1:]
SCOPE = ('https://www.googleapis.com/auth/youtube.readonly https://www.googleapis.com/auth/yt-analytics.readonly'
         if ANALYTICS else 'https://www.googleapis.com/auth/youtube.upload')
NAME = 'YOUTUBE_ANALYTICS_REFRESH_TOKEN' if ANALYTICS else 'YOUTUBE_REFRESH_TOKEN'
FILE = '~/youtube-analytics-theeconomicnode.txt' if ANALYTICS else '~/youtube-theeconomicnode.txt'
REDIRECT = 'http://127.0.0.1:8722/callback'
got = {}


class Catch(http.server.BaseHTTPRequestHandler):
    # Receives Google's redirect on this computer, so nothing has to be copied or pasted.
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
    server = http.server.HTTPServer(('127.0.0.1', 8722), Catch)
except OSError:
    raise SystemExit('Port 8722 is busy (an earlier run may still be open). Close other terminals running this and try again.')
print('Paste the OAuth Client ID and Client Secret from Google Cloud (APIs & Services > Credentials) (nothing shows as you paste).')
cid = getpass.getpass('Client ID: ').strip()
csec = getpass.getpass('Client Secret: ').strip()
verifier = secrets.token_urlsafe(64)
challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).rstrip(b'=').decode()
state = secrets.token_urlsafe(16)
url = 'https://accounts.google.com/o/oauth2/v2/auth?' + urllib.parse.urlencode({
    'response_type': 'code', 'client_id': cid, 'redirect_uri': REDIRECT, 'state': state,
    'scope': SCOPE, 'access_type': 'offline', 'prompt': 'consent',
    'code_challenge': challenge, 'code_challenge_method': 'S256'}, quote_via=urllib.parse.quote)
threading.Thread(target=lambda: [server.handle_request() for _ in range(5) if not got], daemon=True).start()
print('\nA browser tab opens (or open this link yourself). Sign in to the Google account that owns The Economic Node channel, choose the channel and click Allow:\n\n' + url)
webbrowser.open(url)
print('\nWaiting for Google (up to 5 minutes)...')
for _ in range(300):
    if got:
        break
    threading.Event().wait(1)
server.server_close()
if not got:
    raise SystemExit('No answer from Google within 5 minutes. Run the command again.')
if got.get('state') != state:
    raise SystemExit('The answer is not from this attempt (state does not match). Run the command again.')
if 'code' not in got:
    raise SystemExit('Google did not authorise the app: ' + got.get('error', 'unknown error'))
req = urllib.request.Request('https://oauth2.googleapis.com/token', method='POST', data=urllib.parse.urlencode({
    'grant_type': 'authorization_code', 'code': got['code'], 'redirect_uri': REDIRECT, 'client_id': cid,
    'client_secret': csec, 'code_verifier': verifier}).encode(), headers={'Content-Type': 'application/x-www-form-urlencoded'})
try:
    tok = json.load(urllib.request.urlopen(req, timeout=30))
except urllib.error.HTTPError as e:
    raise SystemExit(f'Google refused the exchange ({e.code}): {e.read().decode()[:300]}')
if 'refresh_token' not in tok:
    raise SystemExit('Google returned no refresh token. Remove the app at myaccount.google.com/permissions and run again.')
path = os.path.expanduser(FILE)
try:
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
except FileExistsError:
    raise SystemExit(f'{path} already exists. Delete it with: shred -u {path}  and run again.')
with os.fdopen(fd, 'w') as f:
    f.write(f'{NAME}={tok["refresh_token"]}\n')
print(f'\nDone. The GitHub secret is saved to {path}, readable only by you.')
