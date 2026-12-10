# Post queue

One folder per post: `distribution/queue/<id>/post.toml`, with any images in the same folder. The folder name is the post's id. Rules for what a post may say are in `../PLAYBOOK.md`; how it gets sent is in `tools/distribute/publish.py`.

A post is sent when it has been merged to `main` through a pull request by an approver, its scheduled time has passed, and its platform is switched on. Each platform gets it once; the record is kept on the `distribution-log` branch. Leave sent posts in place: the record, not the folder, prevents re-sending, and the folder is the public copy of what was said.

## Format

```toml
id = "2027-01-study-1-thread"        # must equal the folder name
kind = "study"                        # study | note | statistics | correction | announcement | test | video
scheduled = 2027-01-14T15:00:00Z      # UTC; sent at the first run after this (runs every 30 minutes)
platforms = ["bluesky", "nostr", "x"]   # also: mastodon (off), email (corrections only), youtube (video posts only)
source = "https://theeconomicnode.com/research/<slug>/"   # required except for announcements and tests
expires_after_hours = 72              # optional; default 72; 0 (never) is allowed only for tests
allow_hex = []                        # optional; 64-character hashes the post is meant to show (e.g. a protocol hash)

[labels]                              # optional: presentation only, for the weekly metrics (PLAYBOOK.md section 13)
format = "thread"
hook = "number"
angle = "finding"                     # editorial format (PLAYBOOK.md section 7a)
slot = "launch"                       # launch | follow-up | update: takes one of the week's four publication days

# review.json / review.md in the folder are written by the outside review workflow (PLAYBOOK.md section 7b)

[[claims]]                            # required for study, note and correction posts
claim = "<the claim, as worded in the post>"
support = "<section>: '<the published sentence>'"

[[parts]]                             # one [[parts]] per post in the thread, in order
text = """First post of the thread."""

[[parts]]
text = """Second post, with a chart."""
[[parts.images]]
file = "chart.png"                    # PNG or JPEG in this folder, under 950 KB
alt = "Line chart of ... (at least 40 characters; see PLAYBOOK.md section 9)"
url = "https://theeconomicnode.com/research/<slug>/chart.png"   # required when Nostr is a platform

[[variants.x.parts]]                  # optional: different parts for one platform (bluesky, mastodon, nostr or x)
text = """Shorter version for X, without the link."""

[article]                             # optional, study/note/correction with Nostr: a long-form copy (NIP-23)
title = "<the page's title>"
summary = "<the page's published summary, word for word>"
body = """<Markdown copy of the published page, ending with a link to it>"""
image = "https://theeconomicnode.com/research/<slug>/card.png"   # optional
# slug = "..."                        # optional; defaults to the page path, so a corrected copy replaces the old one
```

A video post (`kind = "video"`, platforms drawn from bluesky, x and youtube) adds:

```toml
[video]
file = "video.mp4"                    # made by tools/distribute/video.py, in this folder
title = "<the study's title>"         # YouTube title, at most 100 characters
alt = "<what the video shows, for someone who can't see it>"
```

It is attached to part 1 on Bluesky and X; YouTube takes part 1 (or its `youtube` variant) as the description. Video posts wait while `VIDEO_ENABLED` is not true. With `email` in platforms, the `[article]` title and body go to newsletter subscribers through Buttondown (correction posts only; every new publication reaches subscribers in the weekly digest, `tools/distribute/digest.py`).

An `[article]` goes out on Nostr just before the thread, and the thread's first post links to it. Long-form readers (Habla, Yakihonne, Primal and others) show it as an article. The body is copied from the published page, with no new claims, and must link back to that page.

## Check before opening a pull request

```
python3 tools/distribute/check.py --preview
```

It prints each post as each platform will receive it, with character counts, and fails on anything the playbook forbids. The same check runs on the pull request.
