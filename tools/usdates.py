"""usdates.py: the site's U.S. date format (founder, Dec 23, 2026: "dates should always be U.S. format sitewide").

Readers see "December 23, 2026" in prose and "Dec 23, 2026" in compact lists and tables: month name first, never
day first, never year-first numbers and never numeric day/month. Machine-readable dates (ISO 8601 in data files, feeds,
schema.org, filenames, CSV downloads) stay as they are.

    rewrite(text)       dates written as ISO or day first inside a text, turned into U.S. long form
    short(iso)          "Dec 23, 2026" for a compact list or table
    violations(text)    display dates in a reader-facing text that are not U.S. form (build.py --check)

Test: python3 -m unittest tools/test_usdates.py
"""
import datetime as dt
import re

MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
_M = '|'.join(MONTHS)
_MS = 'Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec'
ISO = re.compile(r'(?<![\w/.-])(\d{4})-(\d{2})-(\d{2})(?![\w-])')
# "3 August 2025", "3 Aug 2025", "3rd of August, 2025", and the span form "3 August to 9 October 2025"
DAYFIRST = re.compile(rf'(?<![\w$.])(\d{{1,2}})(?:st|nd|rd|th)? (?:of )?({_M}|{_MS})\b(?:,? ((?:19|20)\d{{2}})\b)?')
NUMERIC = re.compile(r'(?<![\w./-])(\d{1,2})[/.](\d{1,2})[/.]((?:19|20)\d{2})(?![\w/.])')


def _date(s):
    try: return dt.date.fromisoformat(s)
    except ValueError: return None


def long(d):
    d = d if isinstance(d, dt.date) else _date(str(d))
    return f'{MONTHS[d.month - 1]} {d.day}, {d.year}' if d else ''


def short(d):
    d = d if isinstance(d, dt.date) else _date(str(d))
    return f'{MONTHS[d.month - 1][:3]} {d.day}, {d.year}' if d else ''


def _month(name):
    for m in MONTHS:
        if m.startswith(name[:3]): return m
    return name


def rewrite(text):
    """ISO and day-first dates inside a text, in U.S. long form. A span "3 August to 9 October 2025" keeps its one year at the
    end: "August 3 to October 9, 2025". Text that has no such date comes back unchanged."""
    def iso(m):
        d = _date(m.group(0))
        return long(d) if d else m.group(0)
    text = ISO.sub(iso, text)
    # a span first: "3 August to 9 October 2025" -> "August 3 to October 9, 2025"
    span = re.compile(rf'(?<![\w$])(\d{{1,2}}) ({_M}) (to|and|-|–) (\d{{1,2}}) ({_M}) ((?:19|20)\d{{2}})')
    text = span.sub(lambda m: f'{m.group(2)} {m.group(1)} {m.group(3)} {m.group(5)} {m.group(4)}, {m.group(6)}', text)
    span2 = re.compile(rf'(?<![\w$])(\d{{1,2}}) (to|and|-|–) (\d{{1,2}}) ({_M}) ((?:19|20)\d{{2}})')
    text = span2.sub(lambda m: f'{m.group(4)} {m.group(1)} {m.group(2)} {m.group(3)}, {m.group(5)}', text)

    def day(m):
        month = _month(m.group(2)); y = m.group(3)
        return f'{month} {m.group(1)}' + (f', {y}' if y else '')
    return DAYFIRST.sub(day, text)


def violations(text):
    """Display dates in a reader-facing text that are not U.S. form: [(kind, snippet)]."""
    out = []
    for kind, pat in (('day first', DAYFIRST), ('year first', ISO), ('numeric', NUMERIC)):
        for m in pat.finditer(text):
            if kind == 'year first' and not _date(m.group(0)): continue
            if kind == 'numeric' and not (1 <= int(m.group(1)) <= 31 and 1 <= int(m.group(2)) <= 31): continue
            out.append((kind, text[max(0, m.start() - 20):m.end() + 20].replace('\n', ' ')))
    return out
