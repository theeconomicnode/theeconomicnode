"""plain_words.py: the technical terms and process (audit) wording kept out of what general readers see first: the top of
a study page (tools/release_check.py, check 24 "plain top" and the layer 1 wording check) and the weekly email digest
(tools/distribute/digest.py, founder, December 14, 2026). One list, so the page and the email follow the same rule.
"timestamp" counts as process wording only in its audit senses (timestamped, timestamp proof, protocol timestamp): a study
whose subject is block timestamps may name them in the article (December 15, 2026)."""
import re

AUDIT_WORDING = re.compile(r"\b(?:the|our|frozen|confirmation) protocol\b|\bprotocol's|timestamped|timestamp(?:s|ing)? (?:proofs?|on Bitcoin|ledger)|"
                           r"(?:protocol|manifest|Bitcoin) timestamps?|SHA-256|\bsha256\b|red team|"
                           r"\bAI reviews?\b|outside review|artefact review|peer review|confirmatory (?:run|scan|test)s?|"
                           r"exploratory (?:scan|result)s?|pre-?registered|OpenTimestamps|frozen (?:run|rule|code|test|protocol)s?|"
                           r"review responses|audit trail", re.I)

PLAIN_TOP_TERMS = ['velocity', 'turnover', 'utxo', 'unspent transaction output', 'outputs?', 'elasticity', 'hazards?',
                   'residuals?', 'bootstrap', 'regressions?', 'coefficients?', 'specifications?', 'decomposition',
                   'percentiles?', 'quartiles?', 'cohorts?', 'confidence interval', 'intervals?', 'p-value',
                   'statistically significant', 'standard errors?', 'log(?:arithm)?', 'hhi', 'null', 'hypothes[ie]s',
                   r'h\d', 'sensitivity', 'fitted', 'age mix', 'stock', 'window averages?', 'thresholds?',
                   'deviation', 'median', 'variance', 'distribution', 'covariates?', 'proxy', 'denominator']
PLAIN_TOP_RE = re.compile(r'\b(?:' + '|'.join(PLAIN_TOP_TERMS) + r')\b', re.I)

# Bitcoin and study jargon a newcomer can't read (founder, December 16, 2026: "make that a hard check before approvals are
# sent to me"). Page top only (title, one-sentence finding, "In 30 seconds"), where a term the study is about can be
# explained on the spot inside <dfn>; the email digest keeps PLAIN_TOP_TERMS alone, because its reader question may name
# the subject itself.
BITCOIN_TOP_TERMS = ['confirmations?', 'bunching', 'power law', 'difficulty (?:adjustment|clock|reset)', 'classified',
                     'expected path', 'placebos?', 'counterfactual', 'mempool', 'inscriptions?', 'address (?:types?|formats?)',
                     'identifiable change', 'old-style address(?:es)?', 'non-legacy', 'legacy', r'P2[A-Z]+', 'SegWit', 'Taproot',
                     'consolidation', 'coinbase', 'hash ?rate']
PAGE_TOP_RE = re.compile(r'\b(?:' + '|'.join(PLAIN_TOP_TERMS + BITCOIN_TOP_TERMS) + r')\b', re.I)
