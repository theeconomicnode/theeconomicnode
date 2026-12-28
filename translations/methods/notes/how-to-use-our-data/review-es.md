# Translation review: /es/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `d30e5fc5aaf34d479235a504df18d20219bd64ff7af89ec6ebd340e61d67fc0f`; 16288 tokens in, 3955 out; about $0.07.

## Verdict

Solo después de aplicar las correcciones indicadas. La explicación del cálculo debe distinguir entre sumar las columnas y calcular la proporción, y la traducción debe dejar claro que lo redondo era el importe de las monedas o salidas, no las monedas o salidas en sí.

## Findings

- **F1** (critical, segment 6): «Haga una pequeña suma» indica que, tras sumar las columnas, hay que hacer otra adición. «Do one small sum» se refiere aquí a un cálculo sencillo, que el segmento 13 especifica como una resta seguida de una división.  
  Proposed fix: «En una hoja de cálculo, seleccione las filas de 2025 correspondientes a los importes pequeños, sume por separado los valores de cada una de las tres columnas y haga un cálculo sencillo: obtendrá 3.9 %, la misma cifra que presenta el estudio.»
- **F2** (major, segment 12): «Sume las columnas» puede entenderse como sumar las tres columnas entre sí. Para el cálculo siguiente se necesita un total por separado para cada columna.  
  Proposed fix: «Sume por separado los valores de cada columna: <code>n</code>, <code>usd_near</code> y <code>usd_bg</code>.»
- **F3** (major, segment 13): «Monedas […] que eran redondas en dólares» atribuye a las monedas una propiedad de su importe expresado en dólares.  
  Proposed fix: «Debería obtener 3.9 %: la proporción de estas monedas (piezas separadas de bitcoin) cuyo importe era redondo en dólares, una vez descontadas las coincidencias debidas al azar. Esa es la cifra del estudio.»
- **F4** (major, segment 25): «10 000 sats» es la primera aparición de «sats» en la página, pero no se explica qué unidad representa.  
  Proposed fix: Antes de la primera mención de «10 000 sats», añada: «Un sat es la cienmillonésima parte de un bitcoin.»
- **F5** (major, segment 26): «El redondeo en dólares se ajusta» sugiere que se ajusta una operación de redondeo aplicada a los importes. Lo que se corrige por azar es la proporción observada de importes cercanos a una cifra redonda.  
  Proposed fix: «Al calcular la proporción de importes cercanos a una cifra redonda en dólares, se descuentan las coincidencias debidas al azar: la proporción neta es <code>(usd_near − usd_bg / 2) / n</code>, porque algunos importes caen cerca de una cifra redonda en dólares por casualidad.»
- **F6** (major, segment 29): «Eran redondas en dólares» y «eran múltiplos» aplican esas propiedades a las salidas, cuando corresponden a sus importes. Los porcentajes siguen siendo proporciones del recuento de salidas.  
  Proposed fix: «El primer hallazgo del estudio dice: “Entre las salidas pequeñas (menos de 100 dólares) de transacciones simples en 2025, el 3.9 % tenía un importe redondo en dólares (descontadas las coincidencias debidas al azar) y el 2.0 % tenía un importe múltiplo de 10 000 sats”. Otro hallazgo añade que el importe del 5.6 % de esas salidas era múltiplo de 1000 sats. Cada uno de los ejemplos siguientes reproduce las tres cifras.»
- **F7** (major, segment 41): «Transacciones por lotes» puede entenderse como varias transacciones procesadas juntas. Aquí se compara la categoría de transacciones cuya estructura corresponde a pagos por lotes.  
  Proposed fix: «Cambie <code>shape</code> a <code>batch</code> para ver en qué se diferencian las transacciones de la categoría de pagos por lotes».
- **F8** (major, segment 44): «A partir de ella» puede remitir a la sección citada, en vez de indicar que las limitaciones se aplican a todo lo que se haga con los datos.  
  Proposed fix: «Cada limitación de la sección «Lo que no muestra» del estudio se aplica a todo lo que usted elabore con esos datos.»

## Could not verify

- No se proporcionó el encabezado de la sección en la versión española del estudio, por lo que no pude comprobar si «Lo que no muestra» coincide literalmente con él.
- Los bloques de código de los ejemplos no se incluyeron entre los segmentos; solo pude revisar el código en línea proporcionado.
