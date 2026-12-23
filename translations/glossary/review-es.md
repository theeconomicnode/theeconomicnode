# Translation review: /es/glossary/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `184b6f01c0037c0d88912be29eed73164f586392be5f4e2fab34195e9a68bbc9`; 32588 tokens in, 9308 out; about $0.16.

## Verdict

Solo después de aplicar las correcciones indicadas. En cinco referencias, la traducción del título omite el período al que corresponde el hallazgo. También hay fórmulas cuyo código se modificó y términos que pueden hacer que el lector confunda los movimientos de bitcoin con pagos.

## Findings

- **F1** (major, segment 2): En «cómo citar cada una», el femenino remite solo a las medidas, aunque también se puede citar la definición de cada término. Además, «las palabras clave» puede leerse como una referencia a palabras de búsqueda.  
  Proposed fix: Qué significan, en lenguaje sencillo, las medidas y los términos principales que usamos en nuestros estudios de Bitcoin; cómo calculamos exactamente cada medida, cuáles son sus límites y cómo citar cada definición.
- **F2** (major, segment 8): La primera aparición de «Gasto» no aclara que esta categoría trata de movimientos de bitcoin, no necesariamente de pagos.  
  Proposed fix: Sustituir solo el texto visible «Gasto» por «Gasto (movimientos de bitcoin)».
- **F3** (major, segment 9): «Ir a una letra» lleva a un índice que conserva las iniciales inglesas. Por ejemplo, «Comisión» está bajo F, no bajo C. En español no queda claro qué inicial debe buscar el lector.  
  Proposed fix: Ir a la inicial del término en inglés
- **F4** (major, segment 17): «Valores coherentes con los datos» no usa la expresión estadística fijada por el glosario para indicar compatibilidad con los datos, sin afirmar que estos respalden cada valor del intervalo.  
  Proposed fix: valores compatibles con los datos
- **F5** (major, segment 28): «Monedas de bitcoin» no explica en su primera aparición que cada moneda es una pieza separada de bitcoin, no un bitcoin entero. «Se gasta menos» también puede leerse como que se paga menos.  
  Proposed fix: Una forma de comparar el gasto entre años en condiciones equivalentes. Aquí, una moneda es una pieza separada de bitcoin de cualquier importe, y gastarla significa moverla, no necesariamente efectuar un pago. La medida mantiene fijas las proporciones de monedas más antiguas y más recientes para que una mayor proporción de monedas antiguas no dé la impresión de que se gasta menos.
- **F6** (major, segment 76): «Exchange» deja sin explicar que el rango procede de una sola plataforma de compraventa, una condición necesaria para entender dónde podría pasar inadvertido un movimiento del precio.  
  Proposed fix: Usa el rango de precios de una sola plataforma de compraventa. Un día tranquilo puede ocultar un movimiento importante del precio en otra plataforma.
- **F7** (major, segment 81): El encabezado «Cambio» no incluye la glosa obligatoria en el primer uso y puede entenderse como una variación o un cambio de divisa, no como la parte devuelta al remitente.  
  Proposed fix: Cambiar solo el encabezado visible a «Cambio (vuelto)».
- **F8** (major, segment 82): «Enlace a Cambio» conserva la ambigüedad del encabezado cuando el enlace se lee por separado.  
  Proposed fix: Enlace a «Cambio (vuelto)»
- **F9** (critical, segment 90): «En ese período» omite el intervalo 2014–25 en la versión española del título citado y obliga a consultar el inglés para saber a qué años corresponde el hallazgo.  
  Proposed fix: Mantener el enlace y sustituir solo el texto entre corchetes por «[En 2014–25, las monedas de bitcoin de mayor importe se gastaron con más frecuencia, pero la diferencia fue menor en los años más recientes]».
- **F10** (major, segment 93): «Moneda (salida)» no identifica bitcoin en el encabezado. Leído por separado, «moneda» puede referirse a una divisa.  
  Proposed fix: Cambiar solo el encabezado visible a «Moneda de bitcoin (salida)».
- **F11** (major, segment 94): «Enlace a Moneda (salida)» no identifica bitcoin ni refleja el encabezado corregido.  
  Proposed fix: Enlace a «Moneda de bitcoin (salida)»
- **F12** (major, segment 98): «Menos de 1000 sats» introduce por primera vez la unidad sin definirla, por lo que el lector puede no entender el umbral de exclusión.  
  Proposed fix: Las monedas de menos de 1000 sats quedan fuera de nuestros estudios. Un sat es una cienmillonésima parte de un bitcoin.
- **F13** (major, segment 105): «Clase de tamaño de la moneda (dólares)» no identifica bitcoin y puede entenderse como una clasificación de monedas físicas, no de piezas de bitcoin según su importe en dólares.  
  Proposed fix: Cambiar solo el encabezado visible a «Categoría de monedas de bitcoin por importe en dólares».
- **F14** (major, segment 106): «Enlace a Clase de tamaño de la moneda (dólares)» conserva la ambigüedad sobre qué se clasifica y con qué criterio.  
  Proposed fix: Enlace a «Categoría de monedas de bitcoin por importe en dólares»
- **F15** (major, segment 112): Se modificó el código de la fórmula: «100 000 000» y «10 000» sustituyen a los literales originales. En el código no se debe adaptar la agrupación de miles.  
  Proposed fix: <code class="f">value_sats × close_usd ÷ 100,000,000, classed &lt;100, 100–10,000, &gt;10,000</code>
- **F16** (major, segment 119): «Rotación por número, por banda de tamaño» no dice qué se cuenta. La distinción con la rotación por valor depende de que aquí se cuenten monedas, no cantidades de bitcoin.  
  Proposed fix: Cambiar solo el encabezado visible a «Rotación por recuento de monedas de bitcoin, por rango de importes».
- **F17** (major, segment 120): «Enlace a Rotación por número, por banda de tamaño» deja sin identificar qué se cuenta.  
  Proposed fix: Enlace a «Rotación por recuento de monedas de bitcoin, por rango de importes»
- **F18** (major, segment 128): «Polvo (dust)» deja sin identificar que se trata de importes ínfimos de bitcoin; «spam», sin indicar que se trata de transacciones, puede entenderse como correo no deseado.  
  Proposed fix: Las oleadas de monedas de importe ínfimo (dust) y de transacciones de spam alteran esta medida.
- **F19** (critical, segment 130): «En ese período» omite el intervalo 2014–25 del título citado en español.  
  Proposed fix: Mantener el enlace y sustituir solo el texto entre corchetes por «[En 2014–25, las monedas de bitcoin de mayor importe se gastaron con más frecuencia, pero la diferencia fue menor en los años más recientes]».
- **F20** (major, segment 181): En «Si distintos mineros hicieran cosas opuestas, se cancelarían entre sí», el sujeto aparente de «se cancelarían» son los mineros. La limitación es que sus efectos se compensarían en la medida de toda la red.  
  Proposed fix: La medida abarca toda la red. Si distintos mineros hicieran cosas opuestas, sus efectos se compensarían entre sí.
- **F21** (major, segment 201): «Edad media de las monedas al gastarse» no identifica bitcoin y, como encabezado, puede entenderse como la edad de monedas físicas cuando se usan en compras.  
  Proposed fix: Cambiar solo el encabezado visible a «Edad media de las monedas de bitcoin al gastarse».
- **F22** (major, segment 202): «Enlace a Edad media de las monedas al gastarse» no identifica qué monedas se miden.  
  Proposed fix: Enlace a «Edad media de las monedas de bitcoin al gastarse»
- **F23** (critical, segment 212): «En ese período» omite el intervalo 2014–25 del título citado en español.  
  Proposed fix: Mantener el enlace y sustituir solo el texto entre corchetes por «[En 2014–25, las monedas de bitcoin de mayor importe se gastaron con más frecuencia, pero la diferencia fue menor en los años más recientes]».
- **F24** (major, segment 220): «Las horas escritas en ellos, sumados entre todos los mineros» puede hacer pensar que se suman las horas registradas. El inglés dice que ambas mediciones se hacen para el conjunto de los mineros.  
  Proposed fix: Nuestros estudios sobre minería miden, para el conjunto de los mineros, el ritmo al que se añaden los bloques y las horas registradas en ellos.
- **F25** (major, segment 235): «1000» sustituye a «1,000» dentro de un fragmento de código que debe conservarse intacto.  
  Proposed fix: <code class="f">count(amount mod 1,000 sats = 0) ÷ counted outputs</code>
- **F26** (major, segment 237): «El escalón de 10 000 sats» puede leerse como un umbral mínimo. La comparación es con el criterio de que el importe sea un múltiplo de 10 000 sats.  
  Proposed fix: Más monedas cumplen este criterio por azar que el de los múltiplos de 10 000 sats. No se aplica ninguna corrección por azar.
- **F27** (major, segment 249): «10 000» sustituye a «10,000» dentro de un fragmento de código que debe conservarse intacto.  
  Proposed fix: <code class="f">count(amount mod 10,000 sats = 0) ÷ counted outputs</code>
- **F28** (major, segment 256): «Redondo en dólares (neto de azar)» no deja claro qué es redondo ni qué se descuenta. El ajuste resta la proporción esperada por azar.  
  Proposed fix: Cambiar solo el encabezado visible a «Importes redondos en dólares (descontando la proporción esperada por azar)».
- **F29** (major, segment 257): «Enlace a Redondo en dólares (neto de azar)» conserva la ambigüedad sobre qué mide la entrada.  
  Proposed fix: Enlace a «Importes redondos en dólares (descontando la proporción esperada por azar)»
- **F30** (critical, segment 302): «En ese período» omite el intervalo 2014–25 del título citado en español.  
  Proposed fix: Mantener el enlace y sustituir solo el texto entre corchetes por «[En 2014–25, las monedas de bitcoin de mayor importe se gastaron con más frecuencia, pero la diferencia fue menor en los años más recientes]».
- **F31** (major, segment 317): «Por número (monedas existentes)» no expresa con claridad que la tasa cuenta monedas de bitcoin en lugar de ponderarlas por valor.  
  Proposed fix: Cambiar solo el encabezado visible a «Tasa de gasto por recuento (monedas de bitcoin existentes)».
- **F32** (major, segment 318): «Enlace a Tasa de gasto por número (monedas existentes)» no expresa con claridad el criterio de recuento ni identifica bitcoin.  
  Proposed fix: Enlace a «Tasa de gasto por recuento (monedas de bitcoin existentes)»
- **F33** (major, segment 326): «Moneda inicial» no explicita que se trata de las monedas que ya existían al comienzo del trimestre, y «gastos repetidos» puede entenderse como compras o desembolsos repetidos.  
  Proposed fix: Cada moneda solo puede gastarse una vez, así que la tasa se calcula por moneda existente al inicio del trimestre y no es un recuento de movimientos repetidos. Las monedas creadas y gastadas dentro del trimestre quedan fuera.
- **F34** (major, segment 331): «Monedas existentes» deja sin identificar en el encabezado que el valor corresponde a monedas de bitcoin.  
  Proposed fix: Cambiar solo el encabezado visible a «Tasa de gasto por valor (monedas de bitcoin existentes)».
- **F35** (major, segment 332): «Enlace a Tasa de gasto por valor (monedas existentes)» no identifica qué monedas se miden.  
  Proposed fix: Enlace a «Tasa de gasto por valor (monedas de bitcoin existentes)»
- **F36** (major, segment 345): «No resuelto» sustituye a «sin resolver», la etiqueta fija del tipo de resultado que se define en esta entrada.  
  Proposed fix: Cambiar solo el encabezado visible a «Respaldado, sin resolver y descartado».
- **F37** (major, segment 346): «Enlace a Respaldado, no resuelto y descartado» no usa la etiqueta fija del resultado ni coincide con el encabezado corregido.  
  Proposed fix: Enlace a «Respaldado, sin resolver y descartado»
- **F38** (major, segment 350): «Pasó la regla» no expresa con claridad que el resultado cumplió un criterio fijado de antemano. «No resuelto» sustituye a la etiqueta fija «sin resolver».  
  Proposed fix: Respaldado: el resultado cumplió la regla que dejamos por escrito antes de ejecutar la prueba. Sin resolver: el intervalo era demasiado amplio o cruzaba el umbral, así que los datos no permitieron zanjar la cuestión. Descartado: todo el intervalo quedó por debajo del efecto más pequeño que importa.
- **F39** (major, segment 352): «No resuelto» vuelve a sustituir la etiqueta fija en la aclaración que distingue este tipo de resultado de la ausencia de efecto.  
  Proposed fix: «Sin resolver» no equivale a «sin efecto». Significa que no pudimos determinarlo.
- **F40** (major, segment 378): «La banda gastó diez veces sus tenencias promedio» convierte un rango de importes en un agente que gasta. El resultado es una relación entre la cantidad de bitcoin movida y la cantidad media del grupo, no una conducta de la banda.  
  Proposed fix: Se dividen los sats gastados en un año en ese rango de importes entre el saldo diario promedio del rango, en sats. Una rotación de 10 significa que se gastó una cantidad de bitcoin equivalente a diez veces ese saldo promedio. No significa que cada moneda se moviera diez veces.
- **F41** (critical, segment 384): «En ese período» omite el intervalo 2014–25 del título citado en español.  
  Proposed fix: Mantener el enlace y sustituir solo el texto entre corchetes por «[En 2014–25, las monedas de bitcoin de mayor importe se gastaron con más frecuencia, pero la diferencia fue menor en los años más recientes]».

## Could not verify

- Si, al generar la página, los segmentos traducidos de tipo «attr» se aplican a los atributos accesibles correspondientes, que en los fragmentos HTML siguen en inglés.
- Si la versión publicada reorganiza el índice por las iniciales de los términos en español o conserva la agrupación inglesa que figura en los segmentos entregados.
