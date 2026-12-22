# Translation review: /es/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-22; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `a8895e9d5ff5289e8aeee15eaf830096be31a677b92f5dbd99e16c1f674c4bcc`; 45469 tokens in, 10750 out; about $0.10.

## Verdict

Only after the fixes below. The translation needs to distinguish more clearly between how often coins were spent and how much bitcoin was spent, correct the description of the chart scale, and make the standalone descriptions intelligible without the article.

## Findings

- **F1** (major, segment 2): In the standalone description, «las monedas pequeñas» does not identify the coins as pieces of bitcoin, and «se gastaron más» can mean that a larger amount was spent rather than that the coins were spent more often.  
  Proposed fix: Últimamente, las monedas pequeñas de bitcoin se gastaron con más frecuencia que las monedas de la misma edad en 2013–16. Se gastó menos bitcoin; no está zanjado cuánto explica la edad de las monedas.
- **F2** (major, segment 5): At the first explanation of the measure, «cada gasto de cada moneda» reads like an expenditure. Saying that an expenditure is not always a payment does not tell readers that the study counts movements.  
  Proposed fix: Probablemente haya visto la afirmación de alguna forma: nadie gasta ya bitcoin, simplemente se queda quieto. Con Bitcoin se puede comprobar parte de esa afirmación: cada vez que se gasta una moneda (una pieza separada de bitcoin), queda constancia en un registro público. Aquí, gastar una moneda significa moverla, no necesariamente hacer un pago.
- **F3** (major, segment 6): «Lo que se gastó […] se desaceleró» makes the bitcoin already spent, rather than the spending of existing bitcoin, the thing that slowed.  
  Proposed fix: Así que examinamos los datos. El gasto del bitcoin que ya existía sí se desaceleró, pero no se detuvo. Y las monedas pequeñas se gastaron más a menudo.
- **F4** (critical, segment 12): «Se gastan más» can mean that more bitcoin was spent, obscuring the finding about frequency and its contrast with the decline in total bitcoin spent.  
  Proposed fix: Últimamente, las monedas pequeñas de bitcoin se gastan más a menudo que las monedas de la misma edad en 2013–16, aunque en total se gasta menos bitcoin; el motivo no está zanjado.
- **F5** (major, segment 14): «Quizá en cerca de la mitad» leaves it unclear what the half refers to. It is the share of the decline that older coins might explain.  
  Proposed fix: ¿La caída del gasto se debe simplemente a que las monedas tienen más edad? Quizá eso explique alrededor de la mitad de la caída. Es una pista, no una prueba.
- **F6** (critical, segment 15): «El resultado […] es ajustado» does not convey that the evidence is thin. A close pass is the reason for the qualification, not a substitute for it.  
  Proposed fix: El resultado sobre las monedas pequeñas tiene un respaldo débil: superó por poco nuestra comprobación para descartar el azar.
- **F7** (critical, segment 16): «No necesariamente pagada» can mean that the coin itself was not paid for, and «una persona […] también cuenta» suggests that the person is counted. The limitation is that a movement counts even when no one is paid.  
  Proposed fix: <b>Lo que no muestra:</b> quién movió las monedas, ni por qué. Que una moneda se gaste significa que se movió, <a href="/methods/notes/when-a-transaction-is-not-a-payment/">no necesariamente que se usó para pagar</a>. También cuenta el movimiento cuando alguien mueve sus propias monedas.
- **F8** (critical, segment 23): In the chart title, «se gastan más» can be read as a larger amount spent. The chart compares spending frequency.  
  Proposed fix: Las monedas pequeñas de bitcoin de dos años se gastan ahora más a menudo que en 2013–16
- **F9** (major, segment 24): «Por tamaño de moneda» and «las monedas» leave the standalone chart text open to being read as a comparison of physical coin denominations.  
  Proposed fix: Cuánto más a menudo se gastan las monedas de bitcoin que en 2013–16, según el tamaño de cada moneda
- **F10** (critical, segment 25): «Cuántas veces más al año» can describe a multiplicative comparison. The plotted quantity is an additive difference in spends per coin per year.  
  Proposed fix: Gráfico de líneas, de 2014 a 2026, que muestra, por tamaño de moneda de bitcoin, la diferencia entre el número anual de veces que se gastó cada moneda y el correspondiente a las monedas de la misma edad en 2013–16. Para las monedas de menos de 0.01 bitcoin, la diferencia es positiva desde 2018 y ronda las +0.18 veces al año por moneda en 2023–25. Para las monedas más grandes, se mantiene cerca de cero o por debajo.
- **F11** (critical, segment 30): «Cuántas veces más al año» can describe a multiplicative comparison. The plotted quantity is an additive difference in spends per coin per year.  
  Proposed fix: Gráfico de líneas, de 2014 a 2026, que muestra, por tamaño de moneda de bitcoin, la diferencia entre el número anual de veces que se gastó cada moneda y el correspondiente a las monedas de la misma edad en 2013–16. Para las monedas de menos de 0.01 bitcoin, la diferencia es positiva desde 2018 y ronda las +0.18 veces al año por moneda en 2023–25. Para las monedas más grandes, se mantiene cerca de cero o por debajo.
- **F12** (critical, segment 42): «Monedas gastadas al año por cada moneda» substitutes a count of coins for a rate of spends per coin. «Real menos lo que hicieron las monedas» also obscures which reference rate is subtracted.  
  Proposed fix: Número anual de veces que se gastaron las monedas, por moneda: tasa observada menos la tasa de las monedas de la misma edad en 2013–16.
- **F13** (critical, segment 45): «Unas 60 monedas gastadas al año por cada 100» presents the annual rate as an annual count of distinct coins. The numerator is spends, not the number of distinct coins followed over a year.  
  Proposed fix: Al contar las monedas una por una, las que ya existían se gastaron con menos frecuencia que antes: por cada 100 monedas, se registraron unas 60 veces en que se gastó una moneda al año en 2016–17 y unas 47 en 2023–25.
- **F14** (major, segment 58): «Huecos: 2026» can refer to gaps in the data, not to the unfilled markers that identify the partial year.  
  Proposed fix: Marcadores sin relleno: 2026, un año incompleto. Sombreado: años comparados.
- **F15** (major, segment 69): «Podría deberse a […] y no a» can be read as ruling out faster spending. The English offers a change in the types of coins created as a possible alternative, without excluding faster spending.  
  Proposed fix: El resultado sobre las monedas pequeñas podría deberse a los tipos de monedas pequeñas que se están creando, en vez de deberse a que monedas de esos tipos se gasten más rápido.
- **F16** (major, segment 70): «Distinguir entre ambas cosas» restricts the comparison to two things, but the English refers back to the possible explanations under discussion, including explanations of the small-coin result.  
  Proposed fix: Distinguir entre estas explicaciones exigiría examinar qué tipos de transacciones gastan monedas pequeñas y analizar un periodo posterior que no se usó aquí.
- **F17** (major, segment 78): At the first use of «la cadena», the translation leaves the reader to guess what record cannot show how long anyone held bitcoin.  
  Proposed fix: <b>La edad de una moneda no es un periodo de tenencia.</b> Si se mueve una moneda entre billeteras de un mismo dueño, su edad vuelve a cero. La cadena (el registro público de Bitcoin) no muestra durante cuánto tiempo alguien tuvo bitcoin en su poder.
- **F18** (major, segment 79): «Un resultado por poco» does not say what happened by a narrow margin. The heading states that the result passed the test, but only just.  
  Proposed fix: <b>La prueba se superó por poco y no fue a ciegas.</b>
- **F19** (major, segment 94): In «bajó la proporción […] y la dejó sin resolver», «la» refers to the numerical share. It is the result about the share, not the availability of a numerical estimate, that became unresolved.  
  Proposed fix: Contar exactamente qué monedas existían al comienzo de cada periodo redujo, de unas tres cuartas partes a aproximadamente la mitad, la proporción atribuible a la mayor edad de las monedas, y dejó el resultado sin resolver.
- **F20** (major, segment 105): «El aumento de cuánto se mueven los tamaños de moneda» makes sizes, not coins in those size groups, the things that move. This obscures the distinction between the two measures in the question.  
  Proposed fix: ¿El aumento, después de 2022, del movimiento de las monedas de menor tamaño refleja el mismo cambio que el hecho de que las monedas pequeñas se gasten más a menudo de lo que cabría esperar por su edad? <span class="muted">Con <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins are spent more, but the gap shrank</a> [Las monedas grandes de bitcoin se gastan más, pero la brecha se redujo].</span>
- **F21** (major, segment 118): The first use of «1000 sats» leaves the size cutoff unexplained. The definition in segment 197 comes after several uses of the unit.  
  Proposed fix: El protocolo P016c (congelado el 12 de diciembre de 2026) comparó 2016–17 con 2023–25 para salidas de 1000 sats o más (un sat es la cienmillonésima parte de un bitcoin).
- **F22** (major, segment 120): «Un sustituto del inicio del intervalo» makes the start of the interval sound like the thing being replaced. The first run used that start as a proxy for deciding which outputs were already present at the start of the quarter.  
  Proposed fix: Una prueba congelada (P016c), no ciega; su primera ejecución, que usó el inicio de cada intervalo de creación como aproximación, queda sustituida por un registro de corrección basado en datos exactos del inicio de cada trimestre. Ambos se publican.
- **F23** (major, segment 120): «Las salidas más grandes no se distinguieron de cero» leaves it unclear what was compared with zero. It was the difference from the frequency predicted by the reference rates, not the outputs or their spending frequency itself.  
  Proposed fix: para las salidas más grandes, la diferencia respecto de esa predicción no se pudo distinguir de cero
- **F24** (major, segment 121): «Lo real menos el envejecimiento solo» sounds like subtracting aging itself. The residual subtracts the rate predicted by the aging-only comparison from the observed rate.  
  Proposed fix: el «residuo» es la tasa observada menos la tasa que predice el envejecimiento por sí solo
- **F25** (major, segment 184): «Pertenencia al inicio de trimestre» does not tell the reader what belonged to what. The review point concerned which outputs were counted in the quarter's starting stock.  
  Proposed fix: 13 de diciembre de 2026: revisión externa study-16-v1-r1 (17 hallazgos; hallazgo 11: qué salidas se incluyeron en el stock al inicio del trimestre).
- **F26** (major, segment 187): «Junto con su gasto rápido» is unclear about what was counted. The first run counted both the newly created coins as already existing and their subsequent movements.  
  Proposed fix: Algunas monedas creadas justo después del inicio de un periodo de tres meses se contaron como si ya existieran al comienzo, y también se contabilizó que se gastaron poco después de crearse.
- **F27** (major, segment 194): «¿Menos gasto, o monedas más viejas?» can read as a heading about ordinary spending and physical coins. The glossary requires headings that use «monedas» in this sense to identify bitcoin.  
  Proposed fix: ¿Menos gasto de bitcoin o monedas de bitcoin de más edad?
- **F28** (major, segment 198): «Las monedas pequeñas» does not identify bitcoin in the heading and can be read as referring to small denominations of ordinary currency.  
  Proposed fix: Las monedas pequeñas de bitcoin se gastan más a menudo que antes
- **F29** (critical, segment 199): «Se gastaron unas 60 monedas al año por cada 100 monedas» recasts an annual rate of spends as a count of distinct coins spent over a year.  
  Proposed fix: Por cada 100 monedas, hubo unas 60 ocasiones al año en que se gastó una moneda en 2016–17 y unas 47 en 2023–25 (tasas de recuento 0.60 y 0.47, los promedios de la serie anual «count_all» de outputs/yearly.csv).
- **F30** (major, segment 235): «¿Cuánto se debe solo a monedas más viejas?» leaves both the decline and bitcoin unnamed. It also uses the outcome label «sin resolver» where the English uses the plain-language qualification «Not settled».  
  Proposed fix: ¿Cuánto de la caída del gasto de bitcoin se debe solo a que las monedas tienen más edad? No está zanjado
- **F31** (major, segment 239): In the standalone chart title, «las monedas» and «la caída del gasto» can be read as a claim about ordinary money rather than about bitcoin.  
  Proposed fix: La mayor edad de las monedas de bitcoin puede explicar del 37 % al 60 % de la caída del gasto
- **F32** (major, segment 240): «La caída» and «las monedas» leave the standalone chart text dependent on the title to identify what declined and what was grouped.  
  Proposed fix: Proporción de la caída del gasto de bitcoin que podría explicar la mayor edad de las monedas, en 27 agrupaciones
- **F33** (major, segment 266): «Las monedas viejas» in the heading can refer to old physical coins rather than pieces of bitcoin.  
  Proposed fix: Las monedas de bitcoin de más edad se gastan más que antes
- **F34** (critical, segment 269): «Proporción del bitcoin gastada […] para monedas» does not clearly identify the denominator as the bitcoin in the specified age group. «Monedas que habían esperado» also turns time without movement into an action by the coins.  
  Proposed fix: Proporción gastada en un año del bitcoin contenido en monedas que llevaban de cuatro a ocho años sin gastarse
- **F35** (critical, segment 270): «Sube de diez en diez» describes adding ten at each gridline. The scale multiplies by ten at each gridline, as the chart explanation in segment 286 makes explicit.  
  Proposed fix: en una escala en la que el valor se multiplica por diez de una línea de la cuadrícula a la siguiente
- **F36** (critical, segment 278): «Sube de diez en diez» describes adding ten at each gridline. The scale multiplies by ten at each gridline, as the chart explanation in segment 286 makes explicit.  
  Proposed fix: en una escala en la que el valor se multiplica por diez de una línea de la cuadrícula a la siguiente
- **F37** (critical, segment 299): The repeated chart title «se gastan más ahora» can be read as a larger amount spent, although the following explanation makes clear that the chart compares frequency.  
  Proposed fix: <b>Las monedas pequeñas de bitcoin de dos años se gastan ahora más a menudo que en 2013–16.</b>
- **F38** (major, segment 303): «Podría deberse a […] y no a» can be read as excluding faster spending, whereas the source presents a change in the types of coins created as an alternative explanation.  
  Proposed fix: El resultado sobre las monedas pequeñas podría deberse a los tipos de monedas pequeñas que se están creando (por ejemplo, a variaciones en cómo las billeteras devuelven el cambio (vuelto), o a monedas que llevan datos), en vez de deberse a que monedas de esos tipos se gasten más rápido.
- **F39** (major, segment 319): «Protocolo y pruebas» can send readers looking for statistical tests. Here «proofs» refers to the evidence accompanying the protocol in the timestamp materials.  
  Proposed fix: <a href="/research/small-bitcoin-coins-are-spent-more-often/materials/#protocol">Protocolo y comprobantes</a> · <a href="/methods/timestamps/">Registro de sellos de tiempo</a>
- **F40** (critical, segment 352): «Los gastos de 2009» reads as expenses made in 2009. The loader error was a failure to deduct bitcoin from outputs already spent in that year.  
  Proposed fix: Hecho (13 de diciembre de 2026): ambas detectaron que el cargador no había restado el bitcoin de las salidas gastadas en 2009; 9 y 6 hallazgos; respuestas publicadas; corregido en la versión 2.1.

## Could not verify

- The exact Spanish title of the chart cited in segment 234: the supplied segments do not show a chart headed “Older coins explain part of the slowdown.”
