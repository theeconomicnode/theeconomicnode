"""
platforms.py: the four publishers. Each takes a post's parts for its platform and returns the public URLs.

If a thread fails after some of its parts went out, the publisher raises Partial with what was posted, so the
caller records it and never re-sends (re-sending would duplicate the parts already out).

Credentials come only from environment variables, which the GitHub Action fills from encrypted secrets:
  Bluesky   BLUESKY_HANDLE, BLUESKY_APP_PASSWORD, optional BLUESKY_SERVICE (default https://bsky.social)
  Mastodon  MASTODON_INSTANCE (e.g. https://mastodon.social), MASTODON_ACCESS_TOKEN
  Nostr     NOSTR_NSEC, optional NOSTR_RELAYS (space-separated wss:// URLs)
  X         X_CLIENT_ID, X_CLIENT_SECRET, X_REFRESH_TOKEN, X_TOKEN_KEY (and X_ENABLED=true, since X charges per post).
            OAuth 2.0 user context: X refresh tokens are single-use, so each refresh's new token is saved, encrypted
            with X_TOKEN_KEY, in the state folder (distribution-log branch). See x_access_token().
  YouTube   YOUTUBE_CLIENT_ID, YOUTUBE_CLIENT_SECRET, YOUTUBE_REFRESH_TOKEN (and YOUTUBE_ENABLED=true). Privacy is set on each
            upload (not automatic); 1 quota unit each, 100 a day (distribution/SETUP.md, "YouTube").
  Email     BUTTONDOWN_API_KEY (and EMAIL_ENABLED=true): the weekly digest (digest.py), and a correction post's [article].
  Buffer    BUFFER_API_KEY, plus TIKTOK_ENABLED / INSTAGRAM_ENABLED / THREADS_ENABLED / FACEBOOK_ENABLED = true for each
            account connected in Buffer (founder decision, December 12, 2026). These four are mirrors: they receive the
            approved posts of the other platforms (postqueue.mirror_platforms), never their own post files. Optional
            BUFFER_CHANNEL_<NAME> pins a channel id when Buffer holds more than one account of that service.
  Video     VIDEO_ENABLED=true lets posts with a [video] go out (publish.py); X also needs the media.write scope.
  Optional  LINK_TAGGING=true adds ?ref=<platform>&campaign=<post id> to links to our site (on Bluesky only in the link, not the text)
"""
import asyncio, datetime as dt, hashlib, json, os, re, time

import communities as C
import postqueue as q

TIMEOUT = 30
DEFAULT_RELAYS = 'wss://relay.damus.io wss://nos.lol wss://relay.primal.net'


class Partial(Exception):
    def __init__(self, sent, error):
        super().__init__(error)
        self.sent, self.error = sent, error


def _env(name):
    v = os.environ.get(name, '').strip()
    if not v:
        raise RuntimeError(f'{name} is not set')
    return v


def configured(platform):
    """True when the platform's credentials are present (and, for X, when paid posting is switched on)."""
    need = {
        'bluesky': ['BLUESKY_HANDLE', 'BLUESKY_APP_PASSWORD'],
        'mastodon': ['MASTODON_INSTANCE', 'MASTODON_ACCESS_TOKEN'],
        'nostr': ['NOSTR_NSEC'],
        'x': ['X_CLIENT_ID', 'X_CLIENT_SECRET', 'X_REFRESH_TOKEN', 'X_TOKEN_KEY'],
        'youtube': ['YOUTUBE_CLIENT_ID', 'YOUTUBE_CLIENT_SECRET', 'YOUTUBE_REFRESH_TOKEN'],
        'email': ['BUTTONDOWN_API_KEY'],
        **{m: ['BUFFER_API_KEY'] for m in q.MIRRORS},
    }[platform]
    switch = {'x': 'X_ENABLED', 'youtube': 'YOUTUBE_ENABLED', 'email': 'EMAIL_ENABLED',
              **{m: f'{m.upper()}_ENABLED' for m in q.MIRRORS}}.get(platform)
    if switch and os.environ.get(switch, '').strip().lower() != 'true':
        return False
    return all(os.environ.get(n, '').strip() for n in need)


def _run_thread(parts, send_one):
    """Sends parts in order. send_one(part, previous) -> (url, ref). Returns [{'url', 'id'}] per part, where id is
    what the metrics collector needs (Bluesky at-uri, Mastodon status id, Nostr event id, X post id).
    Raises Partial if a later part fails."""
    sent, prev = [], None
    for part in parts:
        try:
            url, prev = send_one(part, prev)
        except Exception as e:
            if sent:
                raise Partial(sent, f'{type(e).__name__}: {e}')
            raise
        sent.append({'url': url, 'id': prev['uri'] if isinstance(prev, dict) else prev})
    return sent


def tag_url(url, platform, campaign=None):
    """Adds ?ref=<platform>&campaign=<post id> to links to our own site. GoatCounter reads both, so the public visit
    stats show which platform and which post brought a reader. Nostr gets ref only, since its links show in full."""
    if not url.startswith(q.SITE) or 'ref=' in url:
        return url
    base, _, frag = url.partition('#')
    tag = f'ref={platform}' + (f'&campaign={campaign}' if campaign and platform != 'nostr' else '')
    return base + ('&' if '?' in base else '?') + tag + (f'#{frag}' if frag else '')


def tagging_on():
    return os.environ.get('LINK_TAGGING', '').strip().lower() == 'true'


def tag_text(text, platform, campaign=None):
    if not tagging_on():
        return text
    return q.URL_RE.sub(lambda m: tag_url(m.group(0), platform, campaign), text)


def _check(r):
    if r.status_code >= 400:
        body = r.text[:500].replace('\n', ' ')
        raise RuntimeError(f'HTTP {r.status_code} from {r.request.method} {r.url.split("?")[0]}: {body}')
    return r


# ---- Bluesky ------------------------------------------------------------------------------------------------------

def bluesky_hashtag(text, facets):
    """Adds #Bitcoin (founder, Dec 15, 2026) with its tag facet: on the line of a community tag if there is one."""
    if q.HASHTAG.lower() in text.lower():
        return text, facets
    new = text + (' ' if facets and text.rstrip().split('\n')[-1].startswith('#') else '\n\n') + q.HASHTAG
    if q.text_length('bluesky', new) > q.LIMITS['bluesky']:
        return text, facets
    start = len(new.encode()) - len(q.HASHTAG.encode())
    return new, facets + [{'index': {'byteStart': start, 'byteEnd': len(new.encode())},
                           'features': [{'$type': 'app.bsky.richtext.facet#tag', 'tag': q.HASHTAG[1:]}]}]


def bluesky(post, parts):
    import requests
    service = os.environ.get('BLUESKY_SERVICE', '').strip() or 'https://bsky.social'
    s = requests.Session()
    sess = _check(s.post(f'{service}/xrpc/com.atproto.server.createSession', timeout=TIMEOUT,
                         json={'identifier': _env('BLUESKY_HANDLE'), 'password': _env('BLUESKY_APP_PASSWORD')})).json()
    s.headers['Authorization'] = f'Bearer {sess["accessJwt"]}'
    did, handle = sess['did'], sess['handle']
    root = None

    def facets(text):
        out = []
        for m in q.URL_RE.finditer(text):
            start = len(text[:m.start()].encode())
            out.append({'index': {'byteStart': start, 'byteEnd': start + len(m.group(0).encode())},
                        'features': [{'$type': 'app.bsky.richtext.facet#link',
                                      'uri': tag_url(m.group(0), 'bluesky', post.id) if tagging_on() else m.group(0)}]})
        return out

    def send(part, prev):
        nonlocal root
        text, tag_facets = part.get('text', ''), []
        if not prev:                  # community feed tag on the first post only (communities.py)
            text, tag_facets = C.bluesky_tag(post, text)
            text, tag_facets = bluesky_hashtag(text, tag_facets)
        rec = {'$type': 'app.bsky.feed.post', 'text': text, 'langs': ['en'],
               'createdAt': dt.datetime.now(dt.timezone.utc).isoformat().replace('+00:00', 'Z')}
        if f := facets(text) + tag_facets:
            rec['facets'] = f
        images = []
        for img in part.get('images', []):
            path = post.image_path(img)
            mime, w, h = q.image_info(path)
            with open(path, 'rb') as fh:
                blob = _check(s.post(f'{service}/xrpc/com.atproto.repo.uploadBlob', data=fh.read(), timeout=TIMEOUT,
                                     headers={'Content-Type': mime})).json()['blob']
            images.append({'alt': img['alt'], 'image': blob, 'aspectRatio': {'width': w, 'height': h}})
        if images:
            rec['embed'] = {'$type': 'app.bsky.embed.images', 'images': images}
        vid = post.data.get('video')
        if vid and not prev:   # the video rides on part 1, in place of images
            path = os.path.join(post.dir, vid['file'])
            w, h = video_size(path)
            with open(path, 'rb') as fh:
                blob = _check(s.post(f'{service}/xrpc/com.atproto.repo.uploadBlob', data=fh, timeout=300,
                                     headers={'Content-Type': 'video/mp4'})).json()['blob']
            rec['embed'] = {'$type': 'app.bsky.embed.video', 'video': blob, 'alt': vid['alt'],
                            'aspectRatio': {'width': w, 'height': h}}
        if prev:
            rec['reply'] = {'root': root, 'parent': prev}
        res = _check(s.post(f'{service}/xrpc/com.atproto.repo.createRecord', timeout=TIMEOUT,
                            json={'repo': did, 'collection': 'app.bsky.feed.post', 'record': rec})).json()
        ref = {'uri': res['uri'], 'cid': res['cid']}
        root = root or ref
        return f'https://bsky.app/profile/{handle}/post/{res["uri"].rsplit("/", 1)[1]}', ref

    return _run_thread(parts, send)


# ---- Mastodon -----------------------------------------------------------------------------------------------------

def mastodon(post, parts):
    import requests
    base = _env('MASTODON_INSTANCE').rstrip('/')
    if not base.startswith('https://'):
        base = 'https://' + base
    s = requests.Session()
    s.headers['Authorization'] = f'Bearer {_env("MASTODON_ACCESS_TOKEN")}'

    def upload(img):
        path = post.image_path(img)
        mime, _, _ = q.image_info(path)
        with open(path, 'rb') as fh:
            m = _check(s.post(f'{base}/api/v2/media', timeout=TIMEOUT * 2, data={'description': img['alt']},
                              files={'file': (img['file'], fh, mime)})).json()
        for _ in range(30):              # large media is processed asynchronously
            if m.get('url'):
                return m['id']
            time.sleep(2)
            m = _check(s.get(f'{base}/api/v1/media/{m["id"]}', timeout=TIMEOUT)).json()
        raise RuntimeError(f'media {img["file"]} still processing after 60 s')

    def send(part, prev):
        idx = len(sent)
        body = {'status': tag_text(part.get('text', ''), 'mastodon', post.id), 'visibility': 'public', 'language': 'en'}
        media = [upload(i) for i in part.get('images', [])]
        if media:
            body['media_ids[]'] = media
        if prev:
            body['in_reply_to_id'] = prev
        # The idempotency key makes a retried request return the original post rather than a duplicate.
        key = hashlib.sha256(f'{post.id}/{idx}/{part.get("text", "")}'.encode()).hexdigest()
        st = _check(s.post(f'{base}/api/v1/statuses', data=body, timeout=TIMEOUT,
                           headers={'Idempotency-Key': key})).json()
        sent.append(st['id'])
        return st['url'], st['id']

    sent = []
    return _run_thread(parts, send)


# ---- Nostr --------------------------------------------------------------------------------------------------------

_B32 = 'qpzry9x8gf2tvdw0s3jn54khce6mua7l'


def _bech32_polymod(values):
    gen = [0x3b6a57b2, 0x26508e6d, 0x1ea119fa, 0x3d4233dd, 0x2a1462b3]
    chk = 1
    for v in values:
        top = chk >> 25
        chk = (chk & 0x1ffffff) << 5 ^ v
        for i in range(5):
            chk ^= gen[i] if ((top >> i) & 1) else 0
    return chk


def _hrp_expand(hrp):
    return [ord(x) >> 5 for x in hrp] + [0] + [ord(x) & 31 for x in hrp]


def _convertbits(data, frm, to, pad):
    acc = bits = 0
    out, maxv = [], (1 << to) - 1
    for b in data:
        acc = (acc << frm) | b
        bits += frm
        while bits >= to:
            bits -= to
            out.append((acc >> bits) & maxv)
    if pad and bits:
        out.append((acc << (to - bits)) & maxv)
    elif not pad and (bits >= frm or ((acc << (to - bits)) & maxv)):
        raise ValueError('invalid padding')
    return out


def bech32_decode(s, hrp):
    s = s.strip().lower()
    pos = s.rfind('1')
    if s[:pos] != hrp or pos < 1 or len(s) - pos < 7:
        raise ValueError(f'not an {hrp} string')
    data = [_B32.index(c) for c in s[pos + 1:]]
    if _bech32_polymod(_hrp_expand(hrp) + data) != 1:
        raise ValueError(f'{hrp} checksum is wrong')
    return bytes(_convertbits(data[:-6], 5, 8, False))


def bech32_encode(hrp, raw):
    data = _convertbits(raw, 8, 5, True)
    pm = _bech32_polymod(_hrp_expand(hrp) + data + [0] * 6) ^ 1
    return hrp + '1' + ''.join(_B32[d] for d in data + [(pm >> 5 * (5 - i)) & 31 for i in range(6)])


def nostr_keys():
    from coincurve import PrivateKey
    secret = bech32_decode(_env('NOSTR_NSEC'), 'nsec')
    key = PrivateKey(secret)
    return key, key.public_key_xonly.format().hex()


def nostr_event(key, pubkey, kind, content, tags, created_at=None):
    """A signed Nostr event (NIP-01): id = sha256 of the canonical serialisation, BIP-340 Schnorr signature."""
    created_at = created_at or int(time.time())
    ser = json.dumps([0, pubkey, created_at, kind, tags, content], separators=(',', ':'), ensure_ascii=False)
    eid = hashlib.sha256(ser.encode()).digest()
    sig = key.sign_schnorr(eid, os.urandom(32))
    return {'id': eid.hex(), 'pubkey': pubkey, 'created_at': created_at, 'kind': kind, 'tags': tags,
            'content': content, 'sig': sig.hex()}


async def _publish_relay(url, event):
    import websockets
    try:
        async with websockets.connect(url, open_timeout=15, close_timeout=5) as ws:
            await ws.send(json.dumps(['EVENT', event]))
            deadline = time.monotonic() + 15
            while time.monotonic() < deadline:
                msg = json.loads(await asyncio.wait_for(ws.recv(), timeout=15))
                if msg[:2] == ['OK', event['id']]:
                    return bool(msg[2]), (msg[3] if len(msg) > 3 else '')
            return False, 'no OK from relay'
    except Exception as e:
        return False, f'{type(e).__name__}: {e}'


def nostr_relays():
    return (os.environ.get('NOSTR_RELAYS', '').strip() or DEFAULT_RELAYS).split()


def nostr_send(event):
    """Publishes to every relay; succeeds when at least one accepts. Returns the list of accepting relays."""
    relays = nostr_relays()

    async def run():
        return await asyncio.gather(*[_publish_relay(r, event) for r in relays])

    results = asyncio.run(run())
    ok = [r for r, (good, _) in zip(relays, results) if good]
    if not ok:
        raise RuntimeError('no relay accepted the event: ' + '; '.join(f'{r}: {m}' for r, (_, m) in zip(relays, results)))
    return ok


def naddr(pubkey, kind, d):
    """NIP-19 naddr: a link to a replaceable event (here, a long-form article) by author, kind and identifier."""
    tlv = bytes([0, len(d.encode())]) + d.encode() + bytes([2, 32]) + bytes.fromhex(pubkey) + bytes([3, 4]) + kind.to_bytes(4, 'big')
    return bech32_encode('naddr', tlv)


def nostr_article(post, key, pubkey):
    """Publishes the post's [article] as a NIP-23 long-form event (kind 30023). Returns (url, naddr)."""
    art = post.data['article']
    d = q.article_slug(post)
    now = int(time.time())
    tags = [['d', d], ['title', art['title']], ['summary', art['summary']], ['published_at', str(now)],
            ['r', post.source], ['t', 'bitcoin'], ['t', 'economics']]
    if art.get('image'):
        tags.append(['image', art['image']])
    ev = nostr_event(key, pubkey, 30023, tag_text(art['body'], 'nostr', post.id), tags, created_at=now)
    nostr_send(ev)
    a = naddr(pubkey, 30023, d)
    return f'https://njump.me/{a}', a


def nostr(post, parts):
    key, pubkey = nostr_keys()
    root = None
    article = None
    if post.data.get('article'):
        url, a = nostr_article(post, key, pubkey)
        article = {'url': url, 'id': a}
        parts = [dict(p) for p in parts]
        parts[0]['text'] = parts[0].get('text', '') + f'\n\nFull text on Nostr: nostr:{a}'

    def send(part, prev):
        nonlocal root
        text = tag_text(part.get('text', ''), 'nostr', post.id)
        if not prev:
            text = q.with_hashtag(text, 'nostr')
        tags = []
        for img in part.get('images', []):
            mime, w, h = q.image_info(post.image_path(img))
            text += '\n\n' + img['url']
            tags.append(['imeta', f'url {img["url"]}', f'm {mime}', f'dim {w}x{h}', f'alt {img["alt"]}'])
        if prev:                         # NIP-10 marked threading
            tags += [['e', root, '', 'root'], ['e', prev, '', 'reply'], ['p', pubkey]]
        else:                            # hashtag topics on the first note (communities.py)
            tags += C.nostr_topics(post)
        ev = nostr_event(key, pubkey, 1, text, tags)
        relays = nostr_send(ev)
        root = root or ev['id']
        note = bech32_encode('note', bytes.fromhex(ev['id']))
        return f'https://njump.me/{note}', ev['id']

    if not article:
        return _run_thread(parts, send)
    try:
        return [article] + _run_thread(parts, send)
    except Partial as e:
        raise Partial([article] + e.sent, e.error)
    except Exception as e:           # the article went out but the thread did not: never resend the article
        raise Partial([article], f'{type(e).__name__}: {e}')


def bluesky_profile(profile):
    """Sets the Bluesky account's description from distribution/profile.toml [bluesky], keeping every other field of
    the profile record (display name, avatar, banner). Swaps on the record's current version, so a concurrent edit in
    the app is never overwritten silently."""
    import requests
    desc = profile['description']
    if len(desc) > 256:
        raise ValueError(f'Bluesky description is {len(desc)} characters; the limit is 256')
    service = os.environ.get('BLUESKY_SERVICE', '').strip() or 'https://bsky.social'
    s = requests.Session()
    sess = _check(s.post(f'{service}/xrpc/com.atproto.server.createSession', timeout=TIMEOUT,
                         json={'identifier': _env('BLUESKY_HANDLE'), 'password': _env('BLUESKY_APP_PASSWORD')})).json()
    s.headers['Authorization'] = f'Bearer {sess["accessJwt"]}'
    did, handle = sess['did'], sess['handle']
    r = s.get(f'{service}/xrpc/com.atproto.repo.getRecord', timeout=TIMEOUT,
              params={'repo': did, 'collection': 'app.bsky.actor.profile', 'rkey': 'self'})
    cur = _check(r).json() if r.status_code != 400 else {}
    rec = dict(cur.get('value') or {'$type': 'app.bsky.actor.profile'})
    rec['description'] = desc
    body = {'repo': did, 'collection': 'app.bsky.actor.profile', 'rkey': 'self', 'record': rec}
    if cur.get('cid'):
        body['swapRecord'] = cur['cid']
    _check(s.post(f'{service}/xrpc/com.atproto.repo.putRecord', timeout=TIMEOUT, json=body))
    return f'https://bsky.app/profile/{handle}'


def nostr_profile(profile):
    """Publishes the account's profile (kind 0) from distribution/profile.toml."""
    key, pubkey = nostr_keys()
    meta = {k: v for k, v in profile.items() if k in ('name', 'display_name', 'about', 'website', 'picture', 'banner', 'nip05', 'lud16')}
    nostr_send(nostr_event(key, pubkey, 0, json.dumps(meta, ensure_ascii=False), []))
    return f'https://njump.me/{bech32_encode("npub", bytes.fromhex(pubkey))}'


# ---- X ------------------------------------------------------------------------------------------------------------

class ProfileRefused(RuntimeError):
    """The platform refused a profile edit for good (missing scope or plan): retried only when profile.toml changes."""

STATE_DIR = None          # set by publish.py and metrics.py to the distribution-log folder
_x_token = None


def _x_store(path):
    from cryptography.fernet import Fernet
    return Fernet(_env('X_TOKEN_KEY').encode()), path


def x_access_token():
    """A fresh OAuth 2.0 access token for the X account (valid about 2 hours; cached for the run).

    The refresh token is single-use: every refresh returns a new one. The newest is kept encrypted (Fernet, key in the
    X_TOKEN_KEY secret) at <state>/x/refresh.enc on the distribution-log branch, and written before anything else
    happens, so a later failure can't lose it. The X_REFRESH_TOKEN secret is the starting point, and the fallback when
    the founder re-authorises (a new secret replaces a stored token that no longer works)."""
    global _x_token
    if _x_token:
        return _x_token
    import requests
    if not STATE_DIR:
        raise RuntimeError('state folder not set; X needs it to keep the rotating refresh token')
    fernet, path = _x_store(os.path.join(STATE_DIR, 'x', 'refresh.enc'))
    candidates = []
    if os.path.isfile(path):
        try:   # after a re-authorisation X_TOKEN_KEY is new, so the old stored token can't be read: use the secret
            with open(path, 'rb') as f:
                candidates.append(fernet.decrypt(f.read()).decode())
        except Exception:
            pass
    secret = _env('X_REFRESH_TOKEN')
    if secret not in candidates:
        candidates.append(secret)
    errors = []
    for refresh in candidates:
        r = requests.post('https://api.x.com/2/oauth2/token', timeout=TIMEOUT,
                          auth=(_env('X_CLIENT_ID'), _env('X_CLIENT_SECRET')),
                          data={'grant_type': 'refresh_token', 'refresh_token': refresh})
        if r.ok:
            tok = r.json()
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, 'wb') as f:
                f.write(fernet.encrypt(tok['refresh_token'].encode()))
            _x_token = tok['access_token']
            return _x_token
        errors.append(f'HTTP {r.status_code}: {r.text[:200]}')
    raise RuntimeError('X refresh failed (re-run the authorisation command in distribution/SETUP.md, step 4, and '
                       'update the X_REFRESH_TOKEN secret): ' + ' | '.join(errors))


def x(post, parts):
    import requests
    h = {'Authorization': f'Bearer {x_access_token()}'}

    reply0 = str(post.data.get('x_reply_to') or '') or None    # a follow-up under an already sent X post (its tweet id)

    def send(part, prev):
        prev = prev or reply0
        body = {'text': tag_text(part.get('text', ''), 'x', post.id)}
        if post.data.get('video') and not prev:
            body['media'] = {'media_ids': [x_upload_video(os.path.join(post.dir, post.data['video']['file']), h)]}
        elif part.get('images'):
            body['media'] = {'media_ids': [x_upload_image(post.image_path(img), img.get('alt', ''), h)
                                           for img in part['images'][:4]]}
        if prev:
            body['reply'] = {'in_reply_to_tweet_id': prev}
        tid = _check(requests.post('https://api.x.com/2/tweets', json=body, headers=h, timeout=TIMEOUT)).json()['data']['id']
        return f'https://x.com/i/web/status/{tid}', tid

    return _run_thread(parts, send)


def x_profile(profile):
    """Sets the X bio (PUT /2/users/me, description only; name, website and location are left as they are). A 401 or
    403 means the app's token lacks the scope or plan for profile edits: raised as ProfileRefused so it isn't retried
    every half hour."""
    import requests
    desc = profile['description']
    if len(desc) > 160:
        raise ValueError(f'X bio is {len(desc)} characters; the limit is 160')
    r = requests.put('https://api.x.com/2/users/me', json={'description': desc}, timeout=TIMEOUT,
                     headers={'Authorization': f'Bearer {x_access_token()}'})
    if r.status_code in (401, 403):
        raise ProfileRefused(f'HTTP {r.status_code} from PUT /2/users/me: {r.text[:300]}')
    _check(r)
    return 'https://x.com/theeconomicnode'


def x_upload_image(path, alt, h):
    """One chart or card image on X (founder standard, December 10, 2026: announcements carry their charts on every
    platform). X v2 media upload (initialize, append, finalize; images need no processing), then the alt text. Needs the
    media.write scope, which the video upload already uses."""
    import requests
    mime = q.image_info(path)[0]
    size = os.path.getsize(path)
    mid = _check(requests.post('https://api.x.com/2/media/upload/initialize', headers=h, timeout=TIMEOUT, json={
        'media_type': mime, 'total_bytes': size, 'media_category': 'tweet_image'})).json()['data']['id']
    with open(path, 'rb') as f:
        _check(requests.post(f'https://api.x.com/2/media/upload/{mid}/append', headers=h, timeout=120,
                             data={'segment_index': 0}, files={'media': f.read()}))
    _check(requests.post(f'https://api.x.com/2/media/upload/{mid}/finalize', headers=h, timeout=TIMEOUT))
    if alt:
        r = requests.post('https://api.x.com/2/media/metadata', headers=h, timeout=TIMEOUT,
                          json={'id': mid, 'metadata': {'alt_text': {'text': alt[:1000]}}})
        if not r.ok:
            print(f'X alt text not set for {os.path.basename(path)}: HTTP {r.status_code} {r.text[:200]}')
    return mid


def x_upload_video(path, h):
    """X v2 chunked media upload (initialize, append, finalize, then poll status). Needs the media.write scope."""
    import requests
    size = os.path.getsize(path)
    mid = _check(requests.post('https://api.x.com/2/media/upload/initialize', headers=h, timeout=TIMEOUT, json={
        'media_type': 'video/mp4', 'total_bytes': size, 'media_category': 'tweet_video'})).json()['data']['id']
    with open(path, 'rb') as f:
        i = 0
        while chunk := f.read(4 * 1024 * 1024):
            _check(requests.post(f'https://api.x.com/2/media/upload/{mid}/append', headers=h, timeout=120,
                                 data={'segment_index': i}, files={'media': chunk}))
            i += 1
    info = _check(requests.post(f'https://api.x.com/2/media/upload/{mid}/finalize', headers=h, timeout=TIMEOUT)).json()
    for _ in range(60):
        proc = (info.get('data') or {}).get('processing_info')
        if not proc or proc.get('state') == 'succeeded':
            return mid
        if proc.get('state') == 'failed':
            raise RuntimeError(f'X video processing failed: {proc}')
        time.sleep(min(proc.get('check_after_secs', 5), 30))
        info = _check(requests.get('https://api.x.com/2/media/upload', headers=h, timeout=TIMEOUT,
                                   params={'command': 'STATUS', 'media_id': mid})).json()
    raise RuntimeError('X video still processing after the time allowed')


def video_size(path):
    """(width, height) of an MP4, read with ffprobe (installed on GitHub's Ubuntu runners)."""
    import subprocess
    out = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height',
                          '-of', 'csv=p=0', path], capture_output=True, text=True, check=True).stdout.strip()
    w, h = out.split(',')[:2]
    return int(w), int(h)


# ---- YouTube ------------------------------------------------------------------------------------------------------

def youtube(post, parts):
    """Uploads [video] with the YouTube Data API (resumable upload). Privacy is set explicitly below (API uploads are not
    private by default; Google's review closed Dec 21, 2026); an upload costs 1 quota unit, the limit is 100 a day."""
    import requests
    tok = _check(requests.post('https://oauth2.googleapis.com/token', timeout=TIMEOUT, data={
        'client_id': _env('YOUTUBE_CLIENT_ID'), 'client_secret': _env('YOUTUBE_CLIENT_SECRET'),
        'refresh_token': _env('YOUTUBE_REFRESH_TOKEN'), 'grant_type': 'refresh_token'})).json()['access_token']
    vid = post.data['video']
    path = os.path.join(post.dir, vid['file'])
    desc = q.with_hashtag(tag_text(parts[0].get('text', ''), 'youtube', post.id), 'youtube')
    meta = {'snippet': {'title': vid['title'], 'description': desc, 'tags': ['bitcoin', 'economics', 'research'],
                        'categoryId': '27', 'defaultLanguage': 'en'},     # 27 = Education
            'status': {'privacyStatus': 'public', 'selfDeclaredMadeForKids': False,
                       'containsSyntheticMedia': bool(vid.get('synthetic'))}}   # AI-voice narration is disclosed
    h = {'Authorization': f'Bearer {tok}'}
    start = _check(requests.post('https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status',
                                 headers={**h, 'X-Upload-Content-Type': 'video/mp4',
                                          'X-Upload-Content-Length': str(os.path.getsize(path))},
                                 json=meta, timeout=TIMEOUT))
    with open(path, 'rb') as f:
        res = _check(requests.put(start.headers['Location'], data=f, timeout=600,
                                  headers={**h, 'Content-Type': 'video/mp4'})).json()
    out = {'url': f'https://www.youtube.com/watch?v={res["id"]}', 'id': res['id']}
    out['thumbnail'] = youtube_thumbnail(tok, res['id'], post.dir, vid, post.data.get('source'))
    return [out]


def youtube_thumbnail(tok, video_id, post_dir, vid, source):
    """Sets the study's chart as the video's thumbnail (founder, Dec 15, 2026: never a text frame). thumbnails.set works
    with the youtube.upload scope once the channel may use custom thumbnails (phone-verified). The video is already up,
    so a failure here is reported in the log and the record, never raised: raising would upload the video again."""
    import requests, tempfile
    import thumbnail as T
    try:
        with tempfile.TemporaryDirectory() as td:
            img = T.for_post(post_dir, vid, source, os.path.join(td, 'thumb.png'))
            if not img:
                print(f'  youtube {video_id}: no chart found for a thumbnail')
                return 'no chart'
            with open(img, 'rb') as f:
                _check(requests.post('https://www.googleapis.com/upload/youtube/v3/thumbnails/set',
                                     params={'videoId': video_id}, data=f.read(), timeout=TIMEOUT,
                                     headers={'Authorization': f'Bearer {tok}', 'Content-Type': 'image/png'}))
        return 'chart'
    except Exception as e:      # noqa: BLE001 (see docstring)
        print(f'  youtube {video_id}: thumbnail not set: {str(e)[:300]}')
        return f'failed: {str(e)[:200]}'


# ---- Email (Buttondown) -------------------------------------------------------------------------------------------

def send_email(subject, body, campaign):
    """Sends one email to newsletter subscribers through Buttondown (API version 2026-04-01: a new email is a draft
    unless status is about_to_send; the first send with a key needs the Live-Dangerously header). Returns {url, id}."""
    import requests
    r = _check(requests.post('https://api.buttondown.com/v1/emails', timeout=TIMEOUT, json={
        'subject': subject, 'body': tag_text(body, 'email', campaign), 'status': 'about_to_send'},
        headers={'Authorization': f'Token {_env("BUTTONDOWN_API_KEY")}', 'X-API-Version': '2026-04-01',
                 'X-Buttondown-Live-Dangerously': 'true'})).json()
    return {'url': r.get('absolute_url') or 'https://buttondown.com/theeconomicnode/archive/', 'id': r.get('id', '')}


def email(post, parts):
    """Sends a correction post's [article] to subscribers. Studies and notes reach them in the weekly digest (digest.py)."""
    art = post.data['article']
    return [send_email(art['title'], art['body'], post.id)]


def email_profile(profile):
    """Sets the Buttondown newsletter description (shown on the archive and subscribe pages) from profile.toml
    [email]. Only the description field is sent."""
    import requests
    h = {'Authorization': f'Token {_env("BUTTONDOWN_API_KEY")}', 'X-API-Version': '2026-04-01'}
    data = _check(requests.get('https://api.buttondown.com/v1/newsletters', headers=h, timeout=TIMEOUT)).json()
    items = data.get('results', data) if isinstance(data, dict) else data
    if not items:
        raise RuntimeError('Buttondown returned no newsletter for this API key')
    nl = next((n for n in items if n.get('username') == 'theeconomicnode'), items[0])
    _check(requests.patch(f'https://api.buttondown.com/v1/newsletters/{nl["id"]}', headers=h, timeout=TIMEOUT,
                          json={'description': profile['description']}))
    return f'https://buttondown.com/{nl.get("username") or "theeconomicnode"}'



# ---- Buffer: TikTok, Instagram, Threads, Facebook -------------------------------------------------------------------
# TikTok only lets audited apps post publicly and won't audit a tool that posts to its own accounts, so these four go
# through Buffer's public API (founder decision, December 12, 2026): https://developers.buffer.com. Media is uploaded to
# Buffer as bytes (single-request tus upload), then attached by asset id; posts go out at once (mode shareNow), since
# publish.py already waits for the scheduled time.

BUFFER_API = 'https://api.buffer.com'
BUFFER_UPLOADS = 'https://uploads.buffer.com/uploads'
BUFFER_SERVICE = {'tiktok': 'tiktok', 'instagram': 'instagram', 'threads': 'threads', 'facebook': 'facebook'}
_buffer_cache = {}


def _buffer_headers():
    return {'Authorization': f'Bearer {_env("BUFFER_API_KEY")}', 'Content-Type': 'application/json'}


def buffer_gql(query, variables=None):
    import requests
    r = _check(requests.post(BUFFER_API, json={'query': query, 'variables': variables or {}},
                             headers=_buffer_headers(), timeout=TIMEOUT)).json()
    if r.get('errors'):
        raise RuntimeError(f'Buffer API: {r["errors"]}'[:600])
    return r['data']


def buffer_org():
    if 'org' not in _buffer_cache:
        orgs = buffer_gql('query { account { organizations { id name } } }')['account']['organizations']
        if not orgs:
            raise RuntimeError('Buffer returned no organization for this API key')
        _buffer_cache['org'] = orgs[0]['id']
    return _buffer_cache['org']


def buffer_channel(platform):
    """The Buffer channel id for one of our accounts: BUFFER_CHANNEL_<NAME> if set, else the only connected channel
    of that service."""
    pinned = os.environ.get(f'BUFFER_CHANNEL_{platform.upper()}', '').strip()
    if pinned:
        return pinned
    if 'channels' not in _buffer_cache:
        _buffer_cache['channels'] = buffer_gql(
            'query($o: OrganizationId!) { channels(input: {organizationId: $o}) { id service name isDisconnected isLocked } }',
            {'o': buffer_org()})['channels']
    found = [c for c in _buffer_cache['channels'] if str(c.get('service', '')).lower() == BUFFER_SERVICE[platform]
             and not c.get('isDisconnected') and not c.get('isLocked')]
    if len(found) != 1:
        raise RuntimeError(f'Buffer: expected one connected {platform} channel, found {len(found)} '
                           f'(set BUFFER_CHANNEL_{platform.upper()} to choose)')
    return found[0]['id']


def buffer_upload(path):
    """Uploads one file to Buffer (single request, up to 100 MB) and waits until it is ready. Returns the asset id."""
    import base64, requests
    name = os.path.basename(path)
    meta = ','.join(f'{k} {base64.b64encode(v.encode()).decode()}' for k, v in (('filename', name), ('organizationId', buffer_org())))
    with open(path, 'rb') as f:
        data = f.read()
    r = requests.post(BUFFER_UPLOADS, data=data, timeout=600, headers={
        'Authorization': f'Bearer {_env("BUFFER_API_KEY")}', 'Tus-Resumable': '1.0.0',
        'Content-Type': 'application/offset+octet-stream', 'Upload-Length': str(len(data)), 'Upload-Metadata': meta})
    asset = _check(r).json()
    aid, wait = asset['id'], 5
    for _ in range(20):
        if asset.get('status') == 'ready':
            return aid
        if asset.get('status') == 'failed':
            raise RuntimeError(f'Buffer could not process {name}')
        time.sleep(wait)
        wait = min(wait * 2, 60)
        edges = buffer_gql('query($o: OrganizationId!, $i: [AssetId!]!) { assets(input: {organizationId: $o, ids: $i}) '
                           '{ edges { node { id status } } } }', {'o': buffer_org(), 'i': [aid]})['assets']['edges']
        asset = edges[0]['node'] if edges else {'status': 'processing'}
    raise RuntimeError(f'Buffer still processing {name} after the time allowed')


def _buffer_assets(post, part, with_video, platform=None):
    if with_video:
        return [{'video': {'id': buffer_upload(os.path.join(post.dir, post.data['video']['file']))}}]
    import tempfile, thumbnail as T
    out = []
    for i, img in enumerate(part.get('images', [])[:4]):
        path = post.image_path(img)
        if platform == 'instagram':      # a 4:5 card in the model reel's layout: label, title, the study's chart, link
            path = T.portrait(path, os.path.join(tempfile.mkdtemp(), os.path.splitext(os.path.basename(path))[0] + '-4x5.png'),
                              source=post.source, link=q.short_links(post.source or '', 'tiktok') if post.source else None)
        entry = {'id': buffer_upload(path)}
        if img.get('alt'):
            entry['metadata'] = {'altText': img['alt'][:1000]}
        out.append({'image': entry})
    return out


def buffer_create(platform, text, assets=None, metadata=None):
    inp = {'channelId': buffer_channel(platform), 'text': text, 'schedulingType': 'automatic', 'mode': 'shareNow'}
    if assets:
        inp['assets'] = assets
    if metadata:
        inp['metadata'] = metadata
    q_ = ('mutation($input: CreatePostInput!) { createPost(input: $input) { __typename '
          '... on PostActionSuccess { post { id } } ... on MutationError { message } } }')
    try:
        res = buffer_gql(q_, {'input': inp})['createPost']
    except RuntimeError as e:
        # The AI-generated flag (isAiGenerated in the platform's metadata) is new in Buffer's API; if this account or
        # schema refuses it, post without it: the caption still discloses the AI voice (AI_LINE).
        if 'isAiGenerated' not in str(e) or not _drop_ai_flag(inp):
            raise
        print(f'  {platform}: Buffer refused isAiGenerated ({str(e)[:200]}); posted with the caption disclosure only')
        res = buffer_gql(q_, {'input': inp})['createPost']
    if 'post' not in res:
        raise RuntimeError(f'Buffer refused the {platform} post: {res.get("message") or res}')
    pid = res['post']['id']
    return {'url': f'https://publish.buffer.com/post/{pid}', 'id': pid}


# Caption disclosure on mirrored videos with an AI voice (founder, Dec 15, 2026, after a TikTok notice): every narrated
# video says so in its caption as well as through the platform's AI-generated label (isAiGenerated) where Buffer has one.
AI_LINE = 'Narrated by an AI-generated voice reading the published text.'


def _drop_ai_flag(inp):
    dropped = False
    for v in (inp.get('metadata') or {}).values():
        if isinstance(v, dict) and v.pop('isAiGenerated', None) is not None:
            dropped = True
    return dropped


def _mirror(platform):
    def send(post, parts):
        if not q.mirror_fits(post, platform):
            raise RuntimeError(f'too long for {platform}; not mirrored (see check.py warnings)')
        video = bool(post.data.get('video'))
        if platform == 'threads':
            thread = []
            for i, part in enumerate(parts):
                entry = {'text': tag_text(part.get('text', ''), platform, post.id)}
                assets = _buffer_assets(post, part, video and i == 0)
                if assets:
                    entry['assets'] = assets
                thread.append(entry)
            return [buffer_create(platform, thread[0]['text'], metadata={'threads': {'thread': thread}})]
        part = parts[0]
        meta = None
        ai = video and bool(post.data['video'].get('synthetic'))
        if platform == 'instagram':
            meta = {'instagram': {'type': 'reel' if video else 'post', 'shouldShareToFeed': True}}
        if ai and platform in ('instagram', 'tiktok'):
            meta = meta or {}
            meta.setdefault(platform, {})['isAiGenerated'] = True
        text = tag_text(part.get('text', ''), platform, post.id)
        if ai and 'AI-generated voice' not in text:     # mirror_parts normally adds q.AI_VOICE_NOTE already
            text = f'{text}\n\n{AI_LINE}'
        return [buffer_create(platform, text, _buffer_assets(post, part, video, platform), meta)]
    send.__name__ = platform
    return send


tiktok, instagram, threads, facebook = (_mirror(m) for m in q.MIRRORS)


# ---- Pinning (post.toml `pin = true`; founder Dec 21, 2026) ------------------------------------------------------------
# Bluesky: the profile record's pinnedPost. Nostr: the NIP-51 pin list (kind 10001, replaceable). X, TikTok, Instagram and
# Threads offer no API to pin, so those pins are one tap in the app. A failed pin never undoes the post.

def bluesky_pin(item):
    """Pins the post (item['id'] is its {uri, cid}) on the Bluesky profile, keeping every other profile field and
    swapping on the record's current version."""
    import requests
    service = os.environ.get('BLUESKY_SERVICE', '').strip() or 'https://bsky.social'
    s = requests.Session()
    sess = _check(s.post(f'{service}/xrpc/com.atproto.server.createSession', timeout=TIMEOUT,
                         json={'identifier': _env('BLUESKY_HANDLE'), 'password': _env('BLUESKY_APP_PASSWORD')})).json()
    s.headers['Authorization'] = f'Bearer {sess["accessJwt"]}'
    did = sess['did']
    r = s.get(f'{service}/xrpc/com.atproto.repo.getRecord', timeout=TIMEOUT,
              params={'repo': did, 'collection': 'app.bsky.actor.profile', 'rkey': 'self'})
    cur = _check(r).json() if r.status_code != 400 else {}
    rec = dict(cur.get('value') or {'$type': 'app.bsky.actor.profile'})
    uri = item['id']['uri'] if isinstance(item['id'], dict) else item['id']      # the send records the at-uri only
    _, _, collection_rkey = uri.partition(f'{did}/')
    collection, _, rkey = collection_rkey.partition('/')
    post = _check(s.get(f'{service}/xrpc/com.atproto.repo.getRecord', timeout=TIMEOUT,
                        params={'repo': did, 'collection': collection, 'rkey': rkey})).json()
    rec['pinnedPost'] = {'uri': uri, 'cid': post['cid']}
    body = {'repo': did, 'collection': 'app.bsky.actor.profile', 'rkey': 'self', 'record': rec}
    if cur.get('cid'):
        body['swapRecord'] = cur['cid']
    _check(s.post(f'{service}/xrpc/com.atproto.repo.putRecord', timeout=TIMEOUT, json=body))


def nostr_pin(item):
    """Publishes the NIP-51 pin list (kind 10001) holding this note, replacing any earlier pin list."""
    key, pubkey = nostr_keys()
    nostr_send(nostr_event(key, pubkey, 10001, '', [['e', item['id']]]))


PINNERS = {'bluesky': bluesky_pin, 'nostr': nostr_pin}


PUBLISHERS = {'bluesky': bluesky, 'mastodon': mastodon, 'nostr': nostr, 'x': x, 'youtube': youtube, 'email': email,
              'tiktok': tiktok, 'instagram': instagram, 'threads': threads, 'facebook': facebook}
