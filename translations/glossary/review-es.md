# Translation review: /es/glossary/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `925502796ca78c2033268163c06e5c7a9742ea3915dc32ef93ebd2c3a126ab2b`; 37710 tokens in, 10337 out; about $0.18.

## Verdict

Only after the fixes below. The translation loses the study period in five citations, obscures what the C1 result says, and makes a measure based on multiples of 10 000 sats sound as though it counts only that exact amount. It also needs to distinguish on-chain spending from payments at first use and restore three formulas verbatim.

## Findings

- **F1** (major, segment 2): In the standalone description, «palabras clave» can mean search keywords, and «cómo las contamos» can suggest that those words are counted.  
  Proposed fix: Qué significan nuestras medidas de Bitcoin y los términos principales que usamos, en lenguaje sencillo; cómo calculamos exactamente las medidas, cuáles son sus límites y cómo citar cada definición.
- **F2** (major, segment 8): The first visible «Gasto» reads as expenditure or purchases. Here it includes movements of bitcoin that are not payments.  
  Proposed fix: Replace the visible button label «Gasto» with «Gasto (movimientos de bitcoin, no necesariamente pagos)», leaving the markup unchanged.
- **F3** (critical, segment 28): «Mantiene igual la proporción de monedas antiguas y jóvenes» can mean making the two shares equal, rather than keeping the age mix constant across years. This is also the first visible use of «monedas» without the required Bitcoin-specific definition.  
  Proposed fix: Una forma de comparar el gasto entre años en las mismas condiciones. Mantiene constantes de un año a otro las proporciones de monedas más antiguas y más recientes (cada moneda es una pieza separada de bitcoin, de cualquier importe), para que un aumento de las monedas más antiguas no parezca una disminución del gasto.
- **F4** (major, segment 45): «Reserva inicial» can imply funds set aside as a reserve. The proxy instead counted some outputs created after the quarter began as if they already existed at its start.  
  Proposed fix: Replace «asignaba las salidas creadas justo después a la reserva inicial de ese trimestre» with «contaba las salidas creadas justo después como si ya existieran al inicio de ese trimestre».
- **F5** (major, segment 88): «Exchange» and «en otro lugar» leave a general reader to infer that the limitation is about observing prices on only one trading platform.  
  Proposed fix: Usa el rango de precios de una sola plataforma de intercambio. Un día tranquilo no descarta una gran variación del precio en otra plataforma.
- **F6** (major, segment 93): The first-use heading «Cambio» can mean an alteration or exchange rather than the amount returned to the sender. The required gloss is absent.  
  Proposed fix: Cambio (vuelto)<a class="perm" href="#change" aria-label="Link to Change">#</a>
- **F7** (major, segment 94): «Enlace a Cambio» does not disambiguate the destination for readers using the accessible link label.  
  Proposed fix: Enlace a Cambio (vuelto)
- **F8** (critical, segment 102): «A lo largo de esos años» drops 2014–25 from the Spanish title and depends on the English title for its period. «Pero menos últimamente» can also suggest that spending itself fell, rather than that the difference narrowed.  
  Proposed fix: Replace the bracketed title with «[En 2014–25, las monedas grandes de bitcoin se gastaron más, pero la diferencia fue menor en el tramo más reciente]».
- **F9** (critical, segment 108): «La respuesta salió en el mismo año» reads as the year when the answer came out, not the year that the repeated count identified.  
  Proposed fix: C1 significa que el recuento volvió a señalar el mismo año.
- **F10** (critical, segment 110): «Están por delante en dólares» obscures what is ahead. The rule requires the dollar to lead in every later year on calm days, not for something to be ahead when valued in dollars. The untranslated «equals» also leaves part of the rule in English.  
  Proposed fix: Use «C1: Y_calm es igual a Y_frozen» and «Se puede indicar el año de cruce como confirmado en días tranquilos». Define Y_calm as «el primer año a partir del cual, en todos los años posteriores, el dólar lleva la delantera en días tranquilos».
- **F11** (major, segment 115): «Moneda (salida)» leaves the heading open to the everyday senses of moneda and omits Bitcoin, which the glossary requires in headings using this term.  
  Proposed fix: Moneda de bitcoin (salida)<a class="perm" href="#coin" aria-label="Link to Coin (output)">#</a>
- **F12** (major, segment 116): «Enlace a Moneda (salida)» carries the same ambiguity into the accessible label.  
  Proposed fix: Enlace a Moneda de bitcoin (salida)
- **F13** (major, segment 118): «Una cantidad única» can mean an amount that is unique. The definition is about one separate amount, even if other outputs have the same value.  
  Proposed fix: Un importe individual de bitcoin que crea una transacción. Se gasta entero, nunca en parte. Una billetera suele contener varias monedas.
- **F14** (major, segment 120): The exclusion threshold «1000 sats» is the first visible use of sats and gives no explanation of the unit.  
  Proposed fix: Las monedas de menos de 1000 sats quedan fuera de nuestros estudios. Un sat es una cienmillonésima parte de un bitcoin.
- **F15** (major, segment 127): «Clase de tamaño de la moneda (dólares)» can read as a classification of currency or of a physical coin. The heading must identify a separate piece of bitcoin valued in dollars.  
  Proposed fix: Categoría de una moneda de bitcoin según su valor en dólares<a class="perm" href="#size-class-coin" aria-label="Link to Coin size class (dollars)">#</a>
- **F16** (major, segment 128): «Enlace a Clase de tamaño de la moneda (dólares)» does not identify bitcoin in the accessible label either.  
  Proposed fix: Enlace a Categoría de una moneda de bitcoin según su valor en dólares
- **F17** (major, segment 134): The literal inline formula was reformatted: «100 000 000» and «10 000» replace comma-grouped literals. The inline code must remain unchanged.  
  Proposed fix: <code class="f">value_sats × close_usd ÷ 100,000,000, classed &lt;100, 100–10,000, &gt;10,000</code>
- **F18** (major, segment 146): «T2, T5 pass; T3 fails» leaves the classification rule untranslated. The test names must stay unchanged, but their outcomes must be readable in Spanish.  
  Proposed fix: «Se superan T2 y T5; no se supera T3»
- **F19** (critical, segment 146): «Junto a la cifra principal» changes where the protocol says the 1000-sat result is disclosed. The English says next to the headline, not next to a number.  
  Proposed fix: «El resultado de 1000 sats se indica junto al titular».
- **F20** (major, segment 162): «Polvo (dust)» supplies two names without telling a general reader that the limitation concerns very low-value outputs, not literal dust.  
  Proposed fix: Las oleadas de salidas de importe ínfimo (dust) y de spam alteran esta medida.
- **F21** (critical, segment 164): «A lo largo de esos años» omits 2014–25; «pero menos últimamente» can be read as a fall in spending itself rather than a smaller difference.  
  Proposed fix: Replace the bracketed title with «[En 2014–25, las monedas grandes de bitcoin se gastaron más, pero la diferencia fue menor en el tramo más reciente]».
- **F22** (major, segment 198): The English-only phrases beginning «fixed-mix F», «actual A» and «ageing-only M» leave the calculation unexplained in Spanish. The translation only defines the last technical term.  
  Proposed fix: Del protocolo: «F con mezcla fija (mezcla del período base × tasas de gasto de este trimestre)», junto a «A observada» y «M con solo el cambio en la composición por edades (mezcla de edades de este trimestre × H)», con «las tasas de gasto H y la mezcla de edades del período base». En el protocolo, hazard es la tasa de gasto de una banda de edad.
- **F23** (critical, segment 210): «Existía en esa fecha» does not preserve the time bound in «existed by that date»: the timestamp shows the plan already existed no later than that date, not when the plan was first made.  
  Proposed fix: «Lo que muestra que el plan ya existía a más tardar en esa fecha (un sello de tiempo)».
- **F24** (major, segment 227): In «distintos mineros hicieran cosas opuestas, se cancelarían entre sí», the grammatical subject of «se cancelarían» is the miners. The limitation is that the effects of their actions would cancel in the network-wide measure.  
  Proposed fix: La medida abarca toda la red. Si distintos mineros actuaran de maneras opuestas, los efectos de sus acciones se compensarían entre sí.
- **F25** (major, segment 237): «La diferencia entre el último bloque y sus vecinos» does not name the quantity being compared. The gap is a time interval, not a difference in block height or another property.  
  Proposed fix: Se mide en segundos por período, a partir del intervalo de tiempo entre el último bloque y los bloques vecinos, comparado con el mismo intervalo calculado para los demás bloques del período.
- **F26** (major, segment 247): «Nulos de tasa equiparada» sounds like null results for an unspecified rate, rather than controls constructed from exchange rates.  
  Proposed fix: Controles nulos con tipos de cambio equiparados (monedas placebo)<a class="perm" href="#matched-rate-nulls" aria-label="Link to Matched-rate nulls (placebo currencies)">#</a>
- **F27** (major, segment 248): «Enlace a Nulos de tasa equiparada» repeats the ambiguous name in the accessible label.  
  Proposed fix: Enlace a Controles nulos con tipos de cambio equiparados (monedas placebo)
- **F28** (major, segment 252): The untranslated quote beginning «its 16 matched-rate nulls» leaves out the construction rule for Spanish readers, including why the constants were selected. «Bajo cada uno de sus 16 nulos» does not make clear that the measure is calculated for each control.  
  Proposed fix: Del protocolo: «sus 16 controles nulos con tipos de cambio equiparados (el tipo de cambio de la propia moneda × constantes fijas elegidas para que ningún número redondo se transforme en un valor cercano a otro número redondo)». El exceso de importes redondos de una moneda se compara con la misma medida calculada para cada uno de sus 16 controles.
- **F29** (major, segment 256): The bracketed title writes «cincuenta dólares» where the English uses digits and shows a concrete example of the round-dollar notation being studied.  
  Proposed fix: [¿Coinciden los importes de bitcoin con cifras redondas en dólares, como $50?]
- **F30** (major, segment 259): «Edad media de las monedas al gastarse» omits bitcoin from the heading and can be read as referring to ordinary currency.  
  Proposed fix: Edad media de las monedas de bitcoin al gastarse<a class="perm" href="#age-at-spending" aria-label="Link to Mean age at spending">#</a>
- **F31** (major, segment 260): «Enlace a Edad media de las monedas al gastarse» leaves the same ambiguity in the accessible label.  
  Proposed fix: Enlace a Edad media de las monedas de bitcoin al gastarse
- **F32** (critical, segment 270): «A lo largo de esos años» omits 2014–25; «pero menos últimamente» can put the decline on spending itself rather than on the difference.  
  Proposed fix: Replace the bracketed title with «[En 2014–25, las monedas grandes de bitcoin se gastaron más, pero la diferencia fue menor en el tramo más reciente]».
- **F33** (major, segment 278): «Las horas escritas en ellos, sumados entre todos los mineros» can imply that the researchers add up the timestamps themselves. The point is that the measurements cover all miners together.  
  Proposed fix: Nuestros estudios sobre minería miden el ritmo de los bloques y las horas registradas en ellos, tomando en conjunto los bloques de todos los mineros.
- **F34** (major, segment 291): «Research outcome» is left in English as the name of a line readers are meant to locate. The same label is «Resultado de la investigación» in this glossary.  
  Proposed fix: Use «La línea “Resultado de la investigación” en la sección “Métodos y resultados completos” de un estudio…», copying the exact published Spanish labels if they differ.
- **F35** (major, segment 305): The inline expression changes the source literal «1,000 sats» to «1000 sats»; inline code must be preserved verbatim.  
  Proposed fix: <code class="f">count(amount mod 1,000 sats = 0) ÷ counted outputs</code>
- **F36** (critical, segment 315): «Un importe redondo de 10 000 sats» sounds like exactly 10 000 sats, contradicting the examples. The measure counts exact multiples of 10 000 sats.  
  Proposed fix: La proporción de monedas cuyo importe es un múltiplo exacto de 10 000 sats, como 50 000 o 120 000 sats. Un sat es una cienmillonésima parte de un bitcoin.
- **F37** (major, segment 319): The inline expression changes «10,000 sats» to «10 000 sats»; inline code must be preserved verbatim.  
  Proposed fix: <code class="f">count(amount mod 10,000 sats = 0) ÷ counted outputs</code>
- **F38** (major, segment 326): «Neto de azar» is an opaque calque in a heading. The measure deducts an estimate of the share expected by chance.  
  Proposed fix: Redondo en dólares (descontando lo esperado por azar)<a class="perm" href="#round-in-dollars" aria-label="Link to Round in dollars (net of chance)">#</a>
- **F39** (major, segment 327): «Enlace a Redondo en dólares (neto de azar)» repeats the opaque wording in the accessible label.  
  Proposed fix: Enlace a Redondo en dólares (descontando lo esperado por azar)
- **F40** (critical, segment 372): «A lo largo de esos años» omits 2014–25; «pero menos últimamente» can be read as a fall in spending rather than a narrowing difference.  
  Proposed fix: Replace the bracketed title with «[En 2014–25, las monedas grandes de bitcoin se gastaron más, pero la diferencia fue menor en el tramo más reciente]».
- **F41** (major, segment 387): «Por número (monedas existentes)» neither identifies bitcoin nor clearly names what is counted, an important distinction from the adjacent measure by value.  
  Proposed fix: Tasa de gasto por recuento (monedas de bitcoin existentes)<a class="perm" href="#count-spending-rate" aria-label="Link to Spending rate by count (existing coins)">#</a>
- **F42** (major, segment 388): «Enlace a Tasa de gasto por número (monedas existentes)» repeats the ambiguous count label and omits bitcoin.  
  Proposed fix: Enlace a Tasa de gasto por recuento (monedas de bitcoin existentes)
- **F43** (major, segment 396): «No gastos repetidos» reads as recurring expenses, not repeated use of the same coin, and uses the glossary's forbidden plural for spend events.  
  Proposed fix: Cada moneda solo puede gastarse una vez, así que es una tasa por moneda existente al inicio, no un recuento de usos repetidos de una misma moneda.
- **F44** (major, segment 401): «Monedas existentes» omits bitcoin from the heading, leaving the population open to an ordinary-currency reading.  
  Proposed fix: Tasa de gasto por valor (monedas de bitcoin existentes)<a class="perm" href="#value-spending-rate" aria-label="Link to Spending rate by value (existing coins)">#</a>
- **F45** (major, segment 402): «Enlace a Tasa de gasto por valor (monedas existentes)» similarly does not identify bitcoin.  
  Proposed fix: Enlace a Tasa de gasto por valor (monedas de bitcoin existentes)
- **F46** (major, segment 415): «No resuelto» replaces the fixed result label «sin resolver», making it harder to match this glossary entry to the same outcome category in studies.  
  Proposed fix: Respaldado, sin resolver y descartado<a class="perm" href="#supported-unresolved" aria-label="Link to Supported, unresolved and ruled out">#</a>
- **F47** (major, segment 416): The accessible label repeats «no resuelto» instead of the fixed result label.  
  Proposed fix: Enlace a Respaldado, sin resolver y descartado
- **F48** (major, segment 420): «El resultado pasó la regla» does not clearly say that the result met a rule, and «No resuelto» does not match the fixed outcome label.  
  Proposed fix: Respaldado: el resultado cumplió la regla que dejamos por escrito antes de realizar la prueba. Sin resolver: el rango era demasiado amplio o cruzaba el umbral, por lo que los datos no permitían zanjar la cuestión. Descartado: todo el rango quedó por debajo del efecto más pequeño que importa.
- **F49** (major, segment 422): «No resuelto» does not match the fixed statistical outcome label whose limitation this sentence explains.  
  Proposed fix: «Sin resolver» no equivale a «sin efecto». Significa que no pudimos determinarlo.
- **F50** (major, segment 433): «Emergencia y coordinación» suggests emergencies rather than the emergence of order. «Compensaciones» can suggest reimbursement rather than trade-offs, and «registro» fails to distinguish the ledger from the research register.  
  Proposed fix: Use «Surgimiento y coordinación», «Costos, límites y disyuntivas inherentes al sistema» and «las monedas, los importes y los tiempos del registro contable».
- **F51** (major, segment 458): «Gastó diez veces lo que contiene» makes the size band sound like an actor. The figure compares the amount of bitcoin moved from the band with the amount it contains.  
  Proposed fix: La cantidad de bitcoin gastada en un año de las monedas de una banda de tamaño, dividida entre la cantidad de bitcoin que contiene esa banda. Un 10 significa que se gastó diez veces la cantidad de bitcoin que contiene la banda.
- **F52** (major, segment 460): «La banda gastó diez veces sus tenencias promedio» attributes spending and ownership to a size category. The calculation uses the sats in that category, not an actor's holdings.  
  Proposed fix: Sats gastados en un año de las monedas de la banda, divididos entre la cantidad media diaria de sats en esa banda. Una rotación de 10 significa que se gastó diez veces esa cantidad media diaria. No significa que cada moneda se moviera diez veces.
- **F53** (major, segment 464): «Saldo de trabajo» is a calque that does not clearly identify a balance used for ongoing activity.  
  Proposed fix: Es rotación de monedas, no de personas. Si un mismo dueño mueve muchas veces el saldo que usa para sus operaciones, la rotación aumenta.
- **F54** (critical, segment 466): «A lo largo de esos años» omits 2014–25; «pero menos últimamente» can be read as a fall in spending itself rather than a smaller difference.  
  Proposed fix: Replace the bracketed title with «[En 2014–25, las monedas grandes de bitcoin se gastaron más, pero la diferencia fue menor en el tramo más reciente]».

## Could not verify

- Exact matches to the published Spanish section headings, protocol table labels, and linked study titles; the destination pages were not supplied.
- Whether the rendered A–Z index is intended to follow the English headwords or the Spanish headings, and whether its anchors and filters work on the live page.

## Minimal-diff review, 2026-12-28

Segments [11, 193, 194, 195, 196, 198, 200, 202, 204, 206, 312, 313, 314, 315, 317, 319, 321, 323, 325, 326, 327, 328, 329, 331, 333, 335, 339, 393, 394, 395, 396, 398, 400, 402, 404, 406, 410, 419, 420, 421, 422, 424, 426, 428, 430, 432, 445, 446, 447, 448, 450, 452, 454, 458, 527, 533] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.07.

Only after the fixes below. Several changed segments misstate what a measure counts or compares, including the fee ratio, the round-amount window, and the share of coins that newly meet the fee-cost threshold.

- **F55** (major, segment 193): “Proporción mantenida” does not tell readers that the denominator is the share of total bitcoin contained in the coins. “Frente a” describes a comparison but does not identify the quotient, and the heading does not identify the coins as bitcoin.  
  Proposed fix: Replace the heading text with “Por tamaño de las monedas de bitcoin: proporción de comisiones dividida entre la proporción del bitcoin total que contienen”.
- **F56** (major, segment 194): “Proporción mantenida, por tamaño de moneda” leaves the denominator and the meaning of “moneda” unclear in the link label.  
  Proposed fix: Enlace a: Por tamaño de las monedas de bitcoin: proporción de comisiones dividida entre la proporción del bitcoin total que contienen
- **F57** (critical, segment 196): “100 veces más” can be read as 100 times the expected share in addition to the expected share. The English explicitly defines 100 as 100 times the expected share in total.  
  Proposed fix: Este número expresa la proporción observada como múltiplo de la esperada: 100 significa que la proporción observada fue 100 veces la esperada.
- **F58** (major, segment 198): “Todo el bitcoin mantenido” and “el valor mantenido” are unclear calques that can suggest people's holdings rather than the value in unspent coins measured at each block.  
  Proposed fix: Para cada año calendario: la proporción de las comisiones de transacción del año asignada a las monedas de menos de 0.01 bitcoin, dividida entre la proporción del bitcoin total en monedas sin gastar que contienen esas monedas. La comisión de cada transacción se reparte entre las monedas que gasta, en proporción a su valor. El valor de las monedas sin gastar se mide al final de cada bloque y se promedia a lo largo del año.
- **F59** (critical, segment 202): “Cuenta gastos” can be read as counting purchases, and “cuenta monedas en reposo” explicitly implies a coin count on the holding side. That side measures the bitcoin value in unspent coins.  
  Proposed fix: Una moneda no es un dueño y cada comisión corresponde a una transacción. La parte de las comisiones se basa en las monedas que se gastan y la de la tenencia, en el valor de las monedas que siguen sin gastarse. Por eso, el cociente no representa una factura de comisiones por persona.
- **F60** (critical, segment 204): “Soportan muchas más comisiones que valor” suggests that fees exceed the coins' own value. The finding compares their share of all fees with their share of total value. The citation also drops the required English title.  
  Proposed fix: <a href="/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/">On Bitcoin, small coins carry far more fees than value</a> [En Bitcoin, a las monedas de menor valor se les atribuye una proporción de las comisiones mucho mayor que la proporción del valor total que contienen]
- **F61** (major, segment 312): “Proporción de multifirma revelada” can mean the fraction of all multisig activity that was revealed, rather than the fraction of coins spent alone whose revealed rule was multisig. The heading also omits bitcoin.  
  Proposed fix: Replace the heading text with “Por tamaño de las monedas de bitcoin: proporción que revela una regla multifirma al gastarse por separado”.
- **F62** (major, segment 313): “Proporción de multifirma revelada, por tamaño de moneda” leaves the population being counted unclear in the link label.  
  Proposed fix: Enlace a: Por tamaño de las monedas de bitcoin: proporción que revela una regla multifirma al gastarse por separado
- **F63** (major, segment 315): “Gastadas por separado en un grupo de tamaño” does not make clear that no other coin was spent in the same transaction. “Bloqueo nombraba” also obscures that the text is describing a spending rule that specifies keys.  
  Proposed fix: Dentro de un grupo de tamaño, de las monedas gastadas en transacciones que no gastaron ninguna otra moneda, la proporción cuya regla de gasto especificaba varias claves. La regla de gasto establece qué condiciones deben cumplirse para gastar una moneda.
- **F64** (major, segment 317): “Gastos de una sola moneda” and “cada gasto” can be read as purchases or expenditures. The counted event is a transaction that spends exactly one coin. “Bloqueo revelado” should name the spending rule defined in segment 315.  
  Proposed fix: Para cada periodo y grupo de tamaño: la proporción de transacciones que gastan una sola moneda y cuya regla de gasto revelada el clasificador congelado del estudio clasifica como multifirma (2 de 2, 2 de 3 u otro patrón m de n). Los grupos se definen por el valor de la moneda en bitcoin: menos de 0.01, de 0.01 a 0.1, de 0.1 a 1, de 1 a 10, de 10 a 100, y 100 o más. Cada transacción de este tipo se cuenta una vez.
- **F65** (major, segment 321): “Bloqueo escrito” can be read as a restriction that freezes the coin, and “gastos multifirma” sounds like expenditures. The limitation is about what the recorded spending rule reveals, not how many keys actually signed.  
  Proposed fix: La medida se basa en la regla de gasto escrita, no en cuántas claves se usaron para firmar. Taproot puede ocultar que una moneda se gastó con una regla multifirma, sobre todo entre 2023 y 2025.
- **F66** (major, segment 323): In the standalone citation, “monedas de Bitcoin más grandes” does not clearly identify value as the comparison, and “bloqueos” can suggest that the coins are frozen rather than subject to spending rules.  
  Proposed fix: <a href="/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/">Do bigger Bitcoin coins have locks with more keys?</a> [¿Las monedas de bitcoin de mayor valor tienen reglas de gasto con más claves?]
- **F67** (major, segment 326): “Redondo en una divisa (neto de azar)” reads as a literal fragment in Spanish. It does not say what is near a round figure or what the chance adjustment subtracts.  
  Proposed fix: Replace the heading text with “Proporción de monedas de bitcoin con un valor cercano a una cifra redonda en una divisa, descontando lo esperado por azar”.
- **F68** (major, segment 327): “Redondo en una divisa (neto de azar)” leaves the link label without a clear subject or an intelligible description of the adjustment.  
  Proposed fix: Enlace a: Proporción de monedas de bitcoin con un valor cercano a una cifra redonda en una divisa, descontando lo esperado por azar
- **F69** (critical, segment 329): “Valen casi una cifra redonda” suggests values just below the round figure. The English includes values close to it on either side.  
  Proposed fix: De cada 100 monedas contadas, cuántas tienen un valor cercano a una cifra redonda (como 500 o 5000) en una divisa dada, tras restar el número que cabría esperar solo por azar.
- **F70** (critical, segment 331): “A menos de un 1 %” excludes coins exactly 1% from the round figure; “within 1%” includes the boundary.  
  Proposed fix: Replace “las monedas que están a menos de un 1 % de una cifra redonda” with “las monedas cuyo valor difiere en no más de un 1 % de una cifra redonda”.
- **F71** (critical, segment 335): “Apartar las cifras que se parecen a las del dólar” says that figures are set aside and does not identify the exclusion criterion. The removed observations are coins whose dollar values are near a round dollar figure.  
  Proposed fix: Excluir las monedas cuyo valor en dólares se acerca a una cifra redonda deja fuera parte del intervalo de cada divisa; la estimación de lo esperado por azar tiene en cuenta esa exclusión.
- **F72** (major, segment 393): “Monedas que cuestan más añadir de lo que contienen” is malformed and leaves the heading unclear on its own: it does not name bitcoin or say where the coins are being added.  
  Proposed fix: Replace the heading text with “Proporción de monedas de bitcoin que cuesta más añadir a una transacción de lo que valen”.
- **F73** (major, segment 394): “Monedas que cuestan más añadir de lo que contienen” does not make the cost-versus-value comparison clear in the link label.  
  Proposed fix: Enlace a: Proporción de monedas de bitcoin que cuesta más añadir a una transacción de lo que valen
- **F74** (critical, segment 396): “Supera ese umbral por primera vez” suggests a first crossing over time and can reverse the comparison by implying that the coin's value rises above the fee. The measure compares scenarios and counts coins that newly meet the at-most criterion. “Valorada a una única tasa de comisión” also makes it sound as though the fee rate sets the coin's value rather than its cost of inclusion.  
  Proposed fix: Para cada tipo de firma y tasa de comisión: la proporción de monedas cuyo valor no supera la comisión por añadir a una transacción una entrada de ese tipo (la tasa de comisión multiplicada por el tamaño virtual de la entrada). Se calcula a partir del conjunto de salidas no gastadas en un bloque, usando una sola tasa de comisión fija para calcular el costo de añadir cada moneda. También se calcula qué proporción de todo el bitcoin contienen esas monedas y qué proporción de monedas cumple el criterio con el tipo evaluado, pero no en el escenario de comparación en el que se calcula el costo de todas como Taproot o el de cada una según su tipo actual.
- **F75** (critical, segment 398): The repeated “supera ese umbral por primera vez” again turns a comparison between scenarios into a first crossing over time and can put the coins on the wrong side of the threshold. The fixed rate is used to calculate input cost, not coin value.  
  Proposed fix: Para cada tipo de firma y tasa de comisión: la proporción de monedas cuyo valor no supera la comisión por añadir a una transacción una entrada de ese tipo (la tasa de comisión multiplicada por el tamaño virtual de la entrada). Se calcula a partir del conjunto de salidas no gastadas en un bloque, usando una sola tasa de comisión fija para calcular el costo de añadir cada moneda. También se calcula qué proporción de todo el bitcoin contienen esas monedas y qué proporción de monedas cumple el criterio con el tipo evaluado, pero no en el escenario de comparación en el que se calcula el costo de todas como Taproot o el de cada una según su tipo actual.
- **F76** (major, segment 400): The inline code was translated, including “share(scheme, fee rate)”. Inline code must remain unchanged.  
  Proposed fix: <code class="f">share(scheme, fee rate) = #coins with value &lt;= fee rate x input virtual size / #coins at the snapshot (coins inside a value band placed evenly on a log scale)</code>
- **F77** (major, segment 402): “Precio de comisión fijo” can be read as a fixed total fee, not a fixed fee rate. “Disposición de gasto supuesta” does not clearly identify the assumed transaction layout.  
  Proposed fix: Replace “un único precio de comisión fijo; tamaños de firma provisionales y una disposición de gasto supuesta” with “una sola tasa de comisión fija; tamaños de firma provisionales y una estructura supuesta para la transacción en la que se gasta la moneda”.
- **F78** (major, segment 404): The citation replaces the English title with its translation. TEN citations must retain the exact English title and put the translation in brackets.  
  Proposed fix: <a href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold?</a> [¿Costarían las nuevas firmas de Bitcoin más de lo que contienen las monedas de muy bajo valor?]
- **F79** (major, segment 410): “Una o dos importes” has incorrect agreement, and “usan estas” can point to “las piezas” instead of identifying the one- or two-amount transactions used for the main figures.  
  Proposed fix: Una transacción que crea uno o dos importes, las piezas de bitcoin que envía. Nuestras cifras principales sobre importes redondos se basan en transacciones de este tipo.
- **F80** (major, segment 419): “Concentración de gastos” suggests a concentration of expenditures. The heading names a concentration of coins spent around the six-confirmation mark, not a pattern of purchases.  
  Proposed fix: Replace the heading text with “Concentración de monedas de bitcoin gastadas en torno a las seis confirmaciones”.
- **F81** (major, segment 420): “Concentración de gastos” carries the same expenditure reading into the link label.  
  Proposed fix: Enlace a: Concentración de monedas de bitcoin gastadas en torno a las seis confirmaciones
- **F82** (major, segment 422): “Las antigüedades situadas a ambos lados” does not clearly identify what supplies the expected count: the counts at the adjacent ages, measured in blocks since creation.  
  Proposed fix: En puntos porcentuales, cuánto superó el número de monedas gastadas seis o siete bloques después de su creación al esperado a partir de los recuentos a los cinco y a los ocho bloques.
- **F83** (major, segment 424): “Exceso de gastos a las antigüedades” sounds like expenditures and obscures the measured event: a coin being spent a specified number of blocks after creation.  
  Proposed fix: Para cada año o mes: el exceso en el número de monedas gastadas seis y siete bloques después de su creación respecto del recuento esperado a partir de los datos para cinco y ocho bloques, menos el mismo exceso medido para los plazos placebo de 4, 9, 10 y 11 bloques. Un plazo placebo es aquel en el que no se espera una concentración.
- **F84** (major, segment 428): “Son gastos” suggests expenditures, and “gastador automatizado de gran tamaño” can be read as the size of the actor rather than the volume of coins it spends. “3 a 4 puntos” also leaves the unit implicit in a passage about percentages.  
  Proposed fix: Se cuentan monedas gastadas, no decisiones. El resultado depende de la referencia utilizada: con una segunda referencia, el resultado es de 3 a 4 puntos porcentuales menor en el periodo de 2022 a 2025. Un solo actor que gaste muchas monedas de forma automatizada puede generar esa concentración, y el valor de una moneda no es el valor de un pago.
- **F85** (major, segment 452): The translation changes the thousands separators inside inline code. The code must be copied exactly, even where its formatting differs from Spanish prose.  
  Proposed fix: <code class="f">round amount × close_usd, binned &lt;3,000; 3,000–10,000; 10,000–30,000; ≥30,000 dollars</code>
- **F86** (major, segment 527): “Lo que solía costar ... durante dos semanas” can read as a price that used to prevail, rather than a typical cost calculated over a two-week period at different parts of the price distribution.  
  Proposed fix: El costo típico del espacio en los bloques de Bitcoin a lo largo de un periodo de dos semanas, en el extremo de precios bajos, en el centro o en el extremo de precios altos.
- **F87** (major, segment 533): “Tasas ofrecidas” does not identify them as fee rates, and “puntos de corte sobre el espacio de bloque” leaves the weighting unclear. Without that explanation, “una transacción grande” can mean a transaction for a large amount rather than one that occupies more block space.  
  Proposed fix: Muestra las tasas de comisión ofrecidas por el espacio de bloque, no lo que pagó en total un usuario. Los umbrales de las tasas bajas y altas se calculan según el espacio de bloque que ocupa cada transacción, por lo que las que ocupan más espacio tienen más peso.

## Minimal-diff review, 2026-12-28

Segments [2, 28, 45, 88, 93, 94, 108, 110, 115, 116, 118, 127, 128, 146, 162, 193, 194, 196, 202, 204, 224, 241, 251, 261, 262, 273, 274, 292, 314, 321, 326, 327, 329, 331, 335, 357, 368, 369, 396, 398, 402, 421, 422, 424, 428, 459, 471, 472, 480, 485, 486, 499, 500, 504, 506, 517, 527, 542, 544, 548] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.06.

Only after the fixes below. The translation needs to clarify what several measures count and compare, and correct wording that can reverse a threshold comparison or turn a share of fee value into a count of fees.

- **F88** (major, segment 2): «Cómo calculamos las medidas» drops the promise to explain exactly how the counts are made. A standalone description should distinguish the counting procedure from a general explanation of the calculation.  
  Proposed fix: Qué significan nuestras medidas y términos clave sobre Bitcoin, en lenguaje sencillo; cómo hacemos exactamente cada recuento, cuáles son los límites de cada medida y cómo citarla.
- **F89** (major, segment 28): «Más monedas antiguas no parezcan menos gasto» does not clearly express the risk of mistaking a shift toward older coins for a decline in spending.  
  Proposed fix: Mantiene constante de un año a otro la proporción de monedas antiguas y recientes, para que una mayor presencia de monedas antiguas no dé la impresión de que disminuyó el gasto.
- **F90** (major, segment 110): «Y_calm equals Y_frozen» leaves the defining comparison in English, and «el dólar lleva la delantera» drops the quoted classification label, making it sound like a broader statement about the dollar.  
  Proposed fix: De la «Regla para la página» de la enmienda al protocolo: «C1: Y_calm es igual a Y_frozen» significa «El año de cruce puede presentarse como confirmado en días tranquilos». Y_frozen es el año de cruce que indican las pruebas congeladas; Y_calm es el primer año a partir del cual todos los años posteriores se clasifican como «dólar por delante» en el recuento de los días tranquilos. Las otras clases son C2 (cruce anterior en días tranquilos), C3 (cruce posterior o sin cruce en días tranquilos) y C4 (no identificable).
- **F91** (major, segment 118): «Un importe individual de bitcoin que crea una transacción» can be read as the amount creating the transaction. In the next sentence, «entera» can then appear to refer to the transaction rather than the coin.  
  Proposed fix: Una moneda de bitcoin es un importe individual que se crea en una transacción. La moneda se gasta entera, nunca en parte. Una billetera suele contener varias monedas.
- **F92** (major, segment 146): «T2, T5 pass; T3 fails» leaves the classification rule in English. The test names must stay unchanged, but the outcomes must be translated.  
  Proposed fix: «T2 y T5 cumplen el criterio; T3 no lo cumple».
- **F93** (critical, segment 146): «El redondeo en bitcoin se cuenta a 10 000 sats o más» can make 10 000 sats sound like a minimum coin value rather than the unit used to identify round amounts.  
  Proposed fix: «La ventaja del dólar se mantiene solo cuando se usa una unidad de redondeo de 10 000 sats o más para identificar los importes redondos en bitcoin; el resultado de 1000 sats se indica junto al titular. La tendencia se sostiene».
- **F94** (major, segment 193): «Proporción mantenida» can mean a proportion kept constant, not the share of bitcoin the coins contain. «Por tamaño de moneda» also omits Bitcoin from the heading. The separately supplied link label in segment 194 already makes both points clear.  
  Proposed fix: Replace the heading text before the link with «Por tamaño de las monedas de bitcoin: proporción de comisiones dividida entre la proporción del bitcoin total que contienen».
- **F95** (critical, segment 196): «1 de cada 100 de las comisiones» reads as one fee out of 100 fees. The ratio compares shares of the total amount paid in fees, not counts of fee charges.  
  Proposed fix: Si un grupo de monedas contiene 1 de cada 100 partes del total de bitcoin, cabría esperar que le correspondiera 1 de cada 100 partes del importe total de las comisiones. Este número expresa la proporción observada como múltiplo de la esperada: 100 significa que la proporción observada fue 100 veces la esperada.
- **F96** (major, segment 251): «Comparada con la misma cifra» has no clear antecedent: «comparada» does not agree with «intervalo». The wording obscures that the comparison uses the equivalent time gap for the other blocks.  
  Proposed fix: Se mide en segundos por período: se compara el intervalo de tiempo entre el último bloque y sus vecinos con el intervalo equivalente para los demás bloques del período.
- **F97** (major, segment 261): «Monedas placebo» can be read as placebo Bitcoin coins on a page that uses «moneda» for an individual piece of bitcoin. The controls here are currencies, called «divisas» elsewhere on the page.  
  Proposed fix: Replace the heading text before the link with «Controles nulos con tasa equiparada (divisas placebo)».
- **F98** (major, segment 262): The standalone link label repeats «monedas placebo», blurring the distinction between currencies and individual Bitcoin coins.  
  Proposed fix: Enlace a Controles nulos con tasa equiparada (divisas placebo)
- **F99** (major, segment 292): «Las horas escritas en ellos» can mean only the time of day. The study uses the recorded block timestamps, which include dates as well as times.  
  Proposed fix: Vemos bloques, no a las personas que están detrás. Nuestros estudios sobre minería miden el ritmo de los bloques y las fechas y horas registradas en ellos, tomando en conjunto los bloques de todos los mineros.
- **F100** (major, segment 321): «Una moneda no es una tenencia» is an opaque rendering of a limitation: the individual coin being observed is not a bitcoin balance.  
  Proposed fix: Una moneda no equivale a un saldo de bitcoin, y solo se observan las monedas gastadas.
- **F101** (critical, segment 398): «Cada moneda valorada a una única tasa de comisión fija» suggests that the fee rate sets the coin's value, rather than the cost of adding it as an input. «Supera ese umbral por primera vez» reverses the direction of the criterion and makes a comparison between scenarios sound like a first occurrence over time. Segment 396 gives the correct comparison for the identical English.  
  Proposed fix: Para cada tipo de firma y tasa de comisión: la proporción de monedas cuyo valor no supera la comisión por añadir a una transacción una entrada de ese tipo (la tasa de comisión multiplicada por el tamaño virtual de la entrada). Se calcula a partir del conjunto de salidas no gastadas en un bloque, usando una sola tasa de comisión fija para calcular el costo de añadir cada moneda como entrada. También se calcula qué proporción de todo el bitcoin contienen esas monedas y qué proporción de monedas cumple el criterio con el tipo evaluado, pero no en el escenario de comparación en el que se calcula el costo de todas como Taproot o el de cada una según su tipo actual.
- **F102** (major, segment 424): «Plazos placebo» suggests deadlines or allowed periods. The numbers identify ages at spending, measured in blocks since the coins were created.  
  Proposed fix: Para cada año o mes: el exceso en el número de monedas gastadas seis o siete bloques después de su creación respecto del recuento esperado a partir de los datos para cinco y ocho bloques, menos el mismo exceso medido a las edades de control de 4, 9, 10 y 11 bloques desde la creación de las monedas. Una edad de control (placebo) es aquella en la que no se espera una concentración de monedas gastadas.
- **F103** (major, segment 480): «Por moneda inicial» does not clearly identify the denominator as the coins already in existence at the start of the quarter. It can sound like an original coin rather than a member of the starting stock.  
  Proposed fix: Cada moneda solo puede gastarse una vez, así que la tasa se calcula por moneda que ya existía al inicio del trimestre, sin contar gastos repetidos de una misma moneda. Las monedas creadas y gastadas dentro del trimestre quedan fuera.
- **F104** (major, segment 542): «El bitcoin gastado de una banda de tamaño» does not clearly say that coins are grouped by size and that the numerator is the amount of bitcoin spent from that group, not a count of its coins.  
  Proposed fix: Para un grupo de monedas de tamaño similar, se divide la cantidad de bitcoin gastada en un año entre la cantidad de bitcoin que contiene el grupo. Un 10 significa que se gastó diez veces la cantidad que contiene el grupo.
- **F105** (major, segment 544): «Sats gastados de la banda» repeats the unclear group label from segment 542. «El promedio de sats que la banda contuvo cada día» also leaves it unclear whether an average is taken within each day or across the daily balances.  
  Proposed fix: Se divide la cantidad de sats gastada por las monedas del grupo durante el año entre el promedio de las cantidades de sats que contenía el grupo en cada uno de esos días. Una rotación de 10 significa que se gastó diez veces ese promedio. No significa que cada moneda se moviera diez veces.

## Minimal-diff review, 2026-12-29

Segments [11, 180, 181, 182, 183, 185, 187, 189, 191, 193, 216, 410, 412, 442] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The heading and its accessible label blur the distinction between two measures, parts of the definition obscure what is being compared, and the formula does not preserve the source code.

- **F106** (major, segment 180): “Conservan su valor en dólares o su cantidad en bitcoin tras cambios de precio” reads as one combined category measured after price changes. The English names two separate excess measures across price swings.  
  Proposed fix: Replace the heading text before the link with: “Importes repetidos durante oscilaciones del precio de bitcoin: exceso sobre lo esperado por azar para los que conservan su valor en dólares y para los que conservan su cantidad de bitcoin”.
- **F107** (major, segment 181): “Enlace a Exceso de importes repetidos que conservan su valor en dólares o su cantidad en bitcoin tras cambios de precio” repeats the combined category and the changed timing in the accessible label.  
  Proposed fix: Enlace a «Importes repetidos durante oscilaciones del precio de bitcoin: exceso sobre lo esperado por azar para los que conservan su valor en dólares y para los que conservan su cantidad de bitcoin»
- **F108** (major, segment 183): “Series recurrentes a un mismo script receptor” does not clearly say what recurs. The series consists of outputs sent to the same receiving script.  
  Proposed fix: Para las series de salidas enviadas repetidamente a un mismo script receptor
- **F109** (major, segment 185): “Series recurrentes a un mismo script receptor” again leaves unclear what is grouped into a series.  
  Proposed fix: Para las series de salidas enviadas repetidamente a un mismo script receptor
- **F110** (major, segment 185): “Se mantuvo dentro del 0.5 %” and “se mantuvo dentro del 2 %” do not clearly identify the percentages as maximum changes between the two outputs in a pair.  
  Proposed fix: Lado del bitcoin: la proporción de esos pares en los que el importe en sats varió como máximo un 0.5 % entre ambas salidas. Lado del dólar: entre los pares restantes, la proporción en la que el valor en USD varió como máximo un 2 % entre ambas salidas.
- **F111** (major, segment 185): “Es el nivel del azar” can attach to the price-move bucket rather than to the permutation mean. “Pares de cambio” also obscures that the unit refers to output pairs selected because the price moved by the stated amount.  
  Proposed fix: A cada proporción se le resta la media de esa misma proporción en 100 permutaciones, en las que los cambios de precio se barajan entre pares del mismo estrato de año natural, antigüedad de la serie, separación y grupo por magnitud de la variación del precio (todas las variaciones de esta magnitud se incluyen en un solo grupo). Esa media es el nivel esperado por azar. Las diferencias se expresan en puntos porcentuales para los pares seleccionados por esas variaciones del precio.
- **F112** (major, segment 187): The formula inside the code tag changes “share”, “mean_perm” and “price”, among other text. Inline code must be preserved verbatim.  
  Proposed fix: <code class="f">share(|ΔUSD| ≤ 2%) − mean_perm share(|ΔUSD| ≤ 2%); share(|Δsats| ≤ 0.5%) − mean_perm share(|Δsats| ≤ 0.5%), over pairs with |Δlog price| ≥ log 1.2 (sats band checked first)</code>
- **F113** (major, segment 189): “Importes que nada cambió” obscures the caveat: the bitcoin measure includes cases in which the amount in sats did not change.  
  Proposed fix: y el lado del bitcoin incluye importes en sats que no variaron.
- **F114** (major, segment 216): “Se basa en las comisiones atribuidas a las monedas al gastarse” and “en el valor de las monedas” replace the English distinction between spending and remaining unspent with accounting details not stated in this limitation.  
  Proposed fix: Una moneda no es un dueño y cada comisión corresponde a una transacción. La parte de las comisiones contabiliza lo que se gasta y la de la tenencia contabiliza lo que sigue sin gastarse. Por eso, el cociente no representa una factura de comisiones por persona.
- **F115** (major, segment 442): “Que gaste muchas monedas” defines the size of the automated spender by the number of coins spent. The English does not specify how size is measured.  
  Proposed fix: Un solo actor que gaste a gran escala de forma automatizada puede generar esa concentración
