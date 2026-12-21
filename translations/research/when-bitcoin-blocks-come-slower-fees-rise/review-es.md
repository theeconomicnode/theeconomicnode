# Translation review: /es/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `3fef80e4c354fa6871184aed8109d973a3701dd5e994ef6fbb3c296c84ad1aaa`; 38517 tokens in, 9397 out; about $0.09.

## Verdict

Solo después de las correcciones indicadas. La descripción independiente no identifica bien qué quedó sin resolver, algunos textos de los gráficos se prestan a interpretar mal lo medido y dos pasajes confunden la falta del dato de rendimiento del precio con un rendimiento nulo.

## Findings

- **F1** (critical, segment 2): «Ocupación y pools: sin resolver» omite la concentración de la minería y no dice qué papel de la ocupación y la concentración quedó sin resolver. Además, «bajaron con más, sobre todo las baratas» no deja claro que los mayores cambios se observaron en las tasas más bajas.  
  Proposed fix: Entre 2016 y 2024, las tasas de comisión de Bitcoin subieron cuando los bloques llegaron con menor frecuencia y bajaron cuando llegaron con mayor frecuencia. Las tasas más bajas fueron las que más cambiaron. Quedó sin resolver si la ocupación de los bloques o la concentración de la minería en unos pocos grupos modificaban esa relación.
- **F2** (major, segment 18): «Distinguir la competencia ordinaria de unos mineros que retienen espacio» contrapone un mecanismo a unas personas y da a entender que ya se observó a mineros reteniendo espacio. El original contrapone dos posibles explicaciones.  
  Proposed fix: A continuación: una posible razón por la que más subieron las tasas más bajas y por qué los datos todavía no permiten distinguir la competencia ordinaria de una posible restricción de espacio por parte de los mineros.
- **F3** (major, segment 26): «Cada una con su intervalo del 95 %» remite a la tasa de comisión, pero los intervalos corresponden a los aumentos estimados, no a los niveles de las tasas.  
  Proposed fix: Oferta de bloques de Bitcoin y tasas de comisión: gráfico de barras que muestra cuánto más altas fueron las tasas de comisión en periodos de dos semanas con un 10 % menos de bloques al día, de 2016 a 2024, con un intervalo del 95 % para cada aumento estimado: tasas más bajas +79 % (46 % a 104 %), tasa típica +36 % (21 % a 46 %), tasas más altas +16 % (8 % a 24 %).
- **F4** (major, segment 31): «Cada una con su intervalo del 95 %» remite a la tasa de comisión, pero los intervalos corresponden a los aumentos estimados, no a los niveles de las tasas.  
  Proposed fix: Oferta de bloques de Bitcoin y tasas de comisión: gráfico de barras que muestra cuánto más altas fueron las tasas de comisión en periodos de dos semanas con un 10 % menos de bloques al día, de 2016 a 2024, con un intervalo del 95 % para cada aumento estimado: tasas más bajas +79 % (46 % a 104 %), tasa típica +36 % (21 % a 46 %), tasas más altas +16 % (8 % a 24 %).
- **F5** (major, segment 52): Leído por sí solo, «Con bloques de Bitcoin más lentos» puede sugerir que cada bloque tardaba más en procesarse. El original se refiere a la frecuencia con que llegaban los bloques y presenta un hallazgo pasado, no una regla general.  
  Proposed fix: Cuando los bloques de Bitcoin llegaron con menor frecuencia, las comisiones fueron más altas
- **F6** (major, segment 107): «Sats por byte virtual» deja sin explicar la unidad monetaria en su primera aparición. La definición de sat que exige el glosario no aparece hasta el segmento 210.  
  Proposed fix: La comisión que ofrece una transacción por cada unidad de espacio de bloque que usa, en sats por byte virtual (un sat es la cienmillonésima parte de un bitcoin). Una transacción más grande paga más en total con la misma tasa de comisión.
- **F7** (major, segment 131): «Excluyendo la coinbase» usa el término por primera vez sin explicar que se excluye una transacción. La explicación no aparece hasta el segmento 203.  
  Proposed fix: percentiles de la tasa de comisión de getblockstats, que Bitcoin Core calcula sobre el peso del bloque tras excluir la transacción coinbase (la primera transacción del bloque); peso del bloque; etiqueta de la coinbase
- **F8** (major, segment 142): «La agrupación de varios pagos en una sola transacción» explica el mecanismo, pero sustituye «pagos por lotes», el término obligatorio del glosario para «batching».  
  Proposed fix: los pagos por lotes de las plataformas de intercambio (varios pagos en una sola transacción) y la demanda de servicios
- **F9** (major, segment 146): En «lo que muestra la cadena», la primera mención de «cadena» no identifica el registro del que salen las observaciones. El glosario exige explicarlo en la primera aparición.  
  Proposed fix: una observación cuenta lo que muestra la cadena de bloques de Bitcoin
- **F10** (critical, segment 197): «Pares sin rendimiento del precio» puede leerse como pares cuyo rendimiento fue cero. El criterio del original es que falte el dato, no que su valor sea cero.  
  Proposed fix: Se descartan los pares para los que falta el dato del rendimiento del precio o cuyo percentil de la tasa de comisión es igual a cero.
- **F11** (major, segment 203): «Que crea las monedas nuevas del bloque» añade una afirmación que no está en el original y emplea «monedas» como si lo que se emitiera fuera un conjunto de piezas separadas. Aquí el original solo identifica la transacción de la que procede la etiqueta.  
  Proposed fix: La etiqueta del pool de minería sale del texto que un pool escribe en la primera transacción del bloque (la transacción coinbase).
- **F12** (critical, segment 204): «Pares sin rendimiento del precio» vuelve a dejar abierta la lectura de que se excluyeron los rendimientos nulos. El original excluye los pares para los que falta ese dato.  
  Proposed fix: pares para los que falta el dato del rendimiento del precio o cuyo percentil de la tasa de comisión es igual a cero.
- **F13** (major, segment 212): «Se desvió de un periodo de dos semanas al siguiente» deja sin identificar de qué se desvió el ritmo. Como título independiente, no comunica con claridad que el ritmo varió entre periodos.  
  Proposed fix: El ritmo de producción de bloques de Bitcoin varió de un periodo de dos semanas al siguiente
- **F14** (major, segment 235): «Límite inferior y límite superior de concentración», junto a «intervalos del 95 %», puede hacer que se confundan los dos escenarios de asignación con los extremos de un intervalo. «Ningún intervalo resuelve su pregunta» tampoco identifica la pregunta en este texto alternativo.  
  Proposed fix: Oferta de bloques de Bitcoin y tasas de comisión: gráfico de puntos con intervalos del 95 % y una zona sombreada de -25 % a +25 %. Muestra cuánto cambió la respuesta de las comisiones respecto a su respuesta habitual con bloques más llenos y bajo dos escenarios de concentración de la minería (inferior y superior). Los intervalos no permiten zanjar ninguna de las dos preguntas.
- **F15** (major, segment 241): «Límite inferior y límite superior de concentración», junto a «intervalos del 95 %», puede hacer que se confundan los dos escenarios de asignación con los extremos de un intervalo. «Ningún intervalo resuelve su pregunta» tampoco identifica la pregunta en este texto alternativo.  
  Proposed fix: Oferta de bloques de Bitcoin y tasas de comisión: gráfico de puntos con intervalos del 95 % y una zona sombreada de -25 % a +25 %. Muestra cuánto cambió la respuesta de las comisiones respecto a su respuesta habitual con bloques más llenos y bajo dos escenarios de concentración de la minería (inferior y superior). Los intervalos no permiten zanjar ninguna de las dos preguntas.
- **F16** (critical, segment 254): «Concentración (baja)» presenta el intervalo de la fila como resultado de periodos con baja concentración observada. La fila corresponde al escenario de asignación del límite inferior.  
  Proposed fix: Concentración (escenario del límite inferior)
- **F17** (critical, segment 256): «Concentración (alta)» presenta el intervalo de la fila como resultado de periodos con alta concentración observada. La fila corresponde al escenario de asignación del límite superior.  
  Proposed fix: Concentración (escenario del límite superior)
- **F18** (major, segment 264): «Bloques más lentos» puede referirse al tiempo de procesamiento de cada bloque. La nota describe un ritmo de llegada menor, es decir, menos bloques al día.  
  Proposed fix: Cambiar el encabezado a «<b>Menos bloques al día, comisiones más altas.</b>» y «los bloques más lentos fueron acompañados de comisiones más altas» a «cuando llegaron menos bloques al día, las comisiones fueron más altas».

## Could not verify

- En el segmento 167, el inglés «both are opposite or no material interaction» no aclara si los dos escenarios deben caer en la misma clase o si basta con que cada uno caiga en cualquiera de esas dos clases. La traducción adopta esta segunda lectura; habría que cotejarla con el protocolo P020.
