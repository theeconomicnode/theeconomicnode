"""
communities.py: joins our posts to community feeds and hashtag topics (distribution/communities.toml; PLAYBOOK.md
section 7e). Used by platforms.py at send time.

  bluesky_tag(post, text)  -> (text, facets): the first post of a thread gets one feed tag (e.g. #EconSky) at its end,
                              with an app.bsky.richtext.facet#tag, if the post's kind fits and the result stays within
                              Bluesky's 300-character limit. Otherwise the text is returned unchanged.
  nostr_topics(post)       -> [['t', 'bitcoin'], ...] for the first note of a thread.
"""
import os, tomllib

import postqueue as q

CONFIG = os.path.join(q.ROOT, 'distribution', 'communities.toml')


def config():
    if os.environ.get('COMMUNITY_TAGS', '').strip().lower() == 'false' or not os.path.isfile(CONFIG):
        return {}
    with open(CONFIG, 'rb') as f:
        c = tomllib.load(f)
    return c if c.get('enabled') else {}


def bluesky_tag(post, text, cfg=None):
    cfg = config() if cfg is None else cfg
    tags = [t for t in cfg.get('bluesky', {}).get('tag', []) if (post.kind or '') in t.get('kinds', [])]
    if not tags or '#' + tags[0]['tag'].lower() in text.lower():
        return text, []
    tag = tags[0]['tag']
    new = text.rstrip() + f'\n\n#{tag}'
    if q.text_length('bluesky', new) > q.LIMITS['bluesky']:
        return text, []
    start = len(new.encode()) - len(f'#{tag}'.encode())
    facet = {'index': {'byteStart': start, 'byteEnd': len(new.encode())},
             'features': [{'$type': 'app.bsky.richtext.facet#tag', 'tag': tag}]}
    return new, [facet]


def nostr_topics(post, cfg=None):
    cfg = config() if cfg is None else cfg
    return [['t', t] for t in cfg.get('nostr', {}).get('topics', [])]
