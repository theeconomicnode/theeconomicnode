#!/usr/bin/env python3
"""
bridgy.py: keeps our Bluesky account bridged to the fediverse (Mastodon, Threads and others) through Bridgy Fed
(founder approval, December 10, 2026). Bridgy Fed bridges a Bluesky account that follows its bridge account
@ap.brid.gy; after that, every post we send on Bluesky also appears in the fediverse, with no account to run there.

  python3 tools/distribute/bridgy.py            check only: prints whether we follow the bridge account
  python3 tools/distribute/bridgy.py --apply    follows it once if we do not (run by distribution-follows.yml)

Never unfollows. Off switch: [bridgy] enabled = false in distribution/communities.toml (to leave the bridge, also
unfollow @ap.brid.gy by hand, which is Bridgy Fed's documented way out). Uses the Bluesky credentials of the publisher.
"""
import argparse, os, sys, tomllib

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import communities as C  # noqa: E402
import follows as F  # noqa: E402

BRIDGE = 'ap.brid.gy'


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--apply', action='store_true')
    a = ap.parse_args(argv)
    cfg = tomllib.load(open(C.CONFIG, 'rb')).get('bridgy', {}) if os.path.isfile(C.CONFIG) else {}
    if not cfg.get('enabled'):
        print('bridgy: off in distribution/communities.toml')
        return 0
    if not (os.environ.get('BLUESKY_HANDLE') and os.environ.get('BLUESKY_APP_PASSWORD')):
        print('bridgy: Bluesky credentials missing; skipped')
        return 0
    bs = F.Bluesky()
    prof = bs._call('get', 'app.bsky.actor.getProfile', params={'actor': BRIDGE})
    if (prof.get('viewer') or {}).get('following'):
        print('bridgy: already bridged (we follow @ap.brid.gy); nothing to do')
        return 0
    if not a.apply:
        print('bridgy: not bridged yet; run with --apply to follow @ap.brid.gy')
        return 0
    bs.follow({'id': prof['did']})
    print('bridgy: followed @ap.brid.gy; Bridgy Fed bridges the account within minutes')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
