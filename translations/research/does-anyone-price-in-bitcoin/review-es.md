# Translation review: /es/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-12; brief sha256 `40a9f8b616453253cb9eb1eb840eae8c80239b4f23406dfc870d9160e2a829a8`; translation sha256 `d66fdff41a2fa008f06d6427daefcfae7abffa79ba824733c8e3a51a831af6a7`; 34581 tokens in, 7217 out; about $0.07.

## Verdict

Only after the fixes below. The Spanish is suitable for publication as a labelled translation once it preserves the freeze on the predictions, distinguishes an earlier lead from the year it began, and clarifies the statistical units, licensing disclosure and measures-page reference.

## Findings

- **F1** (major, segment 2): «Cada bloque desde 2010, probado con predicciones fijadas» reads as though each block was individually put to the test. It also renders «frozen» as «fijadas», which does not make the lock on subsequent changes as explicit.  
  Proposed fix: ¿Los importes pequeños en bitcoin son hoy redondos en dólares o en bitcoin? Se usaron todos los bloques desde 2010 para poner a prueba predicciones congeladas antes de abrir los datos.
- **F2** (critical, segment 75): «Los dólares se adelantaron antes, en 2020–22» turns a result for all three years into an event that could have occurred at some point in that range. The English says dollars were already ahead in those years, not that 2020–22 dates the crossover.  
  Proposed fix: En los días tranquilos los dólares ya iban por delante en 2020–22, pero en 2023–24 no se pudo determinar qué medida iba por delante.
- **F3** (major, segment 157): «Restar 0.01 puntos a la proporción de 10 000 sats y 0.1 a la de 1000» expresses the chance baselines as bare points. The English reports those baselines as percentages and uses points for the resulting gap. Keep the distinction explicit without implying a relative percentage reduction.  
  Proposed fix: El ajuste del protocolo por azar uniforme para los sats (restar la proporción esperada por azar: 0.01 % para el criterio de 10 000 sats y 0.1 % para el de 1000 sats) no invierte ningún resultado, pero reduce a 0.03 puntos porcentuales la ventaja de los múltiplos exactos de 1000 sats sobre los importes redondos en dólares en 2026.
- **F4** (major, segment 301): «No podemos distribuirlas bajo otra licencia» frames the disclosure as a restriction on distribution. «Are not ours to relicense» says specifically that the project lacks authority to relicense the series; it does not state the terms under which they may be redistributed.  
  Proposed fix: No tenemos autoridad para cambiar la licencia de ninguna de las dos series de precios:
- **F5** (major, segment 307): In «cada estudio que las usa en nuestra página de medidas», «en nuestra página de medidas» can readily be read as modifying «usa». The page is where the definitions and the studies that use them are listed, not where the studies use the definitions.  
  Proposed fix: Definiciones compartidas. En nuestra <a href="/methods/measures/">página de medidas</a> se enumeran junto con todos los estudios que las usan.

## Could not verify

- Segment 133: «first lead in 2025» cannot mean the first lead ever, since the same sentence reports earlier leads. «Ventaja sostenida» follows the dating rule in segment 247, but the English sentence does not state that qualifier.
- Any text embedded in the rendered charts or in table cells not included in the supplied segments.
