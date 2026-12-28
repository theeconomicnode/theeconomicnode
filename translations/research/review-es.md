# Translation review: /es/research/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `24943927cd0b62f9683fda18c75c501c14713a1b6c932e7c7c21451e6fca92a2`; 12482 tokens in, 2167 out; about $0.02.

## Verdict

Only after the fixes below. The search description omits the findings, and the text needs to distinguish test outcomes from approval decisions and preserve the English wording on what the evidence does not show.

## Findings

- **F1** (major, segment 2): «Estudios empíricos… con datos y código» drops both the invitation to browse and the statement that the studies come with findings.  
  Proposed fix: Explore estudios empíricos sobre la estructura monetaria de Bitcoin, su comportamiento económico, los costos de transacción y los cambios en su uso, con hallazgos, datos y código.
- **F2** (major, segment 21): «Reglas de aprobación o rechazo» can be read as rules for approving or rejecting a study. The English refers to the criteria for whether each test passes or fails.  
  Proposed fix: Las pruebas y los criterios para determinar si se supera o no cada una
- **F3** (critical, segment 22): «Lo que un resultado no demuestra» turns a limitation on what the result shows into a statement about what it does not prove.  
  Proposed fix: <b>Lo que la evidencia no puede decirnos:</b> definiciones, limitaciones y lo que un resultado no muestra.
- **F4** (major, segment 29): «Registro público de protocolos» drops the glossary term for «ledger». Also, «cada protocolo de los estudios publicados» shifts the scope from each published study to each protocol, obscuring the commitment to list a fingerprint for every published study.  
  Proposed fix: Nuestro registro contable público de protocolos recoge la huella del protocolo de cada estudio publicado, con sus fechas reales e indicación de si su sello de tiempo de Bitcoin fue anterior o posterior a la ejecución.

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [4, 10, 12, 22] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Solo después de aplicar la corrección indicada puede publicarse como traducción identificada.

- **F5** (major, segment 4): «Reconocemos los datos y los trabajos previos que usamos» no deja claro que se da crédito por ellos. El inglés dice que se atribuyen los datos y los trabajos previos utilizados, no solo que se reconoce su uso.  
  Proposed fix: «Y damos crédito a las fuentes de los datos y a los trabajos previos que usamos».
