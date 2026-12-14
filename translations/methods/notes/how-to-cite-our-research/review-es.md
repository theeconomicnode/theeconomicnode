# Translation review: /es/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `4095069f144759facf4bb70a8d99fb4b36f365cbe3c309579fca179278ba23fd`; 7421 tokens in, 3865 out; about $0.03.

## Verdict

Only after the fixes below. The translation makes the planned Zenodo deposit sound definite and adds an explanation of change that can mislead readers about what a transaction output represents.

## Findings

- **F1** (critical, segment 29): “Nuestros estudios se depositarán” states that the deposit will happen, whereas “Our studies are to be deposited” describes the plan. The next sentence makes clear that automated deposits have not yet been enabled.  
  Proposed fix: Está previsto depositar nuestros estudios en <a href="https://zenodo.org/">Zenodo</a>, un repositorio de investigación abierto gestionado por el CERN.
- **F2** (major, segment 34): “(fondos que vuelven al remitente)” adds an explanation absent from the English and can make change sound like a separate return transfer. The source only says that the outputs counted include change and batched transfers.  
  Proposed fix: Nuestras medidas cuentan salidas de transacción, que incluyen las salidas de cambio y las transferencias agrupadas.

## Could not verify

- The BibTeX examples introduced in segments 15 and 19 and the Python snippet and its output referenced in segments 25 and 26 were not included.
