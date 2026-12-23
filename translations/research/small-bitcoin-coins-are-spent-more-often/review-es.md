# Translation review: /es/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `a21a0345512d20e6a877c03c70d90f296df9cfd618e207e99e4fa6f055ad175d`; 17020 tokens in, 6746 out; about $0.10.

Segments reviewed this round: [2, 25, 30, 72, 77, 83, 85, 101, 105, 118, 120, 125, 137, 138, 192, 197, 246, 252, 253, 286] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The Spanish changes the question about older coins, makes a quantity measured in bitcoin sound like a valuation, and obscures some comparison periods and statistical details.

## Findings

- **F1** (major, segment 2): The standalone description opens with «las monedas pequeñas se gastaron», which can mean that small-denomination currency was used for purchases. It does not identify the coins as pieces of bitcoin or make clear that spending here means movement.  
  Proposed fix: Últimamente, las monedas pequeñas de bitcoin se gastaron (es decir, se movieron, no necesariamente como pago) más a menudo que las de la misma edad en 2013–16. Se gastó menos bitcoin; cuánto explica la edad no está zanjado.
- **F2** (major, segment 25): In standalone alt text, «diferencia en la frecuencia de gasto frente a las monedas» compares a frequency with coins rather than with their rate of movement. The wording obscures what zero and +0.18 mean and can suggest purchases.  
  Proposed fix: Gráfico de líneas de 2014 a 2026, por tamaño de las monedas de bitcoin. Muestra cuántas veces más o menos al año se gastó (se movió) cada moneda en comparación con las de la misma edad en 2013–16. Desde 2018, las monedas de menos de 0.01 bitcoin se movieron más a menudo que las de referencia, con una diferencia de alrededor de +0.18 veces al año por moneda en 2023–25. Las monedas más grandes se mantuvieron cerca de la frecuencia de referencia o por debajo.
- **F3** (major, segment 30): In standalone alt text, «diferencia en la frecuencia de gasto frente a las monedas» compares a frequency with coins rather than with their rate of movement. The wording obscures what zero and +0.18 mean and can suggest purchases.  
  Proposed fix: Gráfico de líneas de 2014 a 2026, por tamaño de las monedas de bitcoin. Muestra cuántas veces más o menos al año se gastó (se movió) cada moneda en comparación con las de la misma edad en 2013–16. Desde 2018, las monedas de menos de 0.01 bitcoin se movieron más a menudo que las de referencia, con una diferencia de alrededor de +0.18 veces al año por moneda en 2023–25. Las monedas más grandes se mantuvieron cerca de la frecuencia de referencia o por debajo.
- **F4** (critical, segment 85): «El envejecimiento de las monedas» changes what is being tested: the English asks whether older coins explain at least half of the slowdown, not whether the process of ageing does.  
  Proposed fix: Si se hace la prueba con los datos del primer semestre de 2027, que nadie ha visto todavía, ¿explican las monedas de mayor edad al menos la mitad de la desaceleración?
- **F5** (critical, segment 101): The bracketed Spanish title omits the study period «2014–25» and adds an explicit comparison «que las pequeñas» that the English title does not name.  
  Proposed fix: [En 2014–25, las monedas grandes de bitcoin se gastaron más, pero últimamente la diferencia se redujo]
- **F6** (critical, segment 105): The bracketed Spanish title omits the study period «2014–25» and adds an explicit comparison «que las pequeñas» that the English title does not name.  
  Proposed fix: [En 2014–25, las monedas grandes de bitcoin se gastaron más, pero últimamente la diferencia se redujo]
- **F7** (critical, segment 118): «Cada stock publicado desde 2010» reads as a claim about when figures were published. The year refers to the stocks measured, not to their publication dates.  
  Proposed fix: cada cifra publicada del stock correspondiente a 2010 o a un periodo posterior incluye 352 633 BTC ya gastados y supera la emisión programada
- **F8** (critical, segment 118): «Bootstrap de bloques de trimestres» does not specify that the H1 interval uses one quarter per block. It can be read as using blocks of several quarters, which the paragraph later identifies as a different specification.  
  Proposed fix: intervalo del 95 % por bootstrap con bloques de un trimestre: 0.39–0.96
- **F9** (major, segment 120): «Divulgación del propio protocolo» reads as publication of the protocol itself. The English says that the protocol itself discloses that the exploratory estimates had already been seen.  
  Proposed fix: Los umbrales se fijaron después de haber visto estimaciones exploratorias de alrededor de 0.7, 0.85 y +0.18 (como declara el propio protocolo), frente a umbrales de 0.5, 0.75 y +0.05.
- **F10** (major, segment 137): «Los exchanges» leaves the kind of intermediary unexplained in a paragraph for general readers. «Volumen en cadena» also drops the glossary wording «en la cadena», which makes clear where the movement was recorded.  
  Proposed fix: Use «las plataformas de compraventa de criptomonedas» and «el volumen de Bitcoin registrado en la cadena».
- **F11** (major, segment 138): «Cuánto tiempo conservó alguien su bitcoin» adds ownership. The limitation is that the chain cannot show how long anyone held bitcoin, including someone holding it on another person's behalf.  
  Proposed fix: la cadena no muestra cuánto tiempo tuvo alguien bitcoin en su poder
- **F12** (major, segment 192): «Exchanges» leaves the kind of intermediary unexplained, including what the 75 % figure refers to. «Actividad en cadena» and «volumen en cadena» also depart from the fixed wording «en la cadena».  
  Proposed fix: Use «plataformas de compraventa de criptomonedas» for the first «exchanges», «estas plataformas» for the second, «Economía de la actividad en la cadena» in the heading, and «volumen registrado en la cadena» in the 90 % statement.
- **F13** (critical, segment 197): «El equivalente a una décima parte del valor total» and «el equivalente al 40 % de su valor total» allow a reading in terms of market value. Both fractions refer to the quantity of bitcoin contained in the starting coins.  
  Proposed fix: Por ejemplo, si durante el trimestre se gasta una décima parte del bitcoin que contienen esas monedas, la tasa anual es 0.4. A ese ritmo, en un año se gastaría el 40 % del bitcoin que contienen esas monedas.
- **F14** (major, segment 197): «Cada moneda solo puede gastarse una vez» turns the counting explanation into a claim about what is possible. A general reader could take it to mean that the same bitcoin can never move again.  
  Proposed fix: La tasa mide la cantidad de bitcoin gastada; cada moneda que se gasta se cuenta una sola vez.
- **F15** (major, segment 246): «Tres periodos de referencia» can be read as three baselines for the reference rates. The dots identify three choices of starting period for the comparison.  
  Proposed fix: Puntos: tres periodos iniciales de la comparación.
- **F16** (major, segment 252): «Tres periodos de referencia» can be read as three baselines for the reference rates. The dots identify three choices of starting period for the comparison.  
  Proposed fix: Puntos: tres periodos iniciales de la comparación.
- **F17** (major, segment 253): «Uno de los tres periodos de referencia» labels the starting period for each run as a reference period, which can be confused with the period used to set the reference rates.  
  Proposed fix: uno de los tres periodos iniciales de la comparación
- **F18** (major, segment 286): «Más abajo significa que se gastaron menos» can mean that fewer coins were spent in absolute terms. The vertical position represents a lower spending rate.  
  Proposed fix: Cuanto más abajo, menor es la tasa de gasto.

## Could not verify

- Whether the required first-use glosses appear in the omitted segments.
- Segment 118: whether «the larger of the other sizes» means the largest size class or the largest residual among the other size classes. The Spanish chooses the latter.
- Segment 253: whether «which barely differ» refers to the minimum sizes themselves, the results across those sizes, or the results across all the runs. The Spanish chooses the results across minimum sizes.
