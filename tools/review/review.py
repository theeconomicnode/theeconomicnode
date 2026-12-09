#!/usr/bin/env python3
"""
review.py: independent cross-model review for The Economic Node, through OpenAI's Batch API (half price, results within 24 h).

Runs on the founder's PC. The API key is read from ~/.config/openai/key and never printed or sent anywhere but OpenAI.
No dependencies beyond Python 3.

  python3 review.py submit BRIEF.md FILE [FILE ...]   send the brief plus the files as one review request
  python3 review.py fetch                             check the latest request; when done, save the review and print its cost

The review is saved as review_<batch id>.md next to this script. The state of the latest request is kept in review_state.json.
"""
import json, os, sys, time, uuid, urllib.request, urllib.error

MODEL = 'gpt-6.2-sol'
PRICE = {'gpt-6.2-sol': (1.00, 5.00)}           # batch USD per 1M tokens (input, output); check openai.com/api/pricing
API = 'https://api.openai.com/v1'
HERE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(HERE, 'review_state.json')
MAX_BYTES = 600_000                             # refuse oversized requests (about 150k tokens)

def key():
    p = os.path.expanduser('~/.config/openai/key')
    try:
        return open(p).read().strip()
    except FileNotFoundError:
        sys.exit(f'No API key at {p}. See the setup command.')

def call(method, path, body=None, headers=None, raw=False):
    req = urllib.request.Request(API + path, data=body, method=method,
                                 headers={'Authorization': 'Bearer ' + key(), **(headers or {})})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            data = r.read()
    except urllib.error.HTTPError as e:
        sys.exit(f'OpenAI error {e.code}: {e.read().decode(errors="replace")[:500]}')
    return data if raw else json.loads(data)

def submit(brief, files):
    parts = []
    for f in files:
        parts.append(f'===== FILE: {os.path.basename(f)} =====\n' + open(f, encoding='utf-8', errors='replace').read())
    content = '\n\n'.join(parts)
    system = open(brief, encoding='utf-8').read()
    size = len(content.encode()) + len(system.encode())
    if size > MAX_BYTES: sys.exit(f'Request is {size:,} bytes; limit {MAX_BYTES:,}. Send fewer or smaller files.')
    line = json.dumps({'custom_id': 'review', 'method': 'POST', 'url': '/v1/chat/completions',
                       'body': {'model': MODEL, 'reasoning_effort': 'high',
                                'messages': [{'role': 'system', 'content': system}, {'role': 'user', 'content': content}]}})
    b = uuid.uuid4().hex
    body = (f'--{b}\r\nContent-Disposition: form-data; name="purpose"\r\n\r\nbatch\r\n'
            f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="review.jsonl"\r\nContent-Type: application/jsonl\r\n\r\n'
            ).encode() + line.encode() + f'\r\n--{b}--\r\n'.encode()
    up = call('POST', '/files', body, {'Content-Type': f'multipart/form-data; boundary={b}'})
    batch = call('POST', '/batches', json.dumps({'input_file_id': up['id'], 'endpoint': '/v1/chat/completions',
                                                 'completion_window': '24h'}).encode(), {'Content-Type': 'application/json'})
    json.dump({'batch': batch['id'], 'submitted': time.strftime('%Y-%m-%d %H:%M'), 'brief': os.path.basename(brief),
               'files': [os.path.basename(f) for f in files], 'bytes': size}, open(STATE, 'w'), indent=1)
    print(f'Submitted {len(files)} files ({size:,} bytes) with brief {os.path.basename(brief)}. Batch {batch["id"]}.')
    print('Run "python3 review.py fetch" later; results usually take minutes to a few hours.')

def fetch():
    if not os.path.exists(STATE): sys.exit('Nothing submitted yet.')
    st = json.load(open(STATE))
    b = call('GET', f'/batches/{st["batch"]}')
    if b['status'] != 'completed':
        sys.exit(f'Status: {b["status"]} (submitted {st["submitted"]}). Try again later.')
    if not b.get('output_file_id'):
        err = call('GET', f'/files/{b["error_file_id"]}/content', raw=True).decode()[:800] if b.get('error_file_id') else 'no output'
        sys.exit(f'Batch finished without a review: {err}')
    res = json.loads(call('GET', f'/files/{b["output_file_id"]}/content', raw=True).decode().splitlines()[0])
    body = res['response']['body']
    text = body['choices'][0]['message']['content']
    u = body.get('usage', {})
    pin, pout = PRICE.get(MODEL, (0, 0))
    cost = u.get('prompt_tokens', 0) / 1e6 * pin + u.get('completion_tokens', 0) / 1e6 * pout
    out = os.path.join(HERE, f'review_{st["batch"]}.md')
    with open(out, 'w', encoding='utf-8') as f:
        f.write(f'<!-- model {MODEL}; brief {st["brief"]}; files {", ".join(st["files"])}; submitted {st["submitted"]}; '
                f'tokens in {u.get("prompt_tokens")}, out {u.get("completion_tokens")}; cost ${cost:.2f} -->\n\n{text}\n')
    print(f'Review saved: {out}')
    print(f'Tokens: {u.get("prompt_tokens"):,} in, {u.get("completion_tokens"):,} out. Cost about ${cost:.2f}.')

if __name__ == '__main__':
    if len(sys.argv) >= 4 and sys.argv[1] == 'submit': submit(sys.argv[2], sys.argv[3:])
    elif len(sys.argv) == 2 and sys.argv[1] == 'fetch': fetch()
    else: sys.exit(__doc__)
