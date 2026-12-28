# Translation review: /es/work-with-us/sample-complex/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-28; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `155fc8c07af81307a2e09caf5cd94a21a164f5a823e20a9343b83b4624a0928c`; 23882 tokens in, 10783 out; about $0.08.

## Verdict

Only after the fixes below. Several passages change what was counted or compared, blur limitations, or make the standalone title and chart descriptions misleading.

## Findings

- **F1** (major, segment 1): «Muestra compleja» makes the sample itself sound complex and leaves out the investigation it illustrates.  
  Proposed fix: Ejemplo de investigación compleja: importes redondos
- **F2** (major, segment 2): «Muestra de investigación compleja» does not say this is a sample report. «Evidencia: estudio propio» omits that the study was published and, when the description stands alone, does not identify whose study it is.  
  Proposed fix: Informe de muestra de una investigación compleja: un cliente pregunta si los importes de Bitcoin coinciden con cifras redondas en dólares. La evidencia procede de un estudio publicado por The Economic Node.
- **F3** (major, segment 5): «Análisis nuevo de la cadena» leaves the data source unexplained at first use. «Vea los tamaños» does not tell readers that the link is about options for commissioning research at different scopes.  
  Proposed fix: El cliente y el encargo son ficticios; no se encargó ni se realizó ningún análisis nuevo de la cadena de bloques de Bitcoin para esta muestra. <a href="/work-with-us/">Vea las opciones según el alcance del trabajo y cómo funciona un encargo</a>.
- **F4** (major, segment 9): «Cliente ilustrativo» does not clearly convey that the client is fictional and serves as an example.  
  Proposed fix: Preparado por The Economic Node para un cliente ficticio · Fecha del informe: 24 de diciembre de 2026
- **F5** (critical, segment 14): «Y mucho más que las cifras redondas en euros, yenes, libras o yuanes» reads as a comparison of raw frequencies. The English compares how much more common round figures were than nearby amounts in each currency.  
  Proposed fix: Entre los importes de Bitcoin inferiores a 10 000 dólares, de 2020 a noviembre de 2026, las cifras redondas en dólares fueron más comunes que los importes cercanos, y esa diferencia fue mucho mayor que la observada para las cifras redondas en euros, yenes, libras o yuanes.
- **F6** (critical, segment 14): «No una prueba de que algo se fijara en dólares» obscures the specific limitation: the pattern is not proof that prices were set in dollars.  
  Proposed fix: Es un patrón en los importes, no una prueba de que se fijaran precios en dólares.
- **F7** (major, segment 14): «El resultado […] repite un estudio anterior» can imply that the earlier study was carried out again. The point is that the result repeats the earlier result, not that the report supplies a new analysis of the chain.  
  Proposed fix: El resultado para los importes de menos de 10 000 dólares reproduce el de un estudio anterior nuestro sobre la misma cadena, así que es una comprobación de coherencia, no evidencia nueva.
- **F8** (critical, segment 17): «Las 11 tablas, gráficos y el archivo de resultados» can be read as 11 tables plus the other files. The 11 is the total across all three file types.  
  Proposed fix: Al volver a ejecutar el código congelado con los recuentos diarios publicados, se reprodujeron, byte por byte, los 11 archivos publicados: las tablas, los gráficos y el archivo de resultados.
- **F9** (critical, segment 18): «A menos de un 1 %» makes the cutoff strictly exclusive, which «within 1%» does not specify. «Entre un 3 % y un 5 % más allá» can also be read as referring only to amounts above the round figure, rather than to distance from it.  
  Proposed fix: Para importes de menos de 10 000 dólares, por cada 100 importes elegibles hubo unos 2.72 más dentro de un margen del 1 % respecto de una cifra redonda en dólares de los que cabría esperar a partir de los importes situados a una distancia de entre el 3 % y el 5 % de esa cifra (intervalo del 95 %: 2.57 a 2.88).
- **F10** (major, segment 18): «Las celdas que pueden leerse» sounds like a question of whether table cells are legible. The limitation is whether their results can be interpreted.  
  Proposed fix: La misma medida aplicada al euro, el yen, la libra y el yuan mostró poco o nada. En la comparación con tipos de cambio inventados, entre los resultados que podían interpretarse, solo destacó el del euro de 2023 a noviembre de 2026, por un margen pequeño.
- **F11** (major, segment 20): In standalone alt text, «Exceso del dólar» can mean a surplus of dollars. It does not tell readers that the chart compares the observed and expected counts of Bitcoin transaction outputs near round dollar figures.  
  Proposed fix: Salidas de transacciones de Bitcoin cercanas a cifras redondas en dólares por encima del recuento esperado, por tramo de importe, de 2020 a noviembre de 2026. El exceso se expresa como porcentaje de las salidas que cumplían los criterios del estudio. Menos de 3000 dólares: 2.81. De 3000 a 10 000 dólares: 1.06. De 10 000 a 30 000 dólares: 1.18, fuera del alcance acordado. 30 000 dólares o más: 0.04. Para todos los importes de menos de 10 000 dólares, el exceso es de 2.72, con un intervalo de 2.57 a 2.88.
- **F12** (major, segment 27): «Exceso del dólar» and «total de menos de 10 000 dólares» do not identify the measured quantity when the caption travels on its own. Readers could take both to refer to sums of money.  
  Proposed fix: Por tramo de importe, el gráfico muestra cuánto supera el recuento de salidas de Bitcoin cercanas a cifras redondas en dólares al recuento esperado, como porcentaje de las salidas elegibles (cero significa que no hay patrón). La franja sombreada muestra el intervalo del 95 % para el exceso calculado con todos los importes de menos de 10 000 dólares. El informe no presenta intervalos para los tramos individuales, así que estos se muestran solo como estimaciones. Casi todo el exceso corresponde a importes de menos de 3000 dólares.
- **F13** (major, segment 32): The bracketed translation of the cited title, «¿Coinciden los importes de Bitcoin con cifras redondas en dólares?», drops the concrete example «like $50?»  
  Proposed fix: “Do Bitcoin amounts match round dollar figures, like $50?” [¿Coinciden los importes de Bitcoin con cifras redondas en dólares, como 50 dólares?]
- **F14** (critical, segment 34): «Más allá» can suggest bands only above the round amount, and «menos el número […] dividido» can be read as dividing only the expected count. «A menos de un 1 %» also makes the cutoff strictly exclusive.  
  Proposed fix: <strong>Métrica.</strong> Proporción en exceso, en puntos porcentuales: se cuentan las salidas cuyo importe, al precio de cierre del día, está dentro de un margen del 1 % respecto de un importe redondo (1, 2, 2.5 o 5 veces una potencia de diez). Se resta el recuento previsto a partir de las bandas situadas a una distancia de entre el 3 % y el 5 %, y se divide la diferencia entre el total de salidas elegibles. Se presenta para importes de menos de 10 000 dólares y por tramo de importe.
- **F15** (major, segment 44): «P006 (“¿A qué divisas se redondean los importes de Bitcoin?”)» replaces the cited protocol's English title, making it harder to match the citation to the named document.  
  Proposed fix: El protocolo del estudio, denominado P006 («Which currencies do Bitcoin amounts round to?» [¿A qué divisas se redondean los importes de Bitcoin?]), se escribió el 10 de diciembre de 2026.
- **F16** (major, segment 47): «Llamarse firma» reads as a reference to a signature on a document, especially in this protocol section. It is a label for a result that qualifies as evidence of a currency's own pattern.  
  Proposed fix: 16 tipos de cambio inventados por divisa para la comparación y un umbral mínimo de 0.1 puntos para que un resultado secundario pueda considerarse una señal propia de la divisa;
- **F17** (critical, segment 62): «Cierre diario del dólar estadounidense de Bitview» makes the closing quote sound like the price of the dollar itself. The input is Bitcoin's daily closing price in US dollars.  
  Proposed fix: Precio diario de cierre de Bitcoin en dólares estadounidenses, de Bitview, y tipos de cambio de referencia del BCE para el euro. Se mantiene el último tipo de cambio disponible durante los fines de semana y festivos.
- **F18** (critical, segment 64): «A menos de un 1 %» states a strict boundary where the English describes a band within 1%.  
  Proposed fix: Banda cercana dentro de un margen del 1 % respecto de un importe redondo y bandas de fondo del 3 % al 5 % a cada lado, ambas simétricas en términos logarítmicos.
- **F19** (critical, segment 66): «A menos de un 5 %» changes the stated exclusion boundary to a strict cutoff.  
  Proposed fix: Se apartan de los recuentos las salidas cuyo importe está dentro de un margen del 5 % respecto de un importe redondo en dólares o es múltiplo de 0.001 BTC. Se excluyen las zonas correspondientes de las bandas de fondo. Para el dólar se usan todas las salidas elegibles.
- **F20** (critical, segment 70): «Los intercambios» reads as acts of exchange. The English says the study did not separate out exchange platforms, a type of entity.  
  Proposed fix: El estudio no separó las plataformas de intercambio, los servicios de pago ni los pagos por lotes.
- **F21** (major, segment 86): «Dólar menos las otras cuatro divisas» names currencies as the quantities being subtracted, rather than the excess estimates whose signed sum is subtracted in H2.  
  Proposed fix: H2: exceso de cifras redondas en dólares menos la suma con signo de los excesos de las otras cuatro divisas, para importes de menos de 10 000 dólares
- **F22** (major, segment 89): «Dólar por debajo de 3000 dólares menos 30 000 dólares o más» reads like subtraction of dollar amounts, not a comparison of the same excess measure in two size ranges.  
  Proposed fix: H3: exceso de cifras redondas en dólares para importes de menos de 3000 dólares menos el exceso para importes de 30 000 dólares o más
- **F23** (critical, segment 93): «La diferencia del dólar entre lo cercano y lo esperado» drops the fact that 55.4 million and about 1.7 million are differences in counts, not dollar amounts.  
  Proposed fix: Para el dólar, la diferencia entre el número de salidas con importes cercanos a una cifra redonda y el número esperado es de 55.4 millones en el tramo más pequeño y de unos 1.7 millones en los otros tres juntos.
- **F24** (major, segment 94): «No es un solo año» sounds like a statement about the length of the study, rather than a finding that the pattern is not confined to one year.  
  Proposed fix: <strong>El patrón no se limita a un solo año.</strong>
- **F25** (major, segment 97): «Una celda secundaria cuenta como firma» obscures that the classification applies to the statistical result, not the table cell or a document signature. The comparison is with the placebo estimates, not with the exchange rates themselves.  
  Proposed fix: El resultado de una celda secundaria solo cuenta como señal propia de la divisa si su intervalo está por encima de cero y su estimación supera las estimaciones de los 16 placebos y es de al menos 0.1 puntos.
- **F26** (major, segment 111): «Firma» does not clearly identify the result category defined by the placebo comparison.  
  Proposed fix: señal propia de la divisa
- **F27** (major, segment 136): «Sin corrección entre ellas» does not clearly convey that these descriptive results were not corrected jointly for multiple comparisons.  
  Proposed fix: El estudio presenta estos resultados como descriptivos, sin aplicar una corrección conjunta por comparaciones múltiples.
- **F28** (critical, segment 137): «3 de sus 16 placebos son igual de grandes» says that three placebo estimates tie the yuan estimate exactly. The comparison counts placebo estimates at least as large.  
  Proposed fix: El intervalo del yuan está por encima de cero, pero 3 de sus 16 placebos dieron estimaciones iguales o superiores a la del yuan, por lo que el resultado se interpreta como «no se detectó ningún patrón propio».
- **F29** (critical, segment 138): «Solo en días laborables» can exclude weekday holidays. The check uses days from Monday through Friday, not a business-day calendar.  
  Proposed fix: Al incluir solo los días de lunes a viernes (1804 días), H1 es 2.54, H2 es 2.31 y H3 es 2.58 puntos; las tres pruebas se siguen superando.
- **F30** (critical, segment 138): In «compatible con que el pequeño exceso […] procede», the indicative «procede» can make the proposed source sound established. The study only says the result is consistent with that explanation.  
  Proposed fix: El estudio interpreta este resultado como compatible con la hipótesis de que el pequeño exceso en importes grandes se debe a importes redondos en bitcoin, y señala que excluir días enteros no zanja la cuestión.
- **F31** (critical, segment 145): Both uses of «días laborables» can imply that weekday holidays were excluded. The deviation and the follow-up check concern weekends only.  
  Proposed fix: El protocolo excluía los fines de semana, pero la ejecución usó los 2526 días; en la sección 4 se presenta una comprobación que incluye solo los días de lunes a viernes. […] Las tres pruebas se siguen superando tanto al incluir solo los días de lunes a viernes como al usar bloques de meses consecutivos.
- **F32** (major, segment 147): «Convierte facturas en dólares» can mean the service converts invoices into dollars. The invoices are already denominated in dollars.  
  Proposed fix: La unidad puede venir determinada por una persona, por la configuración predeterminada de un monedero o por un servicio de pago que convierte importes de facturas denominadas en dólares.
- **F33** (critical, segment 148): «En qué piensa nadie» asks what people think about, not what currency they think in. «Dónde vive nadie» also fails to express the neutral reference to where any person lives.  
  Proposed fix: Dónde vive una persona, en qué moneda piensa o en qué moneda se fijaron los precios de los bienes.
- **F34** (major, segment 150): «En qué se fijaron los importes» is unclear about what the evidence cannot tell. The limitation concerns the currency or unit in which those amounts were set.  
  Proposed fix: En qué moneda o unidad se fijaron los importes por encima de 30 000 dólares. La ausencia casi total de un patrón de cifras redondas en dólares en ese tramo no permite saberlo.
- **F35** (critical, segment 151): «Dentro de un intercambio» refers to an exchange event rather than a trading platform. «La actividad allí» also broadens the claim from internal trading to all activity at the platform.  
  Proposed fix: Nada de lo que ocurre dentro de una plataforma de intercambio. Las operaciones de compraventa dentro de la plataforma no se registran en la cadena y no dejan rastro aquí.
- **F36** (major, segment 154): «Servicios de pago que convierten facturas en dólares» can reverse the conversion direction: the invoices start out denominated in dollars.  
  Proposed fix: y qué parte del patrón procede de servicios de pago que convierten importes de facturas denominadas en dólares

## Could not verify

- Whether the bracketed title in segment 32 matches the study's published Spanish title; that page was not supplied.
- Whether «outputs» in segment 142 is the literal folder name or a description; the package's directory listing was not supplied.
