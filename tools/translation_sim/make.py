#!/usr/bin/env python3
"""Fill the translation-simulation briefs for one language (tools/translation_sim/README.md).

    python3 tools/translation_sim/make.py --lang de --translation T.txt --english E.txt \
        --text-a A.txt --text-b B.txt --out FOLDER [--seed 20261220]

Writes FOLDER/brief_audit_<lang>.txt and FOLDER/brief_reader_<lang>.txt with absolute paths filled in. It calls no
model and reads no translation: each brief is then given to one fresh AI session. --lang en makes only the reader
brief (the English control).
"""
import argparse, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))

# language code: (name used in the briefs, where the simulated readers live)
LANGS = {
    'en': ('English', 'the United States, UK or Canada'),
    'es': ('Spanish', 'Latin America (Mexico, Colombia, Argentina, Chile)'),
    'pt-BR': ('Brazilian Portuguese', 'Brazil'),
    'zh-Hans': ('Simplified Chinese', 'mainland China'),
    'ja': ('Japanese', 'Japan'),
    'ko': ('Korean', 'South Korea'),
    'de': ('German', 'Germany, Austria or Switzerland'),
    'tr': ('Turkish', 'Turkey'),
    'vi': ('Vietnamese', 'Vietnam'),
    'hi': ('Hindi', 'northern India (Hindi-speaking; also reads some English, mostly via phone apps)'),
    'id': ('Indonesian', 'Indonesia'),
}


def readers(seed, lang):
    out = subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'reader_sim', 'personas.py'), '--n', '6',
                          '--seed', str(seed)], capture_output=True, text=True, check=True).stdout.strip()
    if lang != 'en':  # the persona list was written for English pages
        out = out.replace('reads English as a second language at about grade 7', 'reads at about grade 7 level')
    return out


def fill(template, values):
    text = open(os.path.join(HERE, template), encoding='utf-8').read()
    for key, value in values.items():
        text = text.replace('{' + key + '}', value)
    return text


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--lang', required=True, choices=sorted(LANGS))
    ap.add_argument('--translation', help='numbered segments in the language (audit)')
    ap.add_argument('--english', help='the same segment ids in English (audit)')
    ap.add_argument('--text-a', required=True, help='article opening as the reader sees it')
    ap.add_argument('--text-b', required=True, help='short explainer as the reader sees it')
    ap.add_argument('--out', required=True, help='folder for the briefs and the results')
    ap.add_argument('--seed', type=int, default=20261220)
    a = ap.parse_args()
    name, where = LANGS[a.lang]
    out = os.path.abspath(a.out)
    os.makedirs(out, exist_ok=True)
    p = lambda f: os.path.abspath(f)
    made = []
    if a.lang != 'en':
        if not (a.translation and a.english):
            ap.error('--translation and --english are needed for the audit brief')
        made.append(('brief_audit_%s.txt' % a.lang, fill('brief_audit.txt', {
            'LANGUAGE': name, 'TRANSLATION': p(a.translation), 'ENGLISH': p(a.english),
            'GLOSSARY': os.path.join(ROOT, 'translations', 'GLOSSARY.md'),
            'BACK': os.path.join(out, 'back_%s.json' % a.lang), 'OUT': os.path.join(out, 'audit_%s.json' % a.lang)})))
    made.append(('brief_reader_%s.txt' % a.lang, fill('brief_reader.txt', {
        'LANGUAGE': name, 'WHERE': where, 'READERS': readers(a.seed, a.lang), 'TEXT_A': p(a.text_a),
        'TEXT_B': p(a.text_b), 'OUT': os.path.join(out, 'reader_%s.json' % a.lang)})))
    for fname, text in made:
        assert '{' + 'LANGUAGE}' not in text
        open(os.path.join(out, fname), 'w', encoding='utf-8').write(text)
        print('wrote', os.path.join(out, fname))


if __name__ == '__main__':
    main()
