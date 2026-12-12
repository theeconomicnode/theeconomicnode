#!/usr/bin/env python3
"""
gsc_verify.py: make the Search Console service account a verified owner of theeconomicnode.com by DNS, without the
Search Console "Add user" screen (which rejects new service-account emails: Google bug since April 2026).

  python3 tools/monitor/gsc_verify.py token    print the DNS TXT record Google wants (public by design)
  python3 tools/monitor/gsc_verify.py verify   once the TXT record is live: verify, then add the Search Console property

Needs GSC_ACCESS_TOKEN with the scopes siteverification and webmasters (search-verify.yml mints it keylessly), and the
Site Verification API enabled in the Google Cloud project (distribution/SETUP.md section 14, step 10). The monthly
report itself keeps a read-only token.
"""
import json, os, sys, urllib.error, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DOMAIN = json.load(open(os.path.join(ROOT, 'site.json')))['domain']
SV = 'https://www.googleapis.com/siteVerification/v1'
SITE = {'type': 'INET_DOMAIN', 'identifier': DOMAIN}


def call(method, url, tok, body=None):
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body is not None else None, method=method,
                                 headers={'Authorization': f'Bearer {tok}', 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            raw = r.read()
            return r.status, (json.loads(raw) if raw else {})
    except urllib.error.HTTPError as e:
        return e.code, {'error': e.read().decode(errors='replace')[:600]}


def main(step, tok):
    lines = []
    if step == 'token':
        code, res = call('POST', f'{SV}/token', tok, {'site': SITE, 'verificationMethod': 'DNS_TXT'})
        lines.append(f'TXT record for {DOMAIN} (Host @): {res["token"]}' if code == 200 else f'FAILED token: HTTP {code} {res}')
        ok = code == 200
    elif step == 'verify':
        code, res = call('POST', f'{SV}/webResource?verificationMethod=DNS_TXT', tok, {'site': SITE})
        lines.append('Verified owner: yes' if code == 200 else f'FAILED verify: HTTP {code} {res} (TXT record not live yet? DNS can take an hour)')
        ok = code == 200
        if ok:
            prop = urllib.parse.quote(f'sc-domain:{DOMAIN}', safe='')
            code, res = call('PUT', f'https://www.googleapis.com/webmasters/v3/sites/{prop}', tok)
            ok = code in (200, 204)
            lines.append('Search Console property added: yes' if ok else f'FAILED add property: HTTP {code} {res}')
    else:
        lines.append(f'unknown step {step!r}'); ok = False
    print('\n'.join(lines))
    if os.environ.get('GITHUB_STEP_SUMMARY'):
        open(os.environ['GITHUB_STEP_SUMMARY'], 'a').write('## Search Console ownership by DNS\n\n' + '\n'.join(f'- {x}' for x in lines) + '\n')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else '', os.environ.get('GSC_ACCESS_TOKEN', '')))
