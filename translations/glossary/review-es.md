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
