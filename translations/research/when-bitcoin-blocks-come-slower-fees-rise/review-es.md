# Translation review: /es/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `16ae013165d6624f05832f59818f4e3396b44c81b0af556bf5aacda11b3d66fa`; 30517 tokens in, 6971 out; about $0.07.

## Verdict

Only after the fixes below. The translation needs to distinguish how often blocks arrived from how fast individual blocks moved, preserve the past-tense finding in the headline, and clarify what was measured and what remained unresolved.

## Findings

- **F1** (critical, segment 1): “Con bloques de Bitcoin más lentos, comisiones más altas” drops the past tense and can read as a general rule. “Bloques más lentos” can also suggest that individual blocks were slower, rather than that blocks arrived less often.  
  Proposed fix: Cuando los bloques de Bitcoin llegaban con menor frecuencia, las comisiones eran más altas
- **F2** (critical, segment 2): “Bajaron con más, sobre todo las baratas” leaves the comparison incomplete and does not clearly say what changed most. “Ocupación y pools” omits concentration and does not identify what remained unresolved about blocks and mining pools.  
  Proposed fix: De 2016 a 2024, las tasas de comisión de Bitcoin subieron cuando llegaron menos bloques al día y bajaron cuando llegaron más. Las tasas más bajas fueron las que más cambiaron. No se resolvió si la ocupación de los bloques o la concentración de la minería en unos pocos pools de minería reforzaban ese efecto.
- **F3** (critical, segment 4): “Con bloques de Bitcoin más lentos, comisiones más altas” drops the past tense and obscures that the comparison is about how often blocks arrived.  
  Proposed fix: Cuando los bloques de Bitcoin llegaban con menor frecuencia, las comisiones eran más altas
- **F4** (major, segment 5): “Los mineros se suman o se apagan” makes the miners themselves sound like the things being switched off, obscuring what changes the supply of block space.  
  Proposed fix: cuando se incorporan mineros o estos apagan sus equipos
- **F5** (major, segment 32): Read on its own, “Bloques más lentos” does not clearly identify the chart’s comparison: fewer Bitcoin blocks arriving per day, not slower individual blocks.  
  Proposed fix: Menos bloques de Bitcoin al día, comisiones más altas
- **F6** (major, segment 52): “Las comisiones más baratas subieron más” can be read as a finding about total fees on the cheapest transactions. The chart compares fee rates at different points of Bitcoin’s fee market.  
  Proposed fix: Las tasas de comisión más bajas de Bitcoin fueron las que más subieron
- **F7** (major, segment 53): In the chart subtitle, “llegaron un 10 % más lento” can be read as a change in the time between blocks rather than the study’s defined comparison of 10 % fewer blocks per day.  
  Proposed fix: Cuánto más alta fue la tasa de comisión cuando llegaron un 10 % menos de bloques al día, en tres puntos del mercado de comisiones, 2016–2024
- **F8** (major, segment 54): In standalone alt text, “llegaron un 10 % más lento” leaves it unclear whether the percentage describes elapsed time or the number of blocks per day.  
  Proposed fix: cuando llegaron un 10 % menos de bloques al día
- **F9** (major, segment 58): In standalone alt text, “llegaron un 10 % más lento” leaves it unclear whether the percentage describes elapsed time or the number of blocks per day.  
  Proposed fix: cuando llegaron un 10 % menos de bloques al día
- **F10** (critical, segment 104): “El piso de comisiones impide que bajen más” makes the floor sound like a hard lower limit. The study describes a level wallets commonly pay, not a rule that prevents lower fees.  
  Proposed fix: Cuando las comisiones se mantienen en el piso, ¿cuánto espacio de bloque queda sin usar y quién paga por encima de ese piso?
- **F11** (major, segment 107): “Cuando los bloques llegaban lentamente” loses the preceding pattern conveyed by “had been coming” and can suggest slow individual arrivals rather than lower arrival frequency.  
  Proposed fix: En los años estudiados, las tasas de comisión fueron más altas cuando los bloques venían llegando con menor frecuencia, sobre todo en las transacciones más baratas.
- **F12** (major, segment 139): “Intervalos […] de ocupación relativa” sounds like intervals for a measure of how full the blocks were. The interval is for the difference in slopes by fullness, scaled to the magnitude of the median fee-rate slope.  
  Proposed fix: los intervalos para la diferencia entre los extremos barato y caro y para la diferencia de pendientes por ocupación, expresada como proporción del valor absoluto de la pendiente de la tasa de comisión mediana
- **F13** (major, segment 171): “Diferencia por ocupación […] (absoluta)” can be read as an absolute-value difference, even though the interval is signed. Here “absolute” distinguishes the unscaled slope difference from the proportional estimate.  
  Proposed fix: diferencia por ocupación de -2.82 a 0.01 (en unidades de la pendiente, sin expresar la diferencia como proporción)

## Could not verify

- In segment 166, the English does not unambiguously say whether one concentration bound classified as “opposite” and the other as “no material interaction” can jointly yield “not supported.” The Spanish permits that combination; the full protocol would settle the reading.
