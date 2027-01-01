#!/usr/bin/env python3
"""
publish.py: sends the posts in distribution/queue/ that are due, approved and not yet sent.

  python3 tools/distribute/publish.py --state <dir>             publish (the GitHub Action runs this every 30 minutes)
  python3 tools/distribute/publish.py --state <dir> --dry-run   show what would be sent; sends nothing

Nothing is sent unless every one of these holds:
  1. DISTRIBUTION_ENABLED is "true" (the master switch, a repository variable).
  2. The post passes check.py.
  3. Approval: the last commit that changed the post's folder belongs to a pull request merged into main by someone
     listed in DISTRIBUTION_APPROVERS. A post pushed straight to main, or changed after its merge outside a
     pull request, is not sent. After a history rewrite (which gives every commit a new id), the rewritten commits
     are matched to their pull requests through distribution/history-rewrite-map.tsv; see rewrite_pr().
  4. Its scheduled time has passed and it has not expired (default 72 hours after the scheduled time), so switching
     on a platform later does not flood it with old posts. Mirrors (TikTok, Instagram, Threads, Facebook) are the
     exception: they catch up on older posts, oldest first, one at a time, MIRROR_GAP_HOURS apart.
     On every other platform two different posts are never sent less than PLATFORM_GAP_MINUTES apart: the later one
     waits for a later run (steady stream; founder, December 26, 2026).
  5. The platform's credentials are present (and for X, X_ENABLED is "true", since X charges per post).
  6. The state record (one file per post and platform, kept on the distribution-log branch) shows it was not sent.

A failure before anything went out is retried on later runs, up to 3 attempts. A thread that failed part-way is
recorded as "partial" and never retried automatically, because re-sending would duplicate what went out.
The run exits non-zero after any failure, so GitHub emails the repository owner.
"""
import argparse, datetime as dt, hashlib, json, os, subprocess, sys, tomllib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postqueue as q
import review_stamp
import hooks as H
import platforms as P

MAX_ATTEMPTS = 3
# Mirrors (TikTok, Instagram, Threads, Facebook via Buffer; founder, Dec 14, 2026: everything already published gets
# posted there too). They don't expire: an older post that was never mirrored is sent later, oldest first. To keep a
# new account from posting a backlog in one burst, each mirror gets at most one send per run and MIRROR_GAP_HOURS
# between sends.
MIRROR_GAP_HOURS = 2   # was 3 (founder, Dec 16); 2 since Dec 19 so three staggered posts a day (9:45, 12:30, 16:00 NY) all mirror on time
# Steady stream (founder, December 26, 2026: "all posts on same platform should have steady stream not two separate
# posts same time"). Two different posts never go to the same platform closer together than this, whether two slots sit
# close together or a late run catches up on several due posts. The later one waits for a later run; a thread's own
# parts still go out together, as one post. Two hours is the founder's choice (December 26, 2026, 16:09Z: "Do 2 hours";
# it was 90 minutes for an hour). The three daily slots (9:45 AM, 12:30 PM, 4 PM New York) are further apart than that.
PLATFORM_GAP_MINUTES = 120
# One YouTube upload a day (founder, December 29, 2026, card "Spread the queued, reviewed videos and posts into a steady
# daily stream"): several videos booked for one slot go out one per New York calendar day, in due order. Nothing is
# re-dated, so no review is lost. Mirrors (TikTok, Instagram) follow their own spacing.
DAILY_CAP = {'youtube': 1}
BACKFILL_REASON = 'expired before the platform was switched on'
PROFILE = os.path.join(q.ROOT, 'distribution', 'profile.toml')
REWRITE_MAP = os.path.join('distribution', 'history-rewrite-map.tsv')


def rewrite_pr(sha, root=None):
    """Pull request number for a commit whose id changed in a history rewrite, or None. GitHub links a pull request
    to the commit id it merged, so after a rewrite /commits/<sha>/pulls finds nothing. The map (one line per
    rewritten merge commit: new commit id, tab, pull request number) is written by the rewrite itself; the pull
    request is still checked through the API (merged into main, by an approver) exactly as before."""
    path = os.path.join(root or q.ROOT, REWRITE_MAP)
    if not os.path.isfile(path):
        return None
    with open(path) as f:
        for line in f:
            parts = line.split()
            if len(parts) == 2 and not line.startswith('#') and parts[0] == sha and parts[1].isdigit():
                return int(parts[1])
    return None


def log(msg):
    print(msg, flush=True)


class State:
    def __init__(self, root):
        self.root = root

    def path(self, post_id, platform):
        return os.path.join(self.root, 'posts', post_id, f'{platform}.json')

    def get(self, post_id, platform):
        p = self.path(post_id, platform)
        if os.path.isfile(p):
            with open(p) as f:
                return json.load(f)
        return None

    def put(self, post_id, platform, rec):
        p = self.path(post_id, platform)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        rec['recorded_at'] = dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')
        with open(p, 'w') as f:
            json.dump(rec, f, indent=2)
            f.write('\n')


def approval(path):
    """(approved, reason) for a post folder or file. Uses git history and the GitHub API (GITHUB_REPOSITORY and
    GITHUB_TOKEN, both supplied by the Action)."""
    import requests
    approvers = {a.strip().lower() for a in os.environ.get('DISTRIBUTION_APPROVERS', '').replace(',', ' ').split() if a}
    if not approvers:
        return False, 'DISTRIBUTION_APPROVERS is not set'
    rel = os.path.relpath(path, q.ROOT)
    sha = subprocess.run(['git', 'log', '-1', '--format=%H', '--', rel], cwd=q.ROOT, capture_output=True, text=True,
                         check=True).stdout.strip()
    if not sha:
        return False, f'no commit found for {rel} (is the checkout shallow?)'
    repo, token = os.environ.get('GITHUB_REPOSITORY'), os.environ.get('GITHUB_TOKEN')
    if not repo or not token:
        return False, 'GITHUB_REPOSITORY or GITHUB_TOKEN not set'
    h = {'Authorization': f'Bearer {token}', 'Accept': 'application/vnd.github+json'}
    r = requests.get(f'https://api.github.com/repos/{repo}/commits/{sha}/pulls', headers=h, timeout=30)
    r.raise_for_status()
    prs = r.json()
    if not prs and (n := rewrite_pr(sha)):
        prs = [{'number': n, 'url': f'https://api.github.com/repos/{repo}/pulls/{n}', 'base': {'ref': 'main'},
                'merged_at': 'see pull request'}]
    for pr in prs:
        if pr.get('base', {}).get('ref') != 'main' or not pr.get('merged_at'):
            continue
        full = requests.get(pr['url'], headers=h, timeout=30)
        full.raise_for_status()
        data = full.json()
        if data.get('base', {}).get('ref') != 'main' or not data.get('merged_at'):
            continue
        by = ((data.get('merged_by') or {}).get('login') or '').lower()
        if by in approvers:
            return True, f'pull request #{pr["number"]} merged by {by}'
        return False, f'pull request #{pr["number"]} was merged by {by or "unknown"}, who is not an approver'
    return False, f'commit {sha[:7]} did not arrive through a merged pull request'


PROFILE_SENDERS = {'nostr': 'nostr_profile', 'bluesky': 'bluesky_profile', 'x': 'x_profile', 'email': 'email_profile'}


def publish_profile(state, dry, enabled):
    """Publishes the Nostr profile (kind 0), the Bluesky description, the X bio and the Buttondown newsletter
    description when distribution/profile.toml changes. Mastodon and YouTube profiles are edited by hand (SETUP.md):
    the YouTube token is upload-only. A permanent refusal (P.ProfileRefused) is recorded and not retried until the
    file changes."""
    if not os.path.isfile(PROFILE):
        return True
    with open(PROFILE, 'rb') as f:
        raw = f.read()
    digest = hashlib.sha256(raw).hexdigest()
    data = tomllib.loads(raw.decode())
    ok = True
    for platform, sender in PROFILE_SENDERS.items():
        prof = data.get(platform)
        if not prof or not P.configured(platform):
            continue
        rec = state.get('_profile', platform)
        if rec and rec.get('sha256') == digest:
            continue
        if dry or not enabled:
            log(f'[profile] {platform}: would publish profile {prof}')
            continue
        approved, why = approval(PROFILE)
        if not approved:
            log(f'[profile] {platform}: not published: not approved ({why})')
            continue
        try:
            url = getattr(P, sender)(prof)
            state.put('_profile', platform, {'status': 'posted', 'sha256': digest, 'urls': [url]})
            log(f'[profile] {platform}: published {url}')
        except P.ProfileRefused as e:
            state.put('_profile', platform, {'status': 'refused', 'sha256': digest, 'error': str(e)[:300]})
            log(f'[profile] {platform}: REFUSED (not retried until profile.toml changes): {e}')
        except Exception as e:
            log(f'[profile] {platform}: FAILED {type(e).__name__}: {e}')
            ok = False
    return ok


def overdue_alert(post, now, why):
    """Dec 19, 2026 (founder: "important we learn the cause"): a post whose slot passed over an hour ago and has not been
    sent on any platform is a missed post. The #6 launch thread sat "held: not yet re-voiced" for 9 hours with only a log
    line. Print a GitHub annotation (shows on the run and in the workflow summary; a warning, it does not fail the run) so a due post that is blocked is
    never silent; the daily audit also lists these."""
    try:
        late = (now - post.scheduled).total_seconds() / 3600
    except Exception:
        return
    if late > 1:
        print(f'::warning title=Held post missed its slot::{post.id} was due {late:.1f} h ago and has not gone out: {why}')


def save_holds(root, holds, now):
    """holds.json on the distribution-log branch: every unsent post a content rule is holding, with its slot and the reason
    (outside audit phase 5, approved December 30, 2026). A hold is the rules working, so it never fails the run: red means
    a real fault (a failed or partial send, a broken queue). The daily audit lists the ones whose slot has passed.
    "since" survives from run to run, and the file is rewritten only when something changed."""
    path = os.path.join(root, 'holds.json')
    try:
        with open(path, encoding='utf-8') as f:
            old = json.load(f)
    except (OSError, ValueError):
        old = {}
    new = {pid: {'since': (old.get(pid) or {}).get('since') or now.isoformat(timespec='seconds'), **h}
           for pid, h in sorted(holds.items())}
    if new != old or not os.path.exists(path):
        os.makedirs(root, exist_ok=True)
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(new, f, indent=2, ensure_ascii=False)
            f.write('\n')


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--state', required=True, help='folder holding the sent records (the distribution-log branch)')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args(argv)
    now = dt.datetime.now(dt.timezone.utc)
    enabled = os.environ.get('DISTRIBUTION_ENABLED', '').strip().lower() == 'true'
    dry = a.dry_run or not enabled
    if not enabled:
        log('DISTRIBUTION_ENABLED is not "true": dry run only, nothing will be sent.')
    state = State(a.state)
    P.STATE_DIR = a.state
    ok = True

    posts, errors = q.load_all()
    for e in errors:
        log(f'ERROR {e}')
        ok = False
    published = q.published_slugs()
    configured = {p: P.configured(p) for p in q.PLATFORMS + q.MIRRORS}
    log('Platforms switched on: ' + (', '.join(p for p, c in configured.items() if c) or 'none'))
    ok &= publish_profile(state, dry, enabled)

    holds = {}

    def hold_post(post, why, late=None):
        """Record a post that a content rule is holding, unless it has gone to every platform and mirror that is switched
        on. Returns False for a post with no usable slot: that is a broken post, not a held one."""
        if not isinstance(post.scheduled, dt.datetime) or post.scheduled.tzinfo is None:
            log(f'ERROR [{post.id}] "scheduled" must be a date and time with a time zone')
            return False
        left = [p for p in post.platforms + q.mirror_platforms(post) if configured.get(p) and needs_send(state.get(post.id, p), p)]
        if left and not (post.expired(now) and all(p in q.MIRRORS for p in left)):    # old posts' mirrors are no longer awaited
            holds[post.id] = {'due': post.scheduled.isoformat(), 'reason': why[:300], 'platforms': left}
            overdue_alert(post, now, late or why)
        return True

    last_mirror = mirror_last_sent(state)
    # Deleted posts (distribution/retract.toml) are never sent again, not even to a mirror that was switched on later
    # (founder, Dec 16, 2026: delete and redo; the old text must never go out).
    import retract
    retracted = {e['id'] for e in retract.entries() if e.get('id')}
    last_sent = platform_last_sent(state, skip=retracted)
    released = voice_released()
    for post in sorted(posts, key=lambda p: str(p.scheduled)):
        if post.id in retracted:
            continue
        if (released is not None and post.kind in ('study', 'video') and post.id not in released
                and not any(state.get(post.id, p) for p in post.platforms)):
            # founder, Dec 17, 2026 22:51Z: nothing goes out in the old voice. A post not yet sent waits until it has been
            # rewritten to distribution/VOICE.md and its id is listed in distribution/voice-released.txt.
            log(f'[{post.id}] held: not yet re-voiced (add its id to distribution/voice-released.txt once rewritten)')
            ok &= hold_post(post, 'not yet re-voiced: not in voice-released.txt')
            continue
        E, _ = q.check_post(post, published)
        if E and E == q.check_review(post)[0]:      # nothing wrong but open review findings: held, not broken
            log(f'[{post.id}] held: {E[0]}')
            ok &= hold_post(post, E[0])
            continue
        if E:
            log(f'[{post.id}] skipped: fails check.py ({E[0]})')
            overdue_alert(post, now, f'fails check.py ({E[0]})')
            ok = False
            continue
        if post.data.get('video') and os.environ.get('VIDEO_ENABLED', '').strip().lower() != 'true':
            log(f'[{post.id}] video post: VIDEO_ENABLED is not "true"; waiting')
            continue
        if not post.due(now) and launch_early(post, now):
            log(f'[{post.id}] launch thread: its page is live, sending now instead of waiting for {post.scheduled.isoformat()}')
        elif not post.due(now):
            log(f'[{post.id}] scheduled for {post.scheduled.isoformat()}: not yet due')
            continue
        targets = post.platforms + q.mirror_platforms(post)
        if post.data.get('pin') and not dry:
            for p in post.platforms:       # a pin that failed or was added later is retried until it holds
                rec = state.get(post.id, p) or {}
                if p in P.PINNERS and rec.get('status') == 'posted' and not rec.get('pinned') and rec.get('ids'):
                    try:
                        P.PINNERS[p]({'id': rec['ids'][0]})
                        state.put(post.id, p, {**rec, 'pinned': True})
                        log(f'[{post.id}] {p}: pinned')
                    except Exception as e:
                        log(f'::error title=Pin failed::[{post.id}] {p}: {type(e).__name__}: {e}')
        pending = [p for p in targets if needs_send(state.get(post.id, p), p)]
        if not pending:
            continue
        # a post waiting only for its capped platform's next free day gets a week of grace instead of 72 hours
        if post.expired(now) and not (any(p in DAILY_CAP for p in pending) and not post.expired(now - dt.timedelta(days=7))):
            for p in [p for p in pending if p not in q.MIRRORS]:
                if not state.get(post.id, p):
                    log(f'[{post.id}] {p}: expired before it could be sent; recorded as skipped')
                    if not dry:
                        state.put(post.id, p, {'status': 'skipped', 'reason': BACKFILL_REASON})
            pending = [p for p in pending if p in q.MIRRORS]
            if not pending:
                continue
        # founder, Dec 21, 2026: nothing goes public in the old voice, in any format, and no video unless it matches the
        # live page. Applied to whatever is still unsent, whenever it was slotted and wherever else it already went.
        import check as _check
        hold = _check.media_mismatch(post)
        hold = (f'its video no longer matches the live page ({hold[:120]})' if hold else
                'old voice in its first part (' + ', '.join(_check.voice_trips(post, always=True)) + ')'
                if _check.voice_trips(post, always=True) else '')
        if hold:
            log(f'[{post.id}] held for {", ".join(pending)}: {hold}; rewrite or rebuild it before release')
            ok &= hold_post(post, hold, hold[:60])
            continue
        if q.needs_review(post) and q.current_review(post)[1] is None:
            # never sent unreviewed (founder, Dec 17, 2026: reviews run nightly once a post is within a week of its slot)
            log(f'[{post.id}] due, but its current text has no outside review yet: waiting for the nightly review '
                '(or dispatch distribution-review.yml)')
            ok &= hold_post(post, 'no outside review of its current text yet (dispatch distribution-review.yml)')
            continue
        if q.needs_review(post) and not review_stamp.genuine(q.current_review(post)[1]):
            # security audit SEC-03, Dec 30, 2026: a review counts only if the review job wrote it
            log(f'[{post.id}] held: its review record has no valid stamp from the review job; dispatch distribution-review.yml '
                'for this post (it reviews an unstamped post again)')
            ok &= hold_post(post, 'its review was not written by the review job (dispatch distribution-review.yml)')
            continue
        if not dry:
            approved, why = approval(post.dir)
            if not approved:
                log(f'[{post.id}] not sent: not approved ({why})')
                ok &= hold_post(post, f'not approved ({why})')
                continue
            log(f'[{post.id}] approved: {why}')
        for p in pending:
            if not configured[p]:
                log(f'[{post.id}] {p}: platform not switched on; waiting')
                continue
            if p in q.MIRRORS:
                wait = mirror_wait(last_mirror.get(p), now)
                if wait:
                    log(f'[{post.id}] {p}: spacing mirror posts; next one after {wait:%Y-%m-%d %H:%M} UTC')
                    continue
            else:
                wait = platform_wait(last_sent.get(p), now) or daily_cap_wait(p, last_sent.get(p), now)
                if wait:
                    log(f'[{post.id}] {p}: steady stream, another post went out less than {PLATFORM_GAP_MINUTES} minutes ago; '
                        f'this one goes after {wait:%Y-%m-%d %H:%M} UTC')
                    continue
            parts = q.mirror_parts(post, p) if p in q.MIRRORS else post.parts(p)
            if p == 'nostr' and post.data.get('video'):
                # Nostr has no video upload: the note links the YouTube upload, so it waits until that is out.
                yt = state.get(post.data['video'].get('youtube_from') or post.id, 'youtube') or {}
                if yt.get('status') != 'posted' or not yt.get('urls'):
                    log(f'[{post.id}] nostr: waiting for the YouTube upload, which its note links')
                    continue
                parts = [dict(x) for x in parts]
                parts[0]['text'] = parts[0].get('text', '').rstrip() + f'\n\nWatch the video: {yt["urls"][0]}'
            if p in q.MIRRORS and not q.mirror_fits(post, p):
                log(f'[{post.id}] {p}: too long to mirror; recorded as skipped')
                if not dry:
                    state.put(post.id, p, {'status': 'skipped', 'reason': 'text over the platform limit; not mirrored'})
                continue
            if p in q.MIRRORS:
                last_mirror[p] = now
            elif dry:
                last_sent[p] = now      # so a dry run shows what one real run would send
            if dry:
                log(f'[{post.id}] {p}: would send {len(parts)} part(s)')
                continue
            prev = state.get(post.id, p) or {}
            try:
                fetch_release_video(post)
                sent = P.PUBLISHERS[p](post, parts)
                last_sent[p] = now      # only once something really went out: a failed send holds nothing back
                state.put(post.id, p, {'status': 'posted', 'urls': [x['url'] for x in sent], 'sent_at': now.isoformat(timespec='seconds'),
                                       'ids': [x['id'] for x in sent], 'labels': {**post.labels, 'opening': H.opening_kind(parts[0].get('text', '')) if parts else 'finding', 'length': H.length_kind(parts[0].get('text', '')) if parts else ''},
                                       'scheduled': post.scheduled.isoformat(), 'kind': post.kind, 'label_version': H.VERSION,
                                       **({'thumbnail': sent[0]['thumbnail']} if 'thumbnail' in sent[0] else {})})
                log(f'[{post.id}] {p}: posted {sent[0]["url"]}')
                if post.data.get('pin') and p in P.PINNERS:
                    try:
                        P.PINNERS[p](sent[0])
                        state.put(post.id, p, {**state.get(post.id, p), 'pinned': True})
                        log(f'[{post.id}] {p}: pinned')
                    except Exception as e:      # the post stands; a pin that failed is retried by hand
                        log(f'::error title=Pin failed::[{post.id}] {p}: {type(e).__name__}: {e}')
            except P.Partial as e:
                last_sent[p] = now
                state.put(post.id, p, {'status': 'partial', 'urls': [x['url'] for x in e.sent], 'sent_at': now.isoformat(timespec='seconds'),
                                       'ids': [x['id'] for x in e.sent], 'labels': {**post.labels, 'opening': H.opening_kind(parts[0].get('text', '')) if parts else 'finding', 'length': H.length_kind(parts[0].get('text', '')) if parts else ''},
                                       'scheduled': post.scheduled.isoformat(), 'kind': post.kind, 'label_version': H.VERSION, 'error': e.error})
                log(f'[{post.id}] {p}: PARTIAL, {len(e.sent)} of {len(parts)} parts out; not retried. {e.error}')
                ok = False
            except Exception as e:
                n = prev.get('attempts', 0) + 1
                state.put(post.id, p, {'status': 'failed', 'attempts': n, 'error': f'{type(e).__name__}: {e}'})
                log(f'[{post.id}] {p}: FAILED (attempt {n} of {MAX_ATTEMPTS}): {type(e).__name__}: {e}')
                ok = False
    if not dry:
        save_holds(a.state, holds, now)
    log(f'Result: {"no faults" if ok else "FAULTS above need fixing"}; {len(holds)} post(s) held by a content rule'
        + (': ' + ', '.join(sorted(holds)) if holds else ''))
    return 0 if ok else 1


LAUNCH_EARLY_HOURS = 4   # a launch thread may go this long before its slot, once its page is live


def page_live(url):
    """True when the study page answers 200 (HEAD, 10 second limit)."""
    import urllib.request
    try:
        req = urllib.request.Request(url, method='HEAD', headers={'User-Agent': 'theeconomicnode-publisher'})
        with urllib.request.urlopen(req, timeout=10) as r:
            return r.status == 200
    except Exception:
        return False


def launch_early(post, now):
    """Founder, Dec 28, 2026: the launch thread goes out when the study is released, not at a fixed later time. A post
    labelled slot = "launch" is due as soon as its source page is live, from LAUNCH_EARLY_HOURS before its slot.
    The slot time stays the latest it may go (and the time the page-live check is skipped for)."""
    if post.labels.get('slot') != 'launch' or not isinstance(post.scheduled, dt.datetime):
        return False
    if not post.scheduled - dt.timedelta(hours=LAUNCH_EARLY_HOURS) <= now < post.scheduled:
        return False
    src = post.data.get('source')
    return bool(src) and page_live(src)


def voice_released():
    path = os.path.join(os.path.dirname(q.QUEUE), 'voice-released.txt')
    if not os.path.exists(path):
        return None  # no list: the hold is off (publisher tests, other repositories)
    return {l.strip() for l in open(path) if l.strip() and not l.startswith('#')}


def needs_send(rec, platform):
    """True when this post still has to go to this platform: never tried, failed with attempts left, or (mirrors only)
    skipped earlier because it expired before the mirror was switched on."""
    if not rec:
        return True
    if rec.get('status') == 'failed' and rec.get('attempts', 0) < MAX_ATTEMPTS:
        return True
    return platform in q.MIRRORS and rec.get('status') == 'skipped' and rec.get('reason') == BACKFILL_REASON


def mirror_last_sent(state):
    """{mirror platform: time of its latest send attempt} from the state records."""
    last = {}
    root = os.path.join(state.root, 'posts')
    for pid in (os.listdir(root) if os.path.isdir(root) else []):
        for p in q.MIRRORS:
            rec = state.get(pid, p)
            if rec and rec.get('status') in ('posted', 'partial', 'failed') and rec.get('recorded_at'):
                t = dt.datetime.fromisoformat(rec['recorded_at'])
                if p not in last or t > last[p]:
                    last[p] = t
    return last


def platform_last_sent(state, skip=()):
    """{platform: time its latest post went out} for the platforms that are not mirrors, from the state records. Posts
    in skip (deleted ones: their replacement must not wait for them) do not count."""
    last = {}
    root = os.path.join(state.root, 'posts')
    for pid in (os.listdir(root) if os.path.isdir(root) else []):
        if pid in skip:
            continue
        for p in q.PLATFORMS:
            rec = state.get(pid, p)
            when = rec and (rec.get('sent_at') or rec.get('recorded_at'))   # sent_at since Dec 26, 2026: a later pin does not move it
            if rec and rec.get('status') in ('posted', 'partial') and when:
                t = dt.datetime.fromisoformat(when)
                if p not in last or t > last[p]:
                    last[p] = t
    return last


def platform_wait(last, now):
    """None when a platform may take another post now, else the time it may take the next one (PLATFORM_GAP_MINUTES)."""
    if last is None:
        return None
    nxt = last + dt.timedelta(minutes=PLATFORM_GAP_MINUTES)
    return nxt if nxt > now else None


def daily_cap_wait(platform, last, now):
    """None when the platform's once-a-day cap (DAILY_CAP) allows a post now, else the start of the next New York day.
    Only the most recent send is known here, which is enough: sends go out in time order."""
    if last is None or platform not in DAILY_CAP:
        return None
    from zoneinfo import ZoneInfo
    ny = ZoneInfo('America/New_York')
    day = last.astimezone(ny).date()
    if now.astimezone(ny).date() != day:
        return None
    nxt = dt.datetime.combine(day + dt.timedelta(days=1), dt.time(0, 0), tzinfo=ny)
    return nxt.astimezone(dt.timezone.utc)


def mirror_wait(last, now):
    """None when a mirror may send now, else the time it may send next."""
    if last is None:
        return None
    nxt = last + dt.timedelta(hours=MIRROR_GAP_HOURS)
    return nxt if nxt > now else None


def fetch_release_video(post):
    """A long narrated video is kept in a GitHub release (tools/media/make_media.py), not in the queue. Download it into the
    post folder and refuse to send unless its sha256 matches the one the approved post names."""
    vid = post.data.get('video') or {}
    if not vid.get('release'):
        return
    path = os.path.join(post.dir, vid['file'])
    if not os.path.isfile(path):
        import urllib.request
        url = f'https://github.com/{os.environ.get("GITHUB_REPOSITORY", "theeconomicnode/theeconomicnode")}/releases/download/{vid["release"]}/{vid["file"]}'
        urllib.request.urlretrieve(url, path)
    h = hashlib.sha256(open(path, 'rb').read()).hexdigest()
    if h != vid['sha256']:
        os.remove(path)
        raise RuntimeError(f'{vid["release"]}/{vid["file"]}: sha256 {h} does not match the approved {vid["sha256"]}')


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
