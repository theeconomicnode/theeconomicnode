# Translation review: /es/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-22; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `5eda218638feaf5ff03cf78f672d2feb27c24d6acaef2be59ff127faf3131717`; 40291 tokens in, 8714 out; about $0.08.

## Verdict

Only after the fixes below. The Spanish description omits the finding for faster block production, and several passages obscure what was measured, how periods were compared, or what the evidence can establish.

## Findings

- **F1** (critical, segment 2): “La comisión por espacio subió con bloques más lentos” omits the fall when blocks came faster, drops “per unit,” and removes the explanation that blocks are batches of transactions. “Más en el espacio barato” also loses the superlative: the largest changes were for the cheapest space.  
  Proposed fix: De 2016 a 2024, las comisiones de Bitcoin por unidad de espacio subieron cuando los lotes de transacciones (bloques) llegaron con menor frecuencia y bajaron cuando llegaron con mayor frecuencia. Los cambios fueron mayores en el espacio más barato. No se determinó si los bloques llenos o los grandes mineros influyeron en esa relación.
- **F2** (major, segment 25): The standalone alt text uses the calques “extremo barato,” “medio” and “extremo caro” without making clear that these labels refer to levels of the fee rate.  
  Proposed fix: Oferta de bloques de Bitcoin y tasas de comisión: gráfico de barras que muestra cuánto aumentó la tasa de comisión en periodos de dos semanas con un 10 % menos de bloques al día, de 2016 a 2024. Cada estimación lleva su intervalo del 95 %: tasas de comisión más bajas, +79 % (46 % a 104 %); nivel intermedio, la tasa típica, +36 % (21 % a 46 %); tasas más altas, +16 % (8 % a 24 %).
- **F3** (major, segment 30): The repeated standalone alt text uses “extremo barato,” “medio” and “extremo caro” without tying those labels clearly to levels of the fee rate.  
  Proposed fix: Oferta de bloques de Bitcoin y tasas de comisión: gráfico de barras que muestra cuánto aumentó la tasa de comisión en periodos de dos semanas con un 10 % menos de bloques al día, de 2016 a 2024. Cada estimación lleva su intervalo del 95 %: tasas de comisión más bajas, +79 % (46 % a 104 %); nivel intermedio, la tasa típica, +36 % (21 % a 46 %); tasas más altas, +16 % (8 % a 24 %).
- **F4** (major, segment 87): “La selección de quién entra” suggests that people are selected. The proposed mechanism is selection of transactions for inclusion in blocks.  
  Proposed fix: Las pujas, la selección de las transacciones que entran en los bloques y la retención de espacio son mecanismos posibles; no se observó ninguno.
- **F5** (critical, segment 88): “Mayor que la mediana de los años estudiados” can refer to the median year or to a median of annual figures. The comparison is with the median share of full blocks across the periods in the study window.  
  Proposed fix: ¿Fue el efecto más fuerte cuando los bloques estaban más llenos (es decir, cuando la proporción de bloques llenos del periodo superaba la mediana de esa proporción en los periodos estudiados)?
- **F6** (major, segment 97): “Una comprobación planificada con 2027, que nadie ha visto” makes the unseen item the year itself, and “antes de que miremos” leaves unstated what will not be examined until the rules are fixed. The disclosure is about the 2027 data.  
  Proposed fix: Aún no se ha realizado la comprobación prevista con los datos de 2027, que nadie ha visto; sus reglas se fijarán antes de examinar esos datos.
- **F7** (critical, segment 112): “Las comisiones … se situaron en su mayoría en el piso” suggests that most individual fees were at the minimum. The statistic is about the middle of the fee market being at the minimum in most periods.  
  Proposed fix: En la mayoría de los periodos, las comisiones en la parte media del mercado se situaron en el mínimo (la tasa más baja observada en los datos), donde quizá tuvieron poco margen para responder a la oferta.
- **F8** (major, segment 130): “Excluyendo la coinbase” leaves “coinbase” unexplained at its first use; the later extraction paragraph supplies the meaning.  
  Proposed fix: que Bitcoin Core calcula sobre el peso del bloque excluyendo la transacción coinbase (la primera transacción del bloque)
- **F9** (major, segment 136): “Su ejecutor de un solo año” does not clearly identify the script, and “se sellarán en el tiempo” obscures the commitment to apply a timestamp before any 2027 period is examined.  
  Proposed fix: El script de ejecución para un solo año, la muestra mínima elegible y las reglas de interpretación se registrarán en una versión, se pondrán a prueba y recibirán un sello de tiempo antes de que se examine cualquier periodo de 2027; tal como está escrito, el script congelado no puede analizar un intervalo de un solo año.
- **F10** (major, segment 141): “Tasas de comisión confirmadas” makes it sound as though the rates themselves were confirmed. These are the rates of transactions included in blocks. Also, “algunos” can attach only to the immediately preceding protocol changes, whereas the cheap-end qualification applies to some of the alternatives across the list.  
  Proposed fix: pueden cambiar la composición de las tasas de comisión de las transacciones incluidas en los bloques o cuánto cabe en un bloque. Algunos de estos factores pueden afectar sobre todo a las tasas más bajas.
- **F11** (major, segment 154): “Con 2027, que nadie ha visto” makes the year itself the unseen item. The limitation concerns access to the 2027 data before the rules are fixed.  
  Proposed fix: Aún no se ha realizado la comprobación prevista con los datos de 2027, que nadie ha visto; sus reglas se fijarán antes de examinar esos datos.
- **F12** (major, segment 164): “Su hora” can mean only the time of day, although the extraction records the block timestamp. This is also the first use of “sats” in words, without the required gloss.  
  Proposed fix: <b>Extracción:</b> una llamada estándar por bloque, <code>getblockstats</code>, que devuelve los percentiles de la tasa de comisión del bloque (calculados sobre el peso del bloque, sin la coinbase, en sats por byte virtual; un sat es una cienmillonésima parte de un bitcoin), su peso, su número de transacciones y su sello de tiempo.
- **F13** (major, segment 166): “Usado solo para el control del rendimiento del precio” reads as monitoring or controlling the price return. The price return is a statistical control.  
  Proposed fix: <b>Precio:</b> el cierre diario de BTC/USD, que se usa únicamente para calcular la variación del precio incluida como variable de control; el nombre del archivo figura en study.json (procedencia).
- **F14** (major, segment 167): In “una fila …, que reproduce exactamente el resultado”, the relative clause can attach to “una fila.” It is the full period table, used with the published script, that reproduces the result.  
  Proposed fix: <b>Qué se publica:</b> <a href="/research/when-bitcoin-blocks-come-slower-fees-rise/materials/#data">la tabla de periodos</a>, con una fila por cada periodo de dificultad conservado (462 filas tras las exclusiones anteriores). El script publicado reproduce exactamente el resultado congelado a partir de esa tabla.
- **F15** (critical, segment 191): “Diferencia por ocupación de -2.82 a 0.01 (absoluta)” can be read as an interval for an absolute value, even though it has a negative endpoint. The interval is for the signed difference in slope units, not the difference expressed as a share.  
  Proposed fix: diferencia por ocupación de -2.82 a 0.01 (en unidades de la pendiente, no como proporción)
- **F16** (critical, segment 197): “Nuestra pendiente mediana de 2.9” makes 2.9 sound like the median of a set of slopes. It is the slope for the median fee rate.  
  Proposed fix: La pendiente de 2.9 que estimamos para la tasa de comisión mediana es mayor que ese rango
- **F17** (major, segment 198): “Pares de dos semanas elegibles” can be read as pairs spanning two weeks in total. Each pair consists of two periods of two weeks each.  
  Proposed fix: en los pares elegibles de periodos de dos semanas de 2016 a 2024
- **F18** (major, segment 221): “144 bloques … estables al día” attaches stability to the blocks rather than to the target pace, making the standalone alt text misleading.  
  Proposed fix: Las reglas de Bitcoin tienen como objetivo un ritmo constante de 144 bloques (lotes de transacciones) al día. La línea muestra periodos de dos semanas en los que el ritmo real estuvo muy por encima o muy por debajo de ese objetivo.
- **F19** (major, segment 223): The repeated alt text says “bloques … estables,” but it is the target rate of block production that is steady.  
  Proposed fix: Las reglas de Bitcoin tienen como objetivo un ritmo constante de 144 bloques (lotes de transacciones) al día. La línea muestra periodos de dos semanas en los que el ritmo real estuvo muy por encima o muy por debajo de ese objetivo.
- **F20** (major, segment 225): “Los 144 al día que fijan las reglas” presents the figure as a rate the rules set, rather than one they aim for and can miss.  
  Proposed fix: <b>Cómo leer esto:</b> el ritmo de producción de bloques osciló por encima y por debajo del objetivo de 144 bloques al día que marcan las reglas de Bitcoin (la línea discontinua).
- **F21** (major, segment 237): “Unos 26 pares de dos semanas” can be read as roughly 26 pairs spanning two weeks each, rather than pairs formed from two two-week periods. This is the sample-size limitation of the planned check.  
  Proposed fix: un año solo aporta unos 26 pares de periodos de dos semanas, así que la comprobación podría no ser concluyente
- **F22** (critical, segment 240): “No hicieron subir claramente más” can imply that fuller blocks did cause fees to rise and that only the size of the extra rise is unclear. The chart title needs to leave open whether fees rose more at all.  
  Proposed fix: No quedó claro si las comisiones de Bitcoin subieron más cuando los bloques estaban más llenos
- **F23** (major, segment 254): “La medida alta” and “la medida baja” can be read as the larger and smaller estimates. They refer to the two concentration scenarios, and it is their intervals—not their point estimates—that lie to the right of zero or cross it.  
  Proposed fix: El intervalo del escenario de concentración del límite superior queda por completo a la derecha de cero (una respuesta más débil, lo contrario de lo que predice la restricción), pero el del escenario del límite inferior cruza el cero, así que esa cuestión también queda abierta.
- **F24** (major, segment 274): “La selección de quién entra” can be read as selection of people, rather than selection of transactions for inclusion in blocks.  
  Proposed fix: Las pujas, la selección de las transacciones que entran en los bloques y la retención de espacio son mecanismos posibles; no se observó ninguno.
- **F25** (critical, segment 276): “Un término de oferta por año” can mean annual supply or supply divided by year. The sensitivity check added a supply-by-year interaction, as segment 193 specifies. The opening “evidencia como si” also reads as “evidence as if,” instead of identifying questions whose answers could distinguish the mechanisms.  
  Proposed fix: Para distinguirlas, se podría examinar si las comisiones suben cuando los bloques quedan en parte vacíos pese a que hay transacciones en espera —algo que este estudio no puso a prueba— y si el efecto se intensifica al aumentar la concentración de los pools de minería. Nuestra prueba de concentración quedó sin resolver, y una comprobación adicional que añadió un término de interacción entre la oferta y el año (que no elimina los efectos del tiempo) apuntó en sentido contrario a la predicción de la hipótesis de restricción. Así que la pregunta abierta es si algún minero restringió el espacio, y por qué.
- **F26** (major, segment 287): “Protocolo y pruebas” can send readers looking for statistical tests. In this materials link, “proofs” refers to documentary records associated with the protocol.  
  Proposed fix: <a href="/research/when-bitcoin-blocks-come-slower-fees-rise/materials/#protocol">Protocolo y comprobantes</a> · <a href="/methods/timestamps/">Registro de sellos de tiempo</a>

## Could not verify

- In segment 186, the supplied English does not settle whether a mixed pair of concentration classifications (one opposite, one with no material interaction) qualifies as “not supported.” The full P020 protocol is needed to verify that reading.
- The exact published titles and headings on linked pages not included in the supplied segments could not be checked against the glossary’s cross-reference rule.
