#!/usr/bin/env python3
"""Copy outside reviews saved on the post-reviews branch over the records on main, keeping answers.

    overlay_reviews.py SAVED_DIR [MAIN_DIR]

distribution-review.yml cannot push to the protected main, so it saves each review on the post-reviews branch and the
publishing Action lays those records over distribution/reviews before it checks the queue. A plain copy also replaced
a record that had been answered on main ("responses": {"F1": "rejected: ..."}) with the unanswered copy of the same
review, so a post whose finding was answered failed check.py again on every run. A saved record now replaces main's
only when it is a different review (another post text), or when main's record carries no answer.
"""
import json
import pathlib
import shutil
import sys


def _load(path):
    try:
        record = json.loads(path.read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return None
    return record if isinstance(record, dict) else None


def keeps_main(main, saved):
    """True when main's record answers the same review of the same post text that the saved record holds."""
    if not main or not saved or not main.get('responses') or saved.get('responses'):
        return False
    return main.get('post_sha256') == saved.get('post_sha256') and main.get('findings') == saved.get('findings')


def overlay(saved_dir, main_dir):
    """Lay the saved records over main's. Returns (copied, kept) lists of post ids."""
    saved_dir, main_dir = pathlib.Path(saved_dir), pathlib.Path(main_dir)
    copied, kept = [], []
    for src in sorted(p for p in saved_dir.iterdir() if p.is_dir()):
        dst = main_dir / src.name
        if keeps_main(_load(dst / 'review.json'), _load(src / 'review.json')):
            kept.append(src.name)
            continue
        shutil.copytree(src, dst, dirs_exist_ok=True)
        copied.append(src.name)
    return copied, kept


def main(argv):
    if len(argv) not in (2, 3):
        print(__doc__)
        return 2
    saved = pathlib.Path(argv[1])
    if not saved.is_dir():
        print(f'no saved reviews at {saved}')
        return 0
    copied, kept = overlay(saved, argv[2] if len(argv) == 3 else 'distribution/reviews')
    print(f'{len(copied)} saved review(s) laid over main; {len(kept)} answered on main kept: {", ".join(kept) or "none"}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
