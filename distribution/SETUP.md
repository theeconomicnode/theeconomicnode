# Distribution setup: accounts, keys and switching on

For the founder. About 25 minutes in total: Bluesky, X, Nostr, GitHub, GoatCounter and Zenodo. Mastodon is skipped (see `CHANNELS.md` for why, and for the channels that matter more). Passwords, app passwords, tokens and the Nostr key go into NordPass and into GitHub's encrypted settings, **never into a chat, an issue, a commit or a file in this repository.**

Nothing posts until step 6 is done. Steps 7 and 8 are for measuring and verification, and can come later, and even then only posts merged through a pull request by an approver are sent.

## 1. Bluesky (5 minutes)

1. Go to https://bsky.app and choose **Sign up**. Hosting provider: Bluesky Social (the default). Email: research@theeconomicnode.com once forwarding works, otherwise your usual address (it can be changed later). Password: generate one in NordPass. Handle: `theeconomicnode` (it becomes `theeconomicnode.bsky.social`).
2. Confirm the email Bluesky sends.
3. **Settings → Privacy and security → Two-factor authentication**: turn on email two-factor.
4. **Settings → Privacy and security → App passwords → Add app password**. Name it `github-publisher`. Leave "Allow access to your direct messages" **off**. Copy the app password into NordPass (a note on the Bluesky entry). It's shown once.
5. Profile (**Profile → Edit profile**): avatar `static/brand/avatar.png`, banner `static/brand/banner-bluesky.png` (both in the repository; download them from GitHub); display name `The Economic Node`; description: `Understanding money through Bitcoin, one finding at a time. Independent research into Bitcoin as an economic system. Methods and data open. Not financial advice. theeconomicnode.com` (the bio in `distribution/profile.toml`; since December 10, 2026 the Action keeps the Bluesky description in step with that file, and since December 11, 2026 the X bio and the Buttondown newsletter description too; YouTube uses the `[bio]` text, typed in by hand)
6. Optional, later, recommended: use the domain as the handle (`@theeconomicnode.com`), which proves the account is ours. **Settings → Account → Handle → I have my own domain**, enter `theeconomicnode.com`, choose **DNS panel**. Bluesky shows a TXT record. In Namecheap: **Domain List → Manage → Advanced DNS → Add new record**: type `TXT Record`, host `_atproto`, value exactly as Bluesky shows it (starts `did=did:plc:`). Save, wait a few minutes, then **Verify DNS record** in Bluesky. If you do this, update the `BLUESKY_HANDLE` variable in step 5 to `theeconomicnode.com`.

## 2. Mastodon (skip)

**Skip this step.** Mastodon was dropped as low return for our audience (`CHANNELS.md`). The steps stay here in case it's switched on later; the pipeline simply leaves it out while it has no token.


1. Go to https://mastodon.social/auth/sign_up (the largest general server, run by the Mastodon non-profit). Username `theeconomicnode`, NordPass password. Confirm the email.
2. **Preferences → Account → Two-factor auth**: set up with your authenticator app; store the recovery codes in NordPass.
3. **Preferences → Development → New application**. Application name: `The Economic Node publisher`. Website: `https://theeconomicnode.com`. Scopes: **untick `read`, `write`, `follow` and `profile`**, then tick only **`write:statuses`** and **`write:media`**. Submit.
4. Click the application name. Copy **Your access token** into NordPass. (It can post but cannot read your messages, follow, or change the account.)
5. **Edit profile**: display name `The Economic Node`; bio as for Bluesky; add a profile metadata row: label `Website`, content `https://theeconomicnode.com` (it shows as verified once the site links back, which the site work will add).

## 3. Nostr (5 minutes, on your PC)

**If a Nostr key was ever pasted into a chat, an email or anywhere online, treat it as compromised and never use it.** Make a new one with the command below; the old one is simply abandoned. The secret key (`nsec1...`) goes only into NordPass and GitHub. Nobody, including Claude, ever needs to see it: share only the `npub1...`.

On Nostr the key **is** the account: there is no password reset and no company to appeal to. Whoever has the secret key can post as us forever, so it is made on your computer and goes only into NordPass and GitHub.

Open a terminal (on your own login, not the `research` account) and paste this whole block. It uses only Python's standard library, installs nothing, and writes the key to a file only you can read. If you ran it before, first remove the old file with `shred -u ~/nostr-theeconomicnode.txt`, since the command refuses to overwrite it:

```
python3 -I - <<'EOF'
import os, secrets
P = 2**256 - 2**32 - 977
N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
G = (0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798,
     0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8)
def add(a, b):
    if a is None: return b
    if b is None: return a
    if a[0] == b[0] and (a[1] + b[1]) % P == 0: return None
    if a == b: l = 3 * a[0] * a[0] * pow(2 * a[1], -1, P) % P
    else: l = (b[1] - a[1]) * pow(b[0] - a[0], -1, P) % P
    x = (l * l - a[0] - b[0]) % P
    return (x, (l * (a[0] - x) - a[1]) % P)
def mul(k, pt):
    r = None
    while k:
        if k & 1: r = add(r, pt)
        pt = add(pt, pt); k >>= 1
    return r
B = 'qpzry9x8gf2tvdw0s3jn54khce6mua7l'
def pm(v):
    g = [0x3b6a57b2, 0x26508e6d, 0x1ea119fa, 0x3d4233dd, 0x2a1462b3]; c = 1
    for x in v:
        t = c >> 25; c = (c & 0x1ffffff) << 5 ^ x
        for i in range(5): c ^= g[i] if (t >> i) & 1 else 0
    return c
def enc(hrp, raw):
    a = b = 0; d = []
    for x in raw:
        a = a << 8 | x; b += 8
        while b >= 5: b -= 5; d.append(a >> b & 31)
    if b: d.append(a << (5 - b) & 31)
    h = [ord(x) >> 5 for x in hrp] + [0] + [ord(x) & 31 for x in hrp]
    p = pm(h + d + [0] * 6) ^ 1
    return hrp + '1' + ''.join(B[x] for x in d + [p >> 5 * (5 - i) & 31 for i in range(6)])
while True:
    k = secrets.randbelow(N)
    if k: break
nsec = enc('nsec', k.to_bytes(32, 'big'))
npub = enc('npub', mul(k, G)[0].to_bytes(32, 'big'))
path = os.path.expanduser('~/nostr-theeconomicnode.txt')
try:
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
except FileExistsError:
    raise SystemExit(f'{path} already exists: a key was made before. Nothing was changed.')
with os.fdopen(fd, 'w') as f:
    f.write(f'NOSTR_NSEC (secret, never share): {nsec}\nnpub (public): {npub}\n')
print(f'Done. Public key (safe to share): {npub}')
print(f'Secret key saved to {path}, readable only by you.')
EOF
```

It prints `Done. Public key (safe to share): npub1...`. The npub is public; send it to me in chat (step 8). Then:

1. Show the file:
   ```
   cat ~/nostr-theeconomicnode.txt
   ```
2. In NordPass, create a secure note "Nostr: The Economic Node" and paste both lines.
3. Paste the `nsec1...` value into GitHub in step 5, then delete the file:
   ```
   shred -u ~/nostr-theeconomicnode.txt
   ```

The same script is in the repository at `tools/distribute/nostr_keygen.py` if you want to read it first. The Nostr profile (name, description, website) is published by the Action from `distribution/profile.toml`; you don't need a Nostr app.

## 4. X (10 minutes; approved December 9, 2026, at about $15 a year)

X has no free posting tier. Its API is pay-per-use: about $0.015 per post and about $0.20 per post containing a link (checked December 2026). The playbook keeps links on X to one per thread, in the last part, so a weekly thread costs about $0.26 and a year roughly $15. The weekly metrics run reads X's public counts at about $0.005 per post.

1. Go to https://x.com/i/flow/signup. Name `The Economic Node`, handle `theeconomicnode`, NordPass password. **Settings → Security and account access → Security → Two-factor authentication**: authentication app. Profile: avatar `static/brand/avatar.png`, header `static/brand/banner-x-nostr.png`, bio and website as for Bluesky.
2. Sign in at https://console.x.com with the X account and accept the developer terms (pay-per-use needs no application review).
3. **Billing.** In the console's billing or credits page, add your card and buy the smallest credit amount offered ($10 to $20 lasts most of a year). Then:
   - set a **spending cap** (for example $5 a month), so a mistake can never cost more;
   - turn **balance alerts** on to your email;
   - leave **auto-recharge off** for now. X currently adds a one-time bonus for the first card and matches a first auto-recharge, but both expire after three months, so they aren't worth chasing.
   Card details stay with you; nothing about billing goes in GitHub or chat.
4. Create an app named `The Economic Node publisher` (Apps → Create app) if you haven't already. Apps made since December 1, 2026 use OAuth 2.0 only, so ignore the Bearer Token and Consumer Key on the Keys & Tokens page; we don't use them.
5. On the app's **Keys & Tokens** tab, next to **User authentication settings**, click **Set up** and fill in:
   - **App permissions:** Read and write
   - **Type of App:** Web App, Automated App or Bot
   - **Callback URI / Redirect URL:** `http://127.0.0.1:8721/callback`
   - **Website URL:** `https://theeconomicnode.com`
   - Leave everything else empty, then **Save**.
6. X now shows an **OAuth 2.0 Client ID** and **Client Secret**. Copy both into NordPass. The secret is shown only once; if you miss it, use **Regenerate**.
7. Authorise the app on the account. On your PC, sign in to x.com as @theeconomicnode in your browser, then paste this whole block into a terminal. It asks for the Client ID and Client Secret (nothing shows while you paste) and opens X's authorisation page. Click **Authorize**; the tab then says "Done" and the terminal finishes by itself. Nothing to copy back:

```
python3 -I - <<'EOF'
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
    'scope': 'tweet.read tweet.write users.read media.write offline.access',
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
EOF
```

8. Show the result, copy the two values into NordPass and GitHub (step 5), then delete the file:
   ```
   cat ~/x-theeconomicnode.txt
   ```
   ```
   shred -u ~/x-theeconomicnode.txt
   ```

The same script is in the repository at `tools/distribute/x_auth.py`. X's refresh tokens are single-use: the publisher swaps it for a new one on each run and keeps the newest encrypted (with `X_TOKEN_KEY`) on the `distribution-log` branch. If X ever reports the refresh failed, run step 7 again and replace the `X_REFRESH_TOKEN` secret.

## 5. GitHub: store the keys (5 minutes)

All of this is at https://github.com/theeconomicnode/theeconomicnode/settings/environments.

1. **New environment**, name `distribution`. Under **Deployment branches and tags** choose **Selected branches and tags → Add deployment branch or tag rule**, pattern `main`. This means the keys are only ever available to the publishing job on `main`, never to a pull request.
2. In the `distribution` environment, **Add environment secret** for each value you have (names exactly as shown):

   | Secret | Value |
   |---|---|
   | `BLUESKY_APP_PASSWORD` | the Bluesky app password |
   | `NOSTR_NSEC` | the `nsec1...` value |
   | `X_CLIENT_ID` | the OAuth 2.0 Client ID (step 4.6) |
   | `X_CLIENT_SECRET` | the OAuth 2.0 Client Secret (step 4.6) |
   | `X_REFRESH_TOKEN` | from `~/x-theeconomicnode.txt` (step 4.8) |
   | `X_TOKEN_KEY` | from `~/x-theeconomicnode.txt` (step 4.8) |

3. In the same environment, **Add environment variable** for these (not secret):

   | Variable | Value |
   |---|---|
   | `DISTRIBUTION_APPROVERS` | your GitHub username (whoever merges is checked against this) |
   | `BLUESKY_HANDLE` | `theeconomicnode.bsky.social` (or `theeconomicnode.com` after step 1.6) |
   | `X_ENABLED` | `true` once X billing is set up (the X switch, separate because X charges per post) |
   | `LINK_TAGGING` | `true` once GoatCounter is set up (step 7); adds `?ref=<platform>&campaign=<post>` to links to our site |

   A platform with no secret is simply skipped, so you can add them one at a time.

4. Recommended: protect `main` so nothing reaches it except through a pull request. https://github.com/theeconomicnode/theeconomicnode/settings/branches → **Add classic branch protection rule** (or a ruleset): branch name pattern `main`, tick **Require a pull request before merging** (approvals: 0, since you merge your own pull requests). The publisher already refuses posts that didn't come through a merged pull request; this closes the gap for the rest of the site too.

## 6. Switch on and send the hello post (2 minutes)

1. In the `distribution` environment, add the variable `DISTRIBUTION_ENABLED` = `true`.
2. Within 30 minutes the Action sends the queued hello post (`distribution/queue/2026-12-hello/`) to each platform whose keys are present. To send it now instead: https://github.com/theeconomicnode/theeconomicnode/actions → **Distribution: publish approved posts → Run workflow**, untick **Dry run**, **Run workflow**.
3. Check that the post appears on each account. The run's log shows a link per platform, and the record is saved on the `distribution-log` branch.

**To stop all posting at any time**, set `DISTRIBUTION_ENABLED` to `false` (or delete it). Nothing is sent while it is off. To revoke a platform, delete its app password or token on the platform itself.

## 7. GoatCounter: public visit counts (2 minutes; chosen December 9, 2026)

GoatCounter counts visits without cookies or personal data. We make the counts public, which fits an open institution, and they show which platform and which post brought readers to each study.

1. Go to https://www.goatcounter.com/signup. Code: `theeconomicnode` (your dashboard becomes theeconomicnode.goatcounter.com). Site domain: `theeconomicnode.com`. Your email and a NordPass password.
2. In GoatCounter click **Settings** (top menu), find **Dashboard viewable by**, choose **Public**, and click **Save** at the bottom of the page.
3. Done for code `theeconomicnode`: the site now loads the counter. Set the variable `LINK_TAGGING` to `true` (step 5).
4. For the monthly "Readers by channel" report without an API key (1 minute): in GoatCounter **Settings**, tick **Allow adding visitor counts on your website** and click **Save**. (The "Most read" list it first served was removed on December 15, 2026, founder decision.)
5. For the monthly "Readers by channel" report (added December 10, 2026; 2 minutes): in GoatCounter open **Settings → API**, click **New API key**, name it `monthly report`, tick only **Read statistics**, and click **Create**. Copy the key. On GitHub open the repository **Settings → Environments → distribution → Add environment secret**, name `GOATCOUNTER_API_TOKEN`, paste the key, **Add secret**. Until then the report reads GoatCounter's public counter (the setting in step 4), which gives monthly visitors for the site and each page but not which channel sent them; subscriber counts by channel from Buttondown work without this step. This step needs the founder's GitHub account, so it waits until that account is available.

## 8. Tell me the public account names

Send me in chat (all public): the Bluesky handle, the X handle and the Nostr `npub1...`. I'll put them in `site.json`, which adds "Follow our published research" links to every page's footer and makes `theeconomicnode.com` a verified Nostr name (NIP-05).

## 9. Zenodo: GitHub integration stays OFF (changed December 12, 2026)

Study DOIs come from the Zenodo API with a token (section 17), not from GitHub releases. Zenodo's GitHub integration archives **every** published release of a repository switched On (pre-releases too; only drafts are skipped), and our podcast and narration audio are published as GitHub releases, so each one became a Zenodo record or a failed draft.

1. Sign in to https://zenodo.org (if "Log in with GitHub" fails while GitHub is suspended, use **Forgot password?** with the email the Zenodo emails arrive at). Account menu (top right) → **GitHub**. Find `theeconomicnode/theeconomicnode` and switch it **Off**. If it shows an error because GitHub can't be reached, the switch still counts once the page shows Off.
2. Tell Claude in chat it is Off. An agent then sets `distribution/zenodo-github.json` to `"off"`; until then new podcast episodes wait as draft releases, so nothing more reaches Zenodo.
3. Clean-up of what already arrived: account menu → **GitHub** lists each release and its status, and **Dashboard → Uploads** shows records and drafts. Delete every record or draft whose title or release starts with `media-` or `voice-model-` (open it → **Delete**). Zenodo lets you delete a published record yourself only while it is less than 30 days old; after that it takes a request to Zenodo support.

## 10. Bot account for resource-list submissions: DO NOT DO THIS STEP

Withdrawn on December 10, 2026. When the founder created the bot account, GitHub suspended both it and his main account within minutes. Never ask for, or create, another GitHub account. Directory and resource-list submissions need another route that uses no extra account (PLAYBOOK.md 12a); until one exists they are found, checked and recorded but not sent.

## 11. Buttondown: email signup (5 minutes)

Buttondown is free for the first 100 subscribers, shows no ads, and can send from our own domain. When the free tier is outgrown it costs about $9 a month; that's a later decision.

1. Go to https://buttondown.com and sign up. Username `theeconomicnode` (it appears in the signup form). Email: research@theeconomicnode.com once forwarding works. NordPass password; turn on two-factor authentication in settings.
2. Newsletter name `The Economic Node`, description `One email when a study or correction is published.` Upload `static/brand/avatar.png` as the icon.
3. In the settings, turn **off** open and click tracking if your plan offers the switch.
4. Sending from our domain (do this once forwarding works): **Settings → Domains → Sending domain**, enter `theeconomicnode.com`. Buttondown shows a few DNS records; add each one in Namecheap (**Domain List → Manage → Advanced DNS → Add new record**), exactly as shown, then click **Verify** in Buttondown.
5. Tell me the username (it's public). I'll set it in `site.json`, which switches on the form on the new "Get new research" page.

## 12. One-time steps for the automated marketing set (founder decision, December 9, 2026)

Each piece below is built and tested offline but stays **switched off** until its one-time step is done. None of them needs anything from you afterwards. Do them in any order; skipping one just leaves that channel off.

| Piece | Switch (variable in the `distribution` environment) | One-time step | Status |
|---|---|---|---|
| Study package (thread, chart cards, summary) | none: rides in each study's publication PR | none | Built, tested on synthetic data |
| Weekly digest email to subscribers (replaced per-study emails, December 10, 2026) | `EMAIL_ENABLED` = `true` | 12a | Built, tested offline; first send the Monday after a publication |
| Captioned video on Bluesky and X | `VIDEO_ENABLED` = `true` | 12b (X only) | Built, not yet sent for real |
| Video on YouTube | `YOUTUBE_ENABLED` = `true` (and `VIDEO_ENABLED`) | 12c | Built, not yet sent for real |
| Weekly site health, monthly impact and discovery reports | none | none | Built, tested offline; first live run after merge |
| Podcast episode, transcript, subtitles (each publication) | none: made on its pull request, public on merge | 13 (list the show once) | Built; pilot episode from the first methods note |
| Long narrated video on YouTube (each study) | `YOUTUBE_ENABLED` and `VIDEO_ENABLED` | 12c | Built, tested on synthetic data |
| Two narrated Shorts on YouTube (each study) | `YOUTUBE_ENABLED` and `VIDEO_ENABLED` | 12c | Built, rendered on synthetic data |
| Outside review of posts against the ten editorial rules | none: uses the translation review's capped key (`OPENAI_TRANSLATION_KEY`) | none | Built, tested offline |
| Podcast feed and listing health (daily), indexing check (weekly) | none | none | Built, tested offline |
| Search Console linking recommendations in the monthly report | none | 14 | Built, tested offline; off until step 14 |
| Attribution requests on GitHub | `ATTRIBUTION_REQUESTS_ENABLED` = `true` | step 10 (bot account) | Built, tested offline; off until 8 studies are published |
| Dataset mirrors on Kaggle and Hugging Face (each study) | `DATASETS_ENABLED` = `true` | 15 | Built, tested offline; starts with study #1 |

### 12a. Buttondown API key (2 minutes)

1. Buttondown → **Settings → API** → copy the API key.
2. In the `distribution` environment: secret `BUTTONDOWN_API_KEY` = the key; variable `EMAIL_ENABLED` = `true`.

Subscribers then get one email each Monday listing that week's new publications, only in weeks that have one.

### 12b. X: allow video uploads (3 minutes)

The X authorisation from step 4 didn't include permission to upload media. Run step 4.7 again (the script now asks for `media.write` too), then replace both `X_REFRESH_TOKEN` and `X_TOKEN_KEY` secrets with the new values and shred the file. Text posts keep working throughout.

### 12c. YouTube (20 minutes, plus Google's audit)

1. Create the channel: sign in to YouTube with a Google account kept for the institution, then **Create a channel** named `The Economic Node`. Use `static/brand/avatar.png` and `static/brand/banner-youtube.png` (2560x1440, text inside the area phones show), and the same bio as the other accounts.
2. https://console.cloud.google.com → **New project** `theeconomicnode-publisher` → **APIs & Services → Library** → enable **YouTube Data API v3**.
3. **APIs & Services → OAuth consent screen**: External; app name `The Economic Node publisher`; support email research@theeconomicnode.com; add scope `.../auth/youtube.upload`. Then **Publish app** (status "In production"). Without that, Google expires the authorisation after 7 days.
4. **Credentials → Create credentials → OAuth client ID → Desktop app**. Copy the client ID and secret into NordPass.
5. On your PC, paste this. It asks for the ID and secret, opens Google's consent page, and saves the token to `~/youtube-theeconomicnode.txt`. Google warns that the app is unverified: choose **Advanced → Go to The Economic Node publisher**.
   ```
   curl -fsSL https://raw.githubusercontent.com/theeconomicnode/theeconomicnode/main/tools/distribute/youtube_auth.py | python3 -I -
   ```
6. In the `distribution` environment: secrets `YOUTUBE_CLIENT_ID`, `YOUTUBE_CLIENT_SECRET`, `YOUTUBE_REFRESH_TOKEN` (from the file, then `shred -u ~/youtube-theeconomicnode.txt`); variables `YOUTUBE_ENABLED` = `true` and `VIDEO_ENABLED` = `true`.
7. **The API compliance review (closed Dec 21, 2026).** Google's YouTube API Services team closed the review with this reply: videos uploaded through the API are not automatically private, so privacy is set explicitly on every upload (`status.privacyStatus` in `platforms.youtube`, currently `public`); an upload costs 1 quota unit (no longer 1,600), and the project's standard limit is 100 upload requests a day, far above our one or two a day. A further quota increase would need Google's quota request form; none is needed. Older notes that say uploads stay private until an audit passes are out of date. When the first upload is confirmed public on the channel, an agent sets `podcast.youtube_public` to `true` in `site.json`, which turns on the "Watch the narrated study on YouTube" link on study pages.

## 13. Podcast: list the show on Apple Podcasts and Spotify (10 minutes, once; approved December 10, 2026)

The podcast is built and costs nothing: a free, open-weight voice (Phonon) reads each published page in GitHub Actions, the audio sits in the repository's public releases (no bandwidth or storage limit), and the feed is ours at `https://theeconomicnode.com/podcast/feed.xml`. Listing it in the two big apps is the only step, and every new episode then appears in them by itself. Do it after the pull request that adds the podcast is merged and the feed is live (open the feed URL: it should show the first episode).

**Apple Podcasts (5 minutes, free; needs an Apple Account)**
1. Go to https://podcasters.apple.com and sign in with an Apple Account kept for the institution.
2. Click **+** (top left) → **New Show** → **Add a show with an RSS feed**.
3. Paste `https://theeconomicnode.com/podcast/feed.xml` → **Add**. Apple reads the name, cover, description and episodes from the feed.
4. Open **Availability**, leave it available in all countries, then click **Publish** (top right). Apple reviews the show, usually within a few days, and emails the account. 
5. When it is live, copy the show's Apple Podcasts link and send it to me (or paste it in the thread); it goes in `site.json` `podcast.apple_url`, so the site links to it.

**Spotify (5 minutes, free)**
1. Go to https://creators.spotify.com and log in with any Spotify account (a free one is fine).
2. Choose **Find an existing show** → **Somewhere else**, and paste `https://theeconomicnode.com/podcast/feed.xml`.
3. Spotify emails an 8-digit code to the address in the feed, research@theeconomicnode.com, which forwards to you. Enter it.
4. Pick category **Science** (or Education), language English, then **Submit**. Send me the show link when it appears; it goes in `podcast.spotify_url`.

The AI voice is disclosed at the start and end of every episode and in the show and episode descriptions, as Apple's content rule 1.11 requires. Nothing else is needed afterwards. Other apps (Pocket Casts, Overcast, Podcast Index) pick the show up from Apple's directory.

## 14. Google Search Console: read access for the monthly report (15 minutes, once; retried December 11, 2026)

The monthly report then shows which searches find us in Google (clicks, impressions, click rate, position), which of our pages should link better, and which pages Google has not indexed and why. It only reads; it can't change anything in Search Console.

No key is stored anywhere: GitHub proves to Google that the request comes from our repository's workflow (Workload Identity Federation), so there is no GitHub secret to add. Why the first try (December 10) failed: since April 2026 Search Console often rejects the email of a newly created service account ("email not found"), a known Google bug; it accepts the same email after a few hours to a few days.

**A. Google Cloud** (https://console.cloud.google.com, project `theeconomicnode-publisher` picked in the top bar)
1. **APIs & Services → Library**: search and **Enable** each of: **Google Search Console API**, **IAM Service Account Credentials API**, **Security Token Service API**.
2. **IAM & Admin → Service Accounts**. If `search-report` is already listed, use it (older accounts are accepted more readily) and go to step 3. Otherwise **Create service account**, name `search-report`, **Create and continue**, skip the optional steps, **Done**. Create no key.
3. Copy the account's email (ends in `iam.gserviceaccount.com`).
4. **IAM & Admin → Workload Identity Federation → Create pool** (or **Get started**). Name `github`, **Continue**.
5. Provider: **OpenID Connect (OIDC)**. Name `github-actions`. Issuer URL `https://token.actions.githubusercontent.com`. Audiences: **Default audience**. **Continue**.
6. Attribute mapping: `google.subject` = `assertion.sub`; **Add mapping**: `attribute.repository` = `assertion.repository`. Attribute condition: `assertion.repository=='theeconomicnode/theeconomicnode'`. **Save**.
7. On the `github` pool page: **Grant access → Grant access using service account impersonation**. Service account `search-report`. Principals: attribute name `repository`, value `theeconomicnode/theeconomicnode`. **Save**, then **Dismiss** the configure-your-application window.
8. Copy the **Project number** (12 digits) from the project dashboard (the **Project info** card, or the top-bar project picker).

**B. Search Console** (https://search.google.com/search-console, property theeconomicnode.com)
9. **Settings → Users and permissions → Add user**. Paste the email from step 3, permission **Restricted**, **Add**. If it says the email was not found, that is the Google bug: try again in a few hours (and the next day if needed). Nothing else depends on it.

**If step 9 keeps saying "email not found"** (the route used December 12, 2026): the account proves ownership itself by DNS instead.
10. Google Cloud → **APIs & Services → Library**: enable **Site Verification API**.
11. Claude runs the token step and gives you a TXT value starting `google-site-verification=`. In Namecheap → **Advanced DNS → Add New Record → TXT Record**, Host `@`, paste the value, save (keep the existing TXT records). Claude then runs the verify step; the account appears in Search Console as an Owner. It has no key and only our repository's workflow can use it; the monthly report reads with a read-only token.

**C. Tell Claude** the project number (step 8) and the service account email (step 3). Neither is a secret. Claude writes them to `tools/monitor/gsc.json`; the workflow "Monitor: Search Console connection" then proves the access works and runs daily, and the monthly report on the 2nd picks it up.

(The older route, a JSON key in the secret `GSC_SERVICE_ACCOUNT_JSON`, still works in the code but is not needed.)

## 15. Kaggle and Hugging Face: dataset mirrors (15 minutes, once; approved December 10, 2026)

After this, each published study's CC0 datasets are copied to Kaggle and Hugging Face automatically, with a description that links back to the study page. Nothing uploads until a study is published. Use the research mailbox (research@mail.theeconomicnode.com) and the project's name, never a personal name, for both accounts.

**Hugging Face (5 minutes)**

1. Go to https://huggingface.co/join and sign up with the research mailbox. Any username is fine; it stays in the background.
2. Click your avatar → **New Organization**. Name: `TheEconomicNode` (or the closest one available), full name "The Economic Node", type **Non-profit / independent**, free plan. Datasets appear under this name.
3. Avatar → **Settings → Access Tokens → Create new token**. Type **Write**, name `github-datasets`. Click **Create** and copy the token.
4. GitHub: **Settings → Environments → distribution → Add environment secret**. Name `HF_TOKEN`, value the token. Save.

**Kaggle (5 minutes)**

1. Go to https://www.kaggle.com and register with the research mailbox. Username: `theeconomicnode` (it appears in every dataset link); display name "The Economic Node". If Kaggle asks you to verify a phone number before publishing, that is needed once.
2. Click your avatar → **Settings → API → Generate New Token**, and copy the token it shows.
3. GitHub: **Settings → Environments → distribution → Add environment secret**. Name `KAGGLE_API_TOKEN`, value the token. Save.

**Switch it on (2 minutes)**

GitHub: **Settings → Secrets and variables → Actions → Variables → New repository variable**, three times:

| Name | Value |
|---|---|
| `HF_NAMESPACE` | the Hugging Face organization name from step 2 (for example `TheEconomicNode`) |
| `KAGGLE_USERNAME` | your Kaggle username (for example `theeconomicnode`) |
| `DATASETS_ENABLED` | `true` |

That's all. Optional check: **Actions → Distribution: dataset mirrors → Run workflow** (dry run on) lists what would be uploaded. You can do one platform only: the other is skipped while its token is missing.

## 16. Follow log key (3 minutes, once; approved December 10, 2026)

The follow tool (PLAYBOOK.md section 12d) keeps its record of who was followed and why, and your veto list, in the private research repository, because those records name accounts. It needs one key that can write there. Until the key exists the tool only does dry runs and follows nobody.

On your PC, paste this into a terminal. It makes the key in a temporary folder, shows the two parts, and deletes them when you press Enter:

```
d=$(mktemp -d) && ssh-keygen -q -t ed25519 -N '' -C follows-log -f "$d/k" && echo && echo "=== 1. PUBLIC KEY: paste at https://github.com/theeconomicnode/research/settings/keys/new (title: follows log, tick Allow write access) ===" && cat "$d/k.pub" && echo && echo "=== 2. PRIVATE KEY: paste all lines as environment secret RESEARCH_DEPLOY_KEY (theeconomicnode repo: Settings, Environments, distribution, Add environment secret) ===" && cat "$d/k" && echo && read -p "Pasted both? Press Enter to delete the key files. " _ && shred -u "$d/k" "$d/k.pub" && rmdir "$d" && echo "Deleted."
```

That's all: the next hourly run starts following. If a run says the key is not readable, run the command again and paste the new private key over the old secret (then delete the old key on the research repository's Deploy keys page). To see who was followed and why: `follows/FOLLOWS.md` in the research repository. To veto someone, tell Claude in chat (or add a line to `follows/veto.txt`). To stop everything, tell Claude, or set the repository variable `FOLLOWS_ENABLED` to `false`.

## 17. Zenodo token: automatic DOIs (3 minutes, once; approved December 10, 2026)

Each published study is deposited on Zenodo automatically, and its DOI is written back to the site (`tools/distribute/zenodo_deposit.py`, workflow `distribution-zenodo.yml`). Until this is done, studies have no DOI, so Google Scholar, OpenAlex and DataCite have nothing to pick up.

1. Sign in to https://zenodo.org (the account already linked to GitHub). Top right menu → **Applications** → **Personal access tokens** → **New token**. Name `theeconomicnode-deposits`. Tick only **deposit:write** and **deposit:actions**. Create, and copy the token.
2. In GitHub, **Settings → Environments → distribution** (https://github.com/theeconomicnode/theeconomicnode/settings/environments): add secret `ZENODO_TOKEN` = the token, and variable `ZENODO_ENABLED` = `true`.

Study #1 is deposited on the next daily run (11:29 UTC) or straight away if an agent starts the workflow.

## 18. Bing Webmaster API key: who links to us, and searches with few clicks (2 minutes, once; approved December 10, 2026)

1. Sign in to https://www.bing.com/webmasters (theeconomicnode.com is already verified). Click the **gear (Settings)** at the top right → **API access** → **API Key** → **Generate**. Copy the key.
2. In the same `distribution` environment, add secret `BING_WEBMASTER_API_KEY` = the key.

The monthly impact report then lists the sites linking to us (new ones, broken ones, likely spam) and the searches where we are seen but rarely clicked (`tools/monitor/bing.py`).

## 19. TikTok, Instagram, Threads and Facebook through Buffer (10 minutes, once; approved December 12, 2026)

These four accounts receive the same approved posts as Bluesky and X, automatically (`postqueue.mirror_platforms`): the
captioned chart video and the narrated Shorts on TikTok, Instagram (as Reels) and Facebook; chart posts on Instagram,
Threads and Facebook; the launch thread on Threads. Nothing is written for them by hand. TikTok only lets audited apps
post publicly and won't audit a tool that posts to its own accounts, so all four go through Buffer's public API.

Accounts use the name **The Economic Node** and the handle **theeconomicnode**, the avatar and bio from
`distribution/profile.toml` (Instagram and Threads: drop "Not financial advice." to fit 150 characters; TikTok: "Independent
research into Bitcoin as an economic system."). Never link them to a personal account.

1. Sign up at buffer.com (Free plan holds 3 accounts; Essentials is $5 a month per account) and connect each account.
2. Buffer → Settings → API (publish.buffer.com/settings/api) → create a key. In GitHub: repository → Settings →
   Environments → `distribution` → Add secret **BUFFER_API_KEY**.
3. For each connected account add a variable in the same environment: **TIKTOK_ENABLED**, **INSTAGRAM_ENABLED**,
   **THREADS_ENABLED**, **FACEBOOK_ENABLED** = `true`. A platform without its variable stays off.
4. Only if Buffer holds two accounts of the same service: set `BUFFER_CHANNEL_<NAME>` to the channel id to use.

Posts expire 72 hours after their time, so switching an account on later sends only recent posts. No follows: none of
these platforms offers following through an API, and their rules ban automating it.

## 20. PyPI: the Python data package (5 minutes, once; approved December 15, 2026)

The package `theeconomicnode` (folder `python/`, workflow `pypi.yml`) lets anyone load a study's data with `pip install theeconomicnode`. Its PyPI page lists every published study with a link to its page, and a new version goes out by itself each time a study is published. It uses PyPI "trusted publishing": GitHub proves who it is to PyPI, so there is no token or password to store.

1. Go to https://pypi.org/account/register/ and sign up with the research mailbox (research@mail.theeconomicnode.com). Username: `theeconomicnode` (or close to it); it shows as the package's maintainer, so never a personal name. Confirm the email, then set up two-factor authentication when PyPI asks (an authenticator app is fine).
2. Go to https://pypi.org/manage/account/publishing/ and fill in **Add a new pending publisher**, GitHub tab:

| Field | Value |
|---|---|
| PyPI Project Name | `theeconomicnode` |
| Owner | `theeconomicnode` |
| Repository name | `theeconomicnode` |
| Workflow name | `pypi.yml` |
| Environment name | `pypi` |

   Click **Add**.
3. GitHub: **Settings → Secrets and variables → Actions → Variables → New repository variable**: name `PYPI_ENABLED`, value `true`.

That's all. The first release goes out on the next change to `studies.json`, or straight away if an agent starts the workflow.

## 21. Cloudflare: the server for the Bluesky feed (5 minutes, once; approved December 16, 2026)

The Bluesky feed "Bitcoin Economics" needs a tiny always-on server, which GitHub Pages can't be. Cloudflare Workers' free plan runs it at no cost; after this, an agent deploys and updates it, and nothing recurring needs you.

1. Go to https://dash.cloudflare.com/sign-up and sign up with the research mailbox (research@mail.theeconomicnode.com). Confirm the email. Free plan; no card is needed.
2. In the dashboard open **Workers & Pages**. If it asks for a workers.dev subdomain, type `theeconomicnode` (or the closest one available) and save. On the same page, copy the **Account ID** shown on the right.
3. Click your profile icon → **My Profile → API Tokens → Create Token**, use the template **Edit Cloudflare Workers**, set **Account Resources** to your account and **Zone Resources** to **All zones**, then **Continue to summary → Create Token**, and copy the token.
4. GitHub: **Settings → Environments → distribution → Add environment secret**, twice: `CLOUDFLARE_API_TOKEN` (the token) and `CLOUDFLARE_ACCOUNT_ID` (the Account ID).

That's all. An agent then deploys the Worker, records its address in `distribution/bluesky-feed.toml` and registers the feed.

## 22. Substack: each study posted and emailed on its own (10 minutes, once; approved December 16, 2026)

**Current rule (founder, Dec 19, 2026: "per release on substack"):** every new study is posted to Substack on its own and emailed to Substack subscribers, up to 4 a week at release pace. Older studies (published before Dec 16) are backfilled silently, one a day, with no email. The Monday digest is Buttondown's one weekly email only and is not copied to Substack. The "One email a week" signup promise applies to the site and Buttondown signup, not Substack. Check opens and unsubscribes after about a month (about Jan 19, 2027). The paragraphs below describe the setup; where they say the digest is copied, this rule wins.

Each Monday's digest is also posted to a Substack publication, so Substack's recommendations can show it to new readers. Substack has no official way to post automatically, so the copy signs in with your browser's Substack login cookie (founder choice, December 16, 2026). If Substack ever signs that cookie out, the Monday run fails, the daily audit tells you, and you repeat steps 3 and 4.

Earlier studies are posted too, one a day, oldest first, until Substack holds every published study (workflow substack.yml, founder December 16, 2026); a digest whose studies are all already there is not copied again. The same workflow's `check` task confirms the cookie works.

**Where it runs (Dec 16, 2026):** Substack's Cloudflare bot check turns GitHub's servers away, so the posting runs once a day on the founder's PC from his own home connection (research repo `pc/substack-run.sh`, timer `econ-substack`), with the cookie in a private file on the PC. When Substack signs the cookie out, paste a fresh one into that file (the install note in the research repo says how); the GitHub secret is then only used by the manual `check` task.

1. Go to https://substack.com and sign up with the research mailbox (research@mail.theeconomicnode.com). Name: "The Economic Node", never a personal name.
2. Create a publication: name **The Economic Node**, address `theeconomicnode` (so it is theeconomicnode.substack.com, or the closest one available). Description: "Understanding money through Bitcoin, one finding at a time." Skip importing subscribers and skip paid plans.
3. On a computer, while signed in to Substack in Chrome, Edge or Firefox: press F12 → **Application** tab (Firefox: **Storage**) → **Cookies** → `https://substack.com` → click `substack.sid` and copy its **Value**.
4. GitHub: **Settings → Environments → distribution → Add environment secret**: name `SUBSTACK_COOKIE`, value the copied text. Save.
5. GitHub: **Settings → Secrets and variables → Actions → Variables**, twice: `SUBSTACK_PUBLICATION_URL` = your publication's address (for example `https://theeconomicnode.substack.com`), and `SUBSTACK_ENABLED` = `true`.

That's all. The next Monday digest is copied to Substack after the email goes out; earlier digests are not back-posted.

## 23. Release signing key: keep it in GitHub only (2 minutes, once; approved December 19, 2026)

Security audit, December 19, 2026: the key that signs every study package was an unencrypted file any agent session could read. The founder moves it into a GitHub environment that only `main` can use, with a new key, so no session ever holds it again. Paste this into a terminal on the PC, signed in to the login where `gh` is set up (no sudo). It makes the environment `release-signing` (main only), makes a new Ed25519 key in memory, stores it as the secret `RELEASE_SIGNING_KEY`, destroys the local copy and starts the rotation run (`sign-release.yml` with `rotate`), which opens a pull request that an agent finishes (RUNBOOK.md, "Signed releases"). The same paste rotates the key again later.

The paste is kept in the project files as `pc-pastes/pc-paste-release-signing-key.sh`; it stops without changing anything if `gh` is not signed in or the workflow is not on main yet.

## What happens afterwards

Nothing routine needs you (PLAYBOOK.md, section 0). Each study's distribution package rides in the pull request that publishes the study, so your publication merge approves both. Every Monday a metrics run, a site-health check and an indexing check write their reports and the weekly digest email goes out if there was a new publication; every day the podcast feed is checked; on the 2nd of each month the impact and discovery reports follow (all on the `distribution-log` branch). Posts go out at their scheduled times. If a post fails, GitHub emails you about the failed run, and the record on `distribution-log` says what happened.
