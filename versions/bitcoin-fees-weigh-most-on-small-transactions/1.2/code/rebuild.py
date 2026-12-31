#!/usr/bin/env python3
"""rebuild.py: rebuilds every published table and chart of "Bitcoin fees weigh most on small transactions", both parts.

    python3 -I code/rebuild.py [<output folder>]          default: outputs/

Part 1 (protocol P008b): code/p008/rebuild.py (data in data/p008/). Part 2 (protocol P022): code/rebuild022.py.
The article's two plain bar charts (share2021.svg, yardstick.svg): code/keychart.py, from the tables the two parts write.
Standard library only; each part's own checks run unchanged."""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
out = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'outputs'))
os.makedirs(out, exist_ok=True)
subprocess.run([sys.executable, '-B', os.path.join(HERE, 'p008', 'rebuild.py'), out], check=True)
subprocess.run([sys.executable, '-B', os.path.join(HERE, 'rebuild022.py'), out], check=True)
sys.path.insert(0, HERE)
import standalone  # chart text that stands alone (distribution/WRITING-STANDARD.md section 3b)
standalone.apply(out)
import keychart    # the article's two plain bar charts, redrawn from the tables above (no new analysis)
keychart.main(out)
