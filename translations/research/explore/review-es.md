# Translation review: /es/research/explore/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-31; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `315ea96c6a8980a49431f2984ca03e3f7bc4c7c55259a651b87e9364e90119d7`; 15646 tokens in, 8726 out; about $0.06.

## Verdict

Only after the fixes below. Several passages obscure what was measured or compared, and some study questions and summaries lose context that readers need when they appear on their own.

## Findings

- **F1** (major, segment 2): “Nuestros estudios” omits “economic,” so the standalone description no longer identifies the map’s research focus.  
  Proposed fix: Explore nuestro mapa de investigación sobre Bitcoin: cómo se conectan nuestros estudios económicos, qué encontró cada uno y qué preguntas quedan abiertas entre ellos.
- **F2** (major, segment 24): “Conexiones que explican los estudios” can mean connections that explain the studies. The English says the studies explain the connections.  
  Proposed fix: Conexiones explicadas por los estudios
- **F3** (major, segment 26): “Según ese estudio” introduces an attribution or paraphrase, whereas “From that study:” labels the source of the text that follows.  
  Proposed fix: De ese estudio:
- **F4** (major, segment 37): “Con un tamaño de escalón” and “con uno más fino” leave readers guessing what changes between the two comparisons. The step is the spacing between the round figures used as reference points.  
  Proposed fix: En 2025, con cierta separación entre las cifras redondas de referencia, los importes redondos en dólares fueron más frecuentes que los importes redondos en bitcoin. Con una separación menor, fueron menos frecuentes.
- **F5** (major, segment 39): “Se gasta” is the first use of “spent” on the page. Without the required gloss, readers can take it to mean purchases rather than movement on the blockchain.  
  Proposed fix: ¿Se gasta el bitcoin —es decir, se mueve en la cadena de bloques, no necesariamente como pago— más o menos que antes?
- **F6** (major, segment 40): “Las monedas pequeñas” is the first use of “coin” and lacks the required gloss. In the standalone summary, readers can take it to mean small denominations or whole coins rather than separate pieces of bitcoin of any size.  
  Proposed fix: En 2023–25, las monedas de bitcoin de bajo importe (cada moneda es una pieza separada de bitcoin) se gastaron con más frecuencia que las monedas de la misma antigüedad en 2013–16, mientras que se gastó menos del bitcoin que ya existía; el motivo no está zanjado.
- **F7** (critical, segment 48): “No mostró ningún patrón ni … ni …, lo bastante grande como para importar” can be read as ruling out any pattern. The English rules out only a pattern large enough to matter.  
  Proposed fix: En 235 periodos de dos semanas de Bitcoin, el promedio de toda la red no mostró, ni en los intervalos entre bloques ni en las horas registradas en los propios bloques, un patrón lo bastante marcado como para ser relevante.
- **F8** (critical, segment 50): “Cayeron en cifras redondas … más que” does not clearly express a frequency comparison and can suggest a fall in value. “Atrajeron un exceso” suggests attraction and leaves unclear that the excess is in frequency, not value.  
  Proposed fix: Entre 2020 y noviembre de 2026, los importes de bitcoin inferiores a 10 000 dólares coincidieron con cifras redondas en dólares con más frecuencia que con cifras cercanas. En euros, yenes, libras y yuanes, la diferencia de frecuencia a favor de las cifras redondas fue mucho menor.
- **F9** (major, segment 55): “Bloqueos” can suggest that coins were blocked or frozen. The locks in the question are conditions for spending the coins.  
  Proposed fix: ¿Las monedas de bitcoin de mayor importe tienen condiciones de gasto que especifican más claves?
- **F10** (critical, segment 56): “Sin otras monedas en la misma transacción” can exclude other coins created by the transaction, not just other coins spent in it. Also, “un bloqueo con varias claves” omits that the spending condition explicitly names the keys.  
  Proposed fix: En Bitcoin, en 2017–25, entre las monedas gastadas de una en una, la frecuencia con que se observó una condición de gasto que especificaba varias claves en las monedas de importe mediano fue más de cuatro veces la observada en las de importe muy pequeño; algunas de esas condiciones pueden estar ocultas.
- **F11** (major, segment 57): “¿Cargó el bitcoin … con una parte …?” makes the bitcoin itself sound like the party bearing a cost. The question is about the share of fees attributed to bitcoin in small pieces.  
  Proposed fix: ¿Correspondió al bitcoin dividido en piezas pequeñas una parte desproporcionada de las comisiones?
- **F12** (major, segment 66): “Las monedas más pequeñas” does not identify Bitcoin in this standalone question and can be read as referring to ordinary coins or denominations.  
  Proposed fix: ¿Se mueven más a menudo las monedas de bitcoin de menor importe en periodos en que las tasas de comisión son más bajas?
- **F13** (critical, segment 67): “En que las tasas de comisión fueron más bajas” can mean any periods with lower rates. The English specifies the periods with the lowest rates, not merely lower ones.  
  Proposed fix: ¿Se gastan más a menudo las salidas de menos de 0.01 BTC en los periodos de dos semanas con las tasas de comisión más bajas, una vez que se tiene en cuenta la antigüedad de esas salidas?
- **F14** (major, segment 68): “Cambios en las marcas de tiempo” can suggest that timestamps were edited, rather than that the study checked for shifts in recorded times. It also departs from the fixed term “sello de tiempo.”  
  Proposed fix: Reutiliza la tabla de bloques compilada inicialmente para el estudio de las comisiones y la oferta de bloques: los mismos bloques, con los mismos periodos de dificultad de dos semanas, se analizan aquí para detectar una ralentización y desplazamientos en los sellos de tiempo en el reajuste de la dificultad.
- **F15** (major, segment 69): “¿Sigue habiendo un pico?” can be read as asking whether there is a distinct peak. The question is whether the excess number of coins spent is still observable and, if so, when.  
  Proposed fix: Cuando seis bloques tardan más de una hora, ¿se siguen gastando más monedas de lo habitual? Si es así, ¿ocurre al cabo de seis bloques, al cabo de una hora o en ninguno de esos dos momentos?
- **F16** (major, segment 70): “Monedas creadas con importes redondos en dólares” can suggest that the coins were denominated in dollars when created. The comparison is between bitcoin coins whose values at creation were round or nonround when expressed in dollars.  
  Proposed fix: ¿Se gastan antes las monedas de bitcoin cuyo valor en dólares era redondo al crearse que aquellas cuyo valor en dólares no era redondo al crearse?
- **F17** (critical, segment 72): “Un solo precio fijo de las comisiones” can be read as a fixed total fee, not the fixed fee rate used in the model. “Costara más de gastar” also obscures the comparison between the fee cost of spending the coins and the bitcoin they contain.  
  Proposed fix: En un modelo con una sola tasa de comisión fija, la nueva firma que menos espacio ocuparía haría que gastar casi la mitad de las monedas de bitcoin, todas de importe muy pequeño, costara más en comisiones que el importe que contienen.
- **F18** (major, segment 73): “Las monedas” leaves Bitcoin unnamed in a standalone question, and “costarían más de añadir … que lo que contienen” obscures the comparison between the cost of adding the coins to a transaction and the amount they contain.  
  Proposed fix: Con las nuevas firmas, ¿las monedas de bitcoin cuyo costo de inclusión en una transacción superaría el importe que contienen están entre las monedas pequeñas que se gastaron más a menudo que las de la misma antigüedad en el pasado?
- **F19** (critical, segment 75): “Cayeron en cifras redondas … más que” obscures the finding that round values occurred more frequently than nearby values. “Examina” also drops the distinction that the second study tests the question using repeated amounts.  
  Proposed fix: Ese estudio encuentra que los importes individuales inferiores a 10 000 dólares coincidieron con cifras redondas en dólares con más frecuencia que con cifras cercanas. Este estudio pone a prueba algo que un solo importe no puede mostrar: si un importe repetido a una misma dirección conserva su valor en dólares tras una oscilación del precio. Ninguno de los dos resultados confirma el otro.
- **F20** (major, segment 76): “Examinando importes repetidos” describes looking at the amounts but omits that the study uses them in a test.  
  Proposed fix: Este estudio aborda esa cuestión de forma indirecta, mediante una prueba con importes repetidos a una misma dirección.
- **F21** (major, segment 77): “Clases de tamaño en dólares, al cierre diario” can sound as though the transactions are grouped at the end of each day. The daily close is the valuation basis for the dollar ranges.  
  Proposed fix: Usa los mismos rangos de importe en dólares que el estudio de los importes redondos, calculados al precio de cierre diario. Aquí los aplica a transacciones completas para medir qué parte del valor de cada transacción se destina a comisiones.
- **F22** (major, segment 80): “Actividad en la cadena de pequeños importes en dólares” can attach “de pequeños importes” to “cadena” or suggest activity in actual dollars. The question is about on-chain activity involving amounts with a low dollar value.  
  Proposed fix: Cuando los bloques llegan despacio y las comisiones son más altas, ¿hay un año después menos actividad en la cadena con importes de bajo valor en dólares que en ese momento?

## Could not verify

- The rendered map was not supplied, so I could not verify which study questions, summaries, and link labels appear separately from their surrounding text.
