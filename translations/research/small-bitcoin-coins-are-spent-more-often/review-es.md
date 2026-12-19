# Translation review: /es/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `b6ae7acc8da2f03e5fea9ed9b814497267e42c3cf0da6689e6cb86d9309c984c`; 38259 tokens in, 8570 out; about $0.08.

## Verdict

Solo después de aplicar las correcciones indicadas. Los cambios necesarios afectan al alcance del titular y del resumen, a la referencia de una cifra en el historial de errores, a la descripción del cambio de método y a una limitación sobre el tiempo de tenencia.

## Findings

- **F1** (major, segment 1): «El bitcoin, menos» deja implícito «overall». El contraste es entre las monedas pequeñas y el conjunto del bitcoin, no entre las monedas pequeñas y las demás.  
  Proposed fix: Las monedas pequeñas de bitcoin se mueven más; el bitcoin en conjunto, menos
- **F2** (critical, segment 2): «Se gasta menos bitcoin; cuánto es por edad, sin resolver» no explicita el alcance de «as a whole» y convierte «just older coins» en un efecto genérico de la edad. Lo que no se ha determinado es qué parte de la disminución se debe únicamente a que las monedas han envejecido.  
  Proposed fix: Las monedas de bitcoin de menos de 0.01 BTC se gastan más a menudo que las monedas de la misma edad en 2013-16. El bitcoin en conjunto se gasta menos; no se ha determinado qué parte de esa disminución se debe solo a que las monedas han envejecido.
- **F3** (major, segment 56): En «3–12 m», «m» no identifica inequívocamente los meses en español. Es la unidad que define el grupo de edad.  
  Proposed fix: 3–12 meses 23 %
- **F4** (major, segment 57): En «menos de 3 m», «m» no identifica inequívocamente los meses en español. Es la unidad que define el grupo de edad.  
  Proposed fix: Menos de 3 meses 15 %
- **F5** (critical, segment 100): En «352 633 bitcoin que ya no existían, más que todo el bitcoin jamás creado», la comparación parece referirse a los 352 633 bitcoin. Según la explicación técnica del mismo error, eran los totales desde 2010, al incluir esa cantidad, los que superaban la emisión acumulada.  
  Proposed fix: Las monedas ya gastadas en 2009 nunca se habían restado de los totales iniciales. Por eso, todos los totales desde 2010 incluían 352 633 bitcoin que ya no existían y superaban la cantidad total de bitcoin creada hasta entonces.
- **F6** (major, segment 105): «En torno al 2 % […] y el 22 %» limita la aproximación a la primera cifra. El «about» del inglés puede abarcar ambas tasas, y el segmento 102 dice expresamente que el 22 % también es aproximado.  
  Proposed fix: Monedas de cuatro a ocho años: se gastó en torno al 2 % de su valor al año en 2013–16 y en torno al 22 % al año en 2022–25.
- **F7** (major, segment 113): «En torno al 2 % […] y el 22 %» limita la aproximación a la primera cifra. El «about» del inglés puede abarcar ambas tasas, y el segmento 102 dice expresamente que el 22 % también es aproximado.  
  Proposed fix: Monedas de cuatro a ocho años: se gastó en torno al 2 % de su valor al año en 2013–16 y en torno al 22 % al año en 2022–25.
- **F8** (major, segment 114): En «menos de 3 m», «m» no identifica inequívocamente los meses en español. Es la unidad que define el grupo de edad.  
  Proposed fix: Menos de 3 meses
- **F9** (major, segment 115): En «3–12 m», «m» no identifica inequívocamente los meses en español. Es la unidad que define el grupo de edad.  
  Proposed fix: 3–12 meses
- **F10** (critical, segment 193): «Fechar las salidas […] en lugar de exactamente en los inicios de trimestre» da a entender que el método corregido asigna a las salidas la fecha de inicio del trimestre. El inglés es ambiguo en esta frase, pero los segmentos 178 y 274 aclaran que 0.74 corresponde a la aproximación por intervalo y 0.54 al cálculo con los datos corregidos de inicio de trimestre.  
  Proposed fix: Al sustituir el fechado de las salidas al inicio de su intervalo de 1000 bloques por el cálculo con los datos exactos del stock al inicio de cada trimestre, la proporción atribuible al envejecimiento pasó de 0.74 (respaldada) a 0.54 (sin resolver): la lectura económica del resultado en valor depende de esta decisión de medición.
- **F11** (critical, segment 317): «El tiempo que una persona la conservó» hace que «la» se refiera a esa moneda concreta. La limitación del inglés se refiere al tiempo que una persona tuvo bitcoin, no al tiempo que existió o conservó una salida determinada.  
  Proposed fix: La edad de una moneda no indica durante cuánto tiempo una persona conservó bitcoin.

## Could not verify

- La presentación final de los gráficos y el contenido de los destinos enlazados no se incluyeron; solo se cotejaron los segmentos, las etiquetas y los textos alternativos suministrados.
