#!/usr/bin/env python3
"""
connections.py: checks that every credential and switch the workflows use is present and still works. Read-only.

  python3 tools/monitor/connections.py --state <distribution-log folder> --out REPORT.md

Never prints a secret: only "set" / "not set" and the outcome of a harmless call made with it.
  - each check is a read or a token exchange; nothing is posted, sent or uploaded
  - X: no network call (refresh tokens are single-use and only the publisher rotates them); the stored token must
    decrypt with X_TOKEN_KEY, and the report gives the date of the last successful renewal
  - switches (repository variables) are listed with their values, since variables are not secret
Exits 1 when a credential that is switched on fails, so GitHub emails the repository owner.
"""
import argparse, datetime as dt, json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'distribute'))
TIMEOUT = 30
UA = 'TheEconomicNode-connections/1.0 (+https://theeconomicnode.com)'

SWITCHES = ('DISTRIBUTION_ENABLED', 'X_ENABLED', 'YOUTUBE_ENABLED', 'VIDEO_ENABLED', 'EMAIL_ENABLED', 'LINK_TAGGING',
            'DATASETS_ENABLED', 'SUBMISSIONS_ENABLED', 'ATTRIBUTION_REQUESTS_ENABLED', 'DISTRIBUTION_APPROVERS',
            'BLUESKY_HANDLE', 'BLUESKY_SERVICE', 'NOSTR_RELAYS', 'MASTODON_INSTANCE', 'HF_NAMESPACE',
            'KAGGLE_USERNAME', 'GSC_PROPERTY', 'AI_ANSWERS_OPENAI_MODEL', 'ZENODO_ENABLED')
# What each switch is meant to be today (founder decisions to Dec 10, 2026). None = no fixed expectation.
INTENT = {'DISTRIBUTION_ENABLED': 'true', 'X_ENABLED': 'true', 'YOUTUBE_ENABLED': 'true', 'VIDEO_ENABLED': 'true',
          'EMAIL_ENABLED': 'true', 'DATASETS_ENABLED': 'true', 'DISTRIBUTION_APPROVERS': 'testing803',
          'SUBMISSIONS_ENABLED': '',            # dormant until 8 studies are published
          'ATTRIBUTION_REQUESTS_ENABLED': ''}   # dormant (no active outreach automation)


def env(n):
    return os.environ.get(n, '').strip()


def site():
    return json.load(open(os.path.join(ROOT, 'site.json')))


def http(method, url, **kw):
    import requests
    kw.setdefault('timeout', TIMEOUT)
    kw.setdefault('headers', {}).setdefault('User-Agent', UA)
    return requests.request(method, url, **kw)


def short(r):
    return f'HTTP {r.status_code}'


# Each check returns (status, detail). status: ok | fail | off (not set and not required now) | warn
def bluesky():
    if not (env('BLUESKY_HANDLE') and env('BLUESKY_APP_PASSWORD')):
        return 'fail', 'handle or app password not set'
    svc = env('BLUESKY_SERVICE') or 'https://bsky.social'
    r = http('POST', f'{svc}/xrpc/com.atproto.server.createSession',
             json={'identifier': env('BLUESKY_HANDLE'), 'password': env('BLUESKY_APP_PASSWORD')})
    if not r.ok:
        return 'fail', f'sign-in refused ({short(r)})'
    handle = r.json().get('handle')
    want = site()['social'].get('bluesky')
    return ('ok' if handle == want else 'warn'), f'signed in as {handle}' + ('' if handle == want else f' (site says {want})')


def nostr():
    if not env('NOSTR_NSEC'):
        return 'fail', 'NOSTR_NSEC not set'
    import platforms as p
    _, pub = p.nostr_keys()
    npub = p.bech32_encode('npub', bytes.fromhex(pub))
    want = site()['social'].get('nostr_npub')
    if npub != want:
        return 'fail', 'the secret key does not match the npub on the site'
    return 'ok', 'key matches the public npub on the site'


def x():
    need = ('X_CLIENT_ID', 'X_CLIENT_SECRET', 'X_REFRESH_TOKEN', 'X_TOKEN_KEY')
    if not all(env(n) for n in need):
        return 'fail', 'one of ' + ', '.join(need) + ' not set'
    # No refresh here: X refresh tokens are single-use, and only the publisher should rotate them. Instead, check the
    # stored token decrypts with the key (no network call), and say when the publisher last renewed it.
    import platforms as p
    path = os.path.join(p.STATE_DIR or '', 'x', 'refresh.enc')
    if not os.path.isfile(path):
        return 'warn', 'secrets set; no stored refresh token yet (first X post will create it)'
    try:
        fernet, _ = p._x_store(path)
        fernet.decrypt(open(path, 'rb').read())
    except Exception:
        return 'fail', 'stored refresh token does not decrypt with X_TOKEN_KEY (re-authorise, SETUP step 4)'
    when = subprocess.run(['git', '-C', p.STATE_DIR, 'log', '-1', '--format=%cs', '--', 'x/refresh.enc'],
                          capture_output=True, text=True).stdout.strip() or 'unknown'
    return 'ok', f'secrets set; stored token decrypts; last renewed by a successful X call on {when}'


def youtube():
    need = ('YOUTUBE_CLIENT_ID', 'YOUTUBE_CLIENT_SECRET', 'YOUTUBE_REFRESH_TOKEN')
    if not all(env(n) for n in need):
        return 'fail', 'one of ' + ', '.join(need) + ' not set'
    r = http('POST', 'https://oauth2.googleapis.com/token', data={
        'client_id': env('YOUTUBE_CLIENT_ID'), 'client_secret': env('YOUTUBE_CLIENT_SECRET'),
        'refresh_token': env('YOUTUBE_REFRESH_TOKEN'), 'grant_type': 'refresh_token'})
    if not r.ok:
        return 'fail', f'token refresh refused ({short(r)}, {r.json().get("error", "") if r.headers.get("content-type", "").startswith("application/json") else ""})'
    scope = r.json().get('scope', '')
    return ('ok' if 'youtube.upload' in scope else 'warn'), 'token refresh worked' + ('' if 'youtube.upload' in scope else '; upload scope missing')


def buttondown():
    if not env('BUTTONDOWN_API_KEY'):
        return 'fail', 'BUTTONDOWN_API_KEY not set'
    r = http('GET', 'https://api.buttondown.com/v1/newsletters', headers={
        'Authorization': f'Token {env("BUTTONDOWN_API_KEY")}', 'X-API-Version': '2026-04-01'})
    return ('ok', 'API key accepted') if r.ok else ('fail', f'API key refused ({short(r)})')


def openai_key():
    if not env('OPENAI_API_KEY'):
        return 'fail', 'OPENAI_TRANSLATION_KEY not set'
    r = http('GET', 'https://api.openai.com/v1/models', headers={'Authorization': f'Bearer {env("OPENAI_API_KEY")}'})
    return ('ok', 'key accepted') if r.ok else ('fail', f'key refused ({short(r)})')


def huggingface():
    if not env('HF_TOKEN'):
        return 'fail', 'HF_TOKEN not set'
    r = http('GET', 'https://huggingface.co/api/whoami-v2', headers={'Authorization': f'Bearer {env("HF_TOKEN")}'})
    if not r.ok:
        return 'fail', f'token refused ({short(r)})'
    d = r.json()
    ns = env('HF_NAMESPACE')
    names = {d.get('name')} | {o.get('name') for o in d.get('orgs', [])}
    role = (d.get('auth', {}).get('accessToken') or {}).get('role', '')
    if not ns:
        return 'fail', 'token works but variable HF_NAMESPACE not set'
    if ns not in names:
        return 'fail', f'token works but cannot see namespace {ns} (it sees: {", ".join(sorted(filter(None, names)))})'
    if role and role not in ('write', 'fineGrained'):
        return 'warn', f'token is {role}; uploads need write'
    return 'ok', f'token works ({role or "role unknown"}), namespace {ns} reachable'


def kaggle():
    if not env('KAGGLE_API_TOKEN'):
        return 'fail', 'KAGGLE_API_TOKEN not set'
    if not env('KAGGLE_USERNAME'):
        return 'fail', 'variable KAGGLE_USERNAME not set'
    try:
        r = subprocess.run(['kaggle', 'datasets', 'list', '--mine', '--csv'], capture_output=True, text=True,
                           timeout=120, env={**os.environ, 'KAGGLE_API_TOKEN': env('KAGGLE_API_TOKEN')})
    except FileNotFoundError:
        return 'warn', 'kaggle CLI not installed here; not checked'
    if r.returncode != 0:
        msg = (r.stderr or r.stdout).strip().splitlines()[-1:] or ['error']
        return 'fail', 'token refused: ' + msg[0][:120].replace(env('KAGGLE_API_TOKEN'), '***')
    return 'ok', f'token accepted (account {env("KAGGLE_USERNAME")})'


def goatcounter():
    code = site().get('goatcounter')
    if not code:
        return 'fail', 'no goatcounter code in site.json'
    r = http('GET', f'https://{code}.goatcounter.com/counter/TOTAL.json')
    return ('ok', 'public counter answers') if r.ok else ('warn', f'public counter: {short(r)} (needs "Allow adding visitor counts", SETUP 7.4)')


def indexnow():
    s = site()
    key = s.get('indexnow_key')
    if not key:
        return 'fail', 'no indexnow_key in site.json'
    r = http('GET', f'{s["base_url"]}/{key}.txt')
    return ('ok', 'key file live') if r.ok and r.text.strip() == key else ('fail', f'key file: {short(r)}')


def zenodo():
    if not env('ZENODO_TOKEN'):
        return 'off', 'not set: founder step pending (SETUP 17); studies get no DOI until it is'
    r = http('GET', 'https://zenodo.org/api/deposit/depositions?size=1', headers={'Authorization': f'Bearer {env("ZENODO_TOKEN")}'})
    return ('ok', 'token accepted for deposits') if r.ok else ('fail', f'token refused ({short(r)})')


def bing():
    if not env('BING_WEBMASTER_API_KEY'):
        return 'off', 'not set: founder step pending (SETUP 18); backlinks and search data skipped'
    r = http('GET', 'https://ssl.bing.com/webmaster/api.svc/json/GetUserSites', params={'apikey': env('BING_WEBMASTER_API_KEY')})
    return ('ok', 'API key accepted') if r.ok else ('fail', f'API key refused ({short(r)})')


def search_console():
    try:
        g = json.load(open(os.path.join(ROOT, 'tools', 'monitor', 'gsc.json')))
    except Exception:
        g = {}
    if g.get('workload_identity_provider'):
        return 'ok', 'keyless (Workload Identity Federation); tested daily by "Monitor: Search Console connection"'
    if env('GSC_SERVICE_ACCOUNT_JSON'):
        return 'ok', 'JSON key set (not exercised)'
    return 'off', 'not set: founder steps pending (SETUP 14)'


def optional(name, why):
    return lambda: (('ok', 'set (not exercised)') if env(name) else ('off', f'not set: {why}'))


CHECKS = [
    ('Bluesky', bluesky), ('Nostr', nostr), ('X (OAuth 2.0)', x), ('YouTube', youtube), ('Buttondown', buttondown),
    ('OpenAI (translation and review key)', openai_key), ('Hugging Face', huggingface), ('Kaggle', kaggle),
    ('GoatCounter', goatcounter), ('IndexNow', indexnow),
    ('Zenodo (DOIs)', zenodo), ('Bing Webmaster (links and searches)', bing),
    ('Search Console', search_console),
    ('Anthropic (AI-answer sample)', optional('ANTHROPIC_API_KEY', 'optional')),
    ('Perplexity (AI-answer sample)', optional('PERPLEXITY_API_KEY', 'optional')),
    ('Bot GitHub token (list submissions)', optional('BOT_GITHUB_TOKEN', 'dormant until 8 studies')),
]


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--state', required=True)
    ap.add_argument('--out', required=True)
    a = ap.parse_args(argv)
    import platforms
    platforms.STATE_DIR = a.state
    rows, failed = [], 0
    for name, fn in CHECKS:
        try:
            st, detail = fn()
        except Exception as e:
            st, detail = 'fail', f'{type(e).__name__}'
        failed += st == 'fail'
        rows.append((name, st, detail))
    L = [f'# Connections, {dt.date.today().isoformat()}', '',
         '**Result: ' + ('all credentials work' if not failed else f'{failed} credential(s) failing') + '**', '',
         '| Service | Status | Detail |', '|---|---|---|']
    L += [f'| {n} | {s} | {d} |' for n, s, d in rows]
    L += ['', '## Switches (repository variables)', '', '| Variable | Value | Intended |', '|---|---|---|']
    for v in SWITCHES:
        val = env(v)
        want = INTENT.get(v)
        mark = '' if want is None else ('matches' if val.lower() == want else f'**expected "{want or "unset"}"**')
        L.append(f'| {v} | {val or "(unset)"} | {mark} |')
    text = '\n'.join(L) + '\n'
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    open(a.out, 'w').write(text)
    if env('GITHUB_STEP_SUMMARY'):
        open(env('GITHUB_STEP_SUMMARY'), 'a').write(text)
    print(text)
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
