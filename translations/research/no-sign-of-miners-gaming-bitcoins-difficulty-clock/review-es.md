# Translation review: /es/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `437077abb802c49afc03842478abb8b2bba8578084ac934e608500a78e996cdd`; 15689 tokens in, 7876 out; about $0.11.

Segments reviewed this round: [2, 25, 48, 121, 136, 150, 208, 210, 215, 216, 228, 229, 273, 281, 283] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The description changes how the study states its uncertainty, and several passages change what a reported number measures, what was ruled out, or what the authors did not check.

## Findings

- **F1** (major, segment 2): In the standalone description, «muevan el reloj» can read as moving a physical clock, and «facilitar el próximo reajuste» can mean making the reset easier to carry out rather than lowering the resulting mining difficulty.  
  Proposed fix: No hay evidencia de que, entre 2009 y 2026, los mineros de Bitcoin redujeran el ritmo de minado o cambiaran las horas registradas de los bloques para que la dificultad quedara más baja tras el siguiente reajuste
- **F2** (critical, segment 2): «No se descartan» says that small or isolated effects are not ruled out. The English states that the evidence cannot rule them out.  
  Proposed fix: no se pueden descartar efectos pequeños o aislados.
- **F3** (major, segment 25): «Los bloques de Bitcoin» drops the English explanation of what the batches contain: transactions.  
  Proposed fix: Los lotes de transacciones de Bitcoin tardaron un 1.4 % más de lo habitual en llegar el último día del período de 14 días
- **F4** (critical, segment 48): «Según el grupo de años» and «en promedio» present the 32-to-131-second range as averages by group of years. The English does not identify the range that way.  
  Proposed fix: Los bloques de Bitcoin que cerraban los períodos llevaban entre 32 y 131 segundos de retraso
- **F5** (major, segment 121): «Fecha en 2024 a Kim y Seo» dates the authors rather than their paper.  
  Proposed fix: El protocolo congelado también atribuye el año 2024 al trabajo de <a href="https://arxiv.org/abs/2606.03153">Kim y Seo</a>; el artículo apareció en 2026 (<i>Quantitative Finance</i> 26(2), 213–233).
- **F6** (critical, segment 121): In «los objetivos de dificultad de los encabezados de los bloques, que no comprobamos», the relative clause can attach to the headers or blocks. The disclosure is that the authors did not check the difficulty targets stored in the headers.  
  Proposed fix: La razón se calcula a partir de las horas de los encabezados y de la regla de consenso; no se obtiene de los objetivos de dificultad que figuran en los encabezados de los bloques. No comprobamos esos objetivos.
- **F7** (critical, segment 121): «Llegó al límite de ¼–4» describes reaching an endpoint. The reported check is whether the ratio was capped by either bound.  
  Proposed fix: No fue necesario acotar la razón al intervalo de ¼ a 4 en ningún período de confirmación; sí fue necesario en un período de exploración.
- **F8** (critical, segment 121): «Descartada» and «ambas se leerían como descartadas» can read as rejecting H1 and H2 outright. The result rules out effects large enough to reach the stated thresholds, not effects of any size.  
  Proposed fix: Resultados (confirmación): H1 D1 = 0.0155 (intervalo del 95 % −0.0074 a 0.0386), una desaceleración del 1.6 %; se descarta un efecto que alcance el umbral de H1. H2 D2 = 74 s (18 a 132 s); se descarta un efecto que alcance el umbral de H2. Exploración: H1 −0.0080, H2 −48 s; con esos mismos umbrales, ambos resultados recibirían la clasificación «descartado».
- **F9** (critical, segment 208): «Equivalía a bloques un 5.1 % más lentos» attaches the 5.1% to the blocks. The number is the subgroup average for the last-day excess on the H1 measure, not a result for individual blocks.  
  Proposed fix: En la mitad sometida a prueba, el exceso promedio de duración del último día, según la medida H1, correspondió a una desaceleración del 5.1 % (49 períodos).
- **F10** (major, segment 208): «Las eras individuales son ruidosas» makes the eras themselves sound noisy. The warning concerns the variability of estimates for individual eras.  
  Proposed fix: Las estimaciones por era tienen mucha variabilidad;
- **F11** (major, segment 210): «Convenciones [...] sobre las horas registradas» narrows the possible explanations to conventions about timestamps. The English refers more broadly to timing conventions.  
  Proposed fix: las convenciones de temporización de los pools o de las plantillas de bloques
- **F12** (major, segment 215): «Mineros que retrasan su inicio («brechas de minería»)» does not clearly say that the miners wait before they start mining. The calque «brechas» then obscures what the later references to strategic and fee-dependent gaps mean.  
  Proposed fix: Use «modelaron el comportamiento de mineros que esperan antes de empezar a minar («pausas de minería»)», then «no encontraron pausas estratégicas», «pausas de minería que dependen de las comisiones» and «no habría pausas con las condiciones de 2026 y solo las habría tras varios halvings más».
- **F13** (major, segment 215): «Cerrar el ataque de time-warp por una mayoría de la potencia de cálculo» is a calque that obscures both the proposal’s aim and who would carry out the attack: actors controlling a majority of the computing power.  
  Proposed fix: y tiene por objeto impedir que quienes controlen la mayoría de la potencia de cálculo lleven a cabo un ataque de tipo «time-warp»; no evaluamos si lo lograría.
- **F14** (critical, segment 281): «74 segundos posterior a lo esperado» adds a comparison with an expected timestamp. The English does not identify that baseline, and the methods describe the number as a proxy, not a direct measurement against an expected clock time.  
  Proposed fix: El único efecto medible fue un retraso de 74 segundos en el sello de tiempo del último bloque, alrededor de un octavo del umbral, y no hemos identificado una causa.
- **F15** (major, segment 283): «Que manipula las horas registradas de los bloques» adds an explanation of the attack that is not in this segment. The English states what the proposed fix aims to prevent and that the study did not test it.  
  Proposed fix: La corrección propuesta para el ataque «time-warp», <a href="https://bips.dev/54">BIP 54</a>, busca impedir ese ataque, y este estudio no pone a prueba la propuesta.
- **F19@r1@r2** (major, segment 87): «Lo que no podemos saber» can imply that the answers are unknowable, rather than that the study cannot determine them. It also departs from the fixed wording for “we cannot tell.”  
  Proposed fix: Lo que no podemos determinar

## Could not verify

- Segment 48 does not specify what the endpoints of the 32-to-131-second range represent.
- Page-wide first-use glosses cannot be verified from the follow-up excerpts alone.
