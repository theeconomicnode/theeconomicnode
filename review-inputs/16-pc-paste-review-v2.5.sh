#!/bin/bash
# Outside review of the #16 (small coins spent more often) wording correction, version 2.4 to 2.5.
# Sends only the before/after of each changed text plus the facts needed to judge them (public text, about 18 KB).
# Runs as your normal user (the OpenAI key is in ~/.config/openai/key). Nothing is merged or pushed.
set -e
D=$HOME/ten-review-16-v25; mkdir -p "$D"
M=https://raw.githubusercontent.com/theeconomicnode/theeconomicnode/main
R=https://raw.githubusercontent.com/theeconomicnode/theeconomicnode/claude/project-thread-pv9wtz-review/review-inputs
curl -fsSL "$M/tools/review/review.py" -o "$D/review.py"
curl -fsSL "$R/corrections-brief.md" -o "$D/corrections-brief.md"
curl -fsSL "$R/16-v2.5-diffs.md" -o "$D/16-v2.5-diffs.md"
test -s "$D/review.py" && test -s "$D/corrections-brief.md" && test -s "$D/16-v2.5-diffs.md"
python3 "$D/review.py" submit "$D/corrections-brief.md" "$D/16-v2.5-diffs.md"
echo "Submitted. Results take up to 24 hours. Later run:  python3 $D/review.py fetch   and send back the file it saves."
