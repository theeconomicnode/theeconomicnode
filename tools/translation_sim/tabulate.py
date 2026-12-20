#!/usr/bin/env python3
"""Summarise translation-simulation results (tools/translation_sim/README.md).

    python3 tools/translation_sim/tabulate.py FOLDER

Reads every reader_<lang>.json and audit_<lang>.json in FOLDER and prints one line per language. With reader_en.json
present, the English control is printed first so each language can be read against it.
"""
import glob, json, os, sys
from collections import Counter


def main():
    folder = sys.argv[1] if len(sys.argv) > 1 else '.'
    langs = sorted({os.path.basename(f).split('_', 1)[1][:-5] for f in glob.glob(os.path.join(folder, '*_*.json'))
                    if os.path.basename(f).split('_', 1)[0] in ('reader', 'audit')}, key=lambda l: (l != 'en', l))
    if not langs:
        sys.exit('no reader_<lang>.json or audit_<lang>.json in ' + folder)
    for lang in langs:
        line = [lang.ljust(8)]
        rp = os.path.join(folder, 'reader_%s.json' % lang)
        if os.path.exists(rp):
            r = json.load(open(rp, encoding='utf-8'))
            n = len(r)
            line.append('reads %d' % n)
            line.append('naturalness %.1f' % (sum(x['naturalness'] for x in r) / n))
            line.append('trust %.1f' % (sum(x['trust'] for x in r) / n))
            line.append('read on %d' % sum(bool(x['would_read_on']) for x in r))
            line.append('wrong belief %d' % sum(x['wrong_belief'] == 'yes' for x in r))
            line.append('sounds translated %d' % sum(x['reason'] == 'sounds_translated' for x in r))
            reg = Counter(x['register'] for x in r)
            line.append('register ' + '/'.join('%s %d' % kv for kv in reg.most_common()))
            odd = Counter(x['odd_phrase'] for x in r if x.get('odd_phrase'))
            rep = ['%s (%d)' % kv for kv in odd.most_common(3) if kv[1] >= 2]
            if rep:
                line.append('repeated odd phrases: ' + '; '.join(rep))
        ap = os.path.join(folder, 'audit_%s.json' % lang)
        if os.path.exists(ap):
            a = json.load(open(ap, encoding='utf-8'))
            sev = Counter(s.get('severity') for s in a.get('strength_shifts', []))
            line.append('strength shifts: critical %d, major %d, minor %d' % (sev['critical'], sev['major'], sev['minor']))
            line.append('boundary risks %d' % len(a.get('boundary_risks', [])))
            line.append('glossary gaps %d' % sum(t.get('glossary') != 'covered' for t in a.get('term_consistency', [])))
        print(' | '.join(line))
        if os.path.exists(ap):
            for s in a.get('systemic', []):
                print('           rule candidate: ' + s.get('rule_candidate', ''))


if __name__ == '__main__':
    main()
