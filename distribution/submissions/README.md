# Resource-list submissions

One file per submission: `distribution/submissions/<id>.toml`. Rules: `../CHANNELS.md` ("Resource-list submissions") and `tools/distribute/submit.py`. Targets must be on the allowlist in `../targets.toml` with `status = "verified"`.

```toml
id = "2027-01-lopp-study-1"                 # must equal the file name
target = "jlopp/lopp.net"                    # owner/repo on the allowlist
file = "bitcoin-information/research.html"   # one of the target's allowed files
source = "https://theeconomicnode.com/research/<slug>/"   # a published study
anchor = "<exact text of the line after which the entry goes; must occur once>"
entry = """<the new line, in the list's own format, linking to the source>"""
title = "Add The Economic Node: <study title>"
body = """One or two plain sentences: what the study measures and why it fits this list."""
scheduled = 2027-01-15T15:00:00Z
```

Check: `python3 tools/distribute/submit.py --check` (also run by `check.py`'s workflow on every pull request).
