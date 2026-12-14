# Translation review: /es/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `416b924ab0ef49dd29a9006b52c144395bf9ee4e1d5ff5bdafb66caee8863950`; 34620 tokens in, 8218 out; about $0.08.

## Verdict

Solo después de aplicar las correcciones indicadas y aclarar dos pasajes del original. La descripción no conserva con precisión la limitación sobre el envejecimiento de las monedas, y dos pasajes técnicos cambian el referente de una cifra o el sentido de una comparación entre métodos.

## Findings

- **F1** (critical, segment 2): «Cuánto por su edad» no conserva la pregunta del original: qué parte de la disminución se explica únicamente porque las monedas son más viejas, no cuánto influye su edad en general.  
  Proposed fix: Las monedas pequeñas de bitcoin (de menos de 0.01 BTC) se gastan más a menudo que las de la misma edad en 2013-16. El bitcoin en su conjunto se gasta menos; sigue sin resolverse qué parte de esa disminución se debe únicamente a que las monedas son más viejas.
- **F2** (major, segment 81): «El umbral de la mitad es discontinuo» atribuye la discontinuidad al umbral estadístico. El original describe el trazo de la línea que lo representa.  
  Proposed fix: Una línea discontinua marca el umbral de la mitad.
- **F3** (major, segment 87): «El umbral de la mitad es discontinuo» atribuye la discontinuidad al umbral estadístico. El original describe el trazo de la línea que lo representa.  
  Proposed fix: Una línea discontinua marca el umbral de la mitad.
- **F4** (critical, segment 99): «Incluían 352 633 bitcoin ya gastados y, por tanto, superaban la cantidad total de bitcoin emitida hasta entonces» hace que la comparación recaiga en los totales y añade «hasta entonces». La lectura literal del inglés compara los 352 633 bitcoin con todo el bitcoin creado y dice que esos bitcoin ya no existían.  
  Proposed fix: Según la lectura literal del original: «Las monedas ya gastadas en 2009 nunca se habían restado de los totales iniciales, así que todos los totales desde 2010 incluían 352 633 bitcoin que ya no existían, una cantidad superior a todo el bitcoin que se haya creado jamás».
- **F5** (major, segment 101): «Las monedas de cuatro a ocho años tuvieron gastado» presenta a las monedas como sujeto del gasto. Lo que se midió fue qué proporción del bitcoin contenido en esas monedas se gastó al año.  
  Proposed fix: Del bitcoin contenido en monedas de cuatro a ocho años se gastó en torno al 2 % al año en 2013–16 y en torno al 22 % al año en 2022–25 (estos periodos difieren ligeramente de los que se pusieron a prueba).
- **F6** (critical, segment 104): «En torno al 2 % […] y al 22 %» extiende la aproximación a ambas cifras. En este texto alternativo, el original solo antepone «about» al 2 %.  
  Proposed fix: Monedas de cuatro a ocho años: se gastó en torno al 2 % de su valor al año en 2013–16 y el 22 % al año en 2022–25.
- **F7** (critical, segment 112): «En torno al 2 % […] y al 22 %» extiende la aproximación a ambas cifras. En este texto alternativo, el original solo antepone «about» al 2 %.  
  Proposed fix: Monedas de cuatro a ocho años: se gastó en torno al 2 % de su valor al año en 2013–16 y el 22 % al año en 2022–25.
- **F8** (major, segment 132): «Aferrándose a sus monedas» sugiere apego o resistencia a desprenderse de ellas. «Sitting on their coins» plantea si los tenedores las mantienen sin moverlas, sin atribuirles un motivo.  
  Proposed fix: Empezamos preguntándonos si el hecho de que se mueva menos bitcoin indica que los tenedores mantienen sus monedas sin moverlas.
- **F9** (major, segment 155): «Las monedas grandes de bitcoin se mueven más rápido, pero la brecha se ha reducido» sustituye el título inglés de un estudio propio. El glosario exige conservar el título inglés y añadir la traducción entre corchetes.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins move faster, but the gap has narrowed [Las monedas grandes de bitcoin se mueven más rápido, pero la brecha se ha reducido]</a>
- **F10** (major, segment 159): «Las monedas grandes de bitcoin se mueven más rápido, pero la brecha se ha reducido» sustituye el título inglés del estudio citado en lugar de conservarlo con la traducción entre corchetes.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins move faster, but the gap has narrowed [Las monedas grandes de bitcoin se mueven más rápido, pero la brecha se ha reducido]</a>
- **F11** (major, segment 176): «Comprobación especificada de antemano sobre datos ya explorados» no usa la denominación fija de la clase de resultado, que se distingue expresamente de una confirmación con datos reservados.  
  Proposed fix: Clase: comprobación preespecificada sobre datos ya explorados, no una confirmación con datos reservados.
- **F12** (critical, segment 189): «Pasar de fechar las salidas por el inicio de su intervalo […] a contar exactamente» invierte el sentido literal de «Dating outputs at the start of their 1,000-block bin instead of exactly at quarter starts». El original de este segmento atribuye el paso de 0.74 a 0.54 al uso de la aproximación en lugar del recuento exacto; los segmentos 174 y 270 asocian las cifras con los métodos en el orden contrario.  
  Proposed fix: Si se mantiene el sentido literal de este segmento: «Fechar las salidas al inicio de su intervalo de 1000 bloques, en vez de determinar con exactitud cuáles existían al inicio de cada trimestre, hizo que la proporción atribuida al envejecimiento pasara de 0.74 (respaldada) a 0.54 (sin resolver)».
- **F13** (major, segment 194): «El límite inferior al 95 %» puede leerse como un límite por debajo del 95 %. El 95 % corresponde al intervalo cuyo límite inferior se compara con 0.5.  
  Proposed fix: Respaldada si el límite inferior del intervalo del 95 % es ≥ 0.5; no respaldada si el límite superior es &lt; 0.5; en otro caso, sin resolver.
- **F14** (major, segment 277): «Comprobación especificada de antemano sobre datos ya explorados» no conserva la denominación fija que el registro indica que se adoptó para clasificar el resultado.  
  Proposed fix: El resultado se etiqueta ahora como una comprobación preespecificada sobre datos ya explorados, no como una confirmación con datos reservados.

## Could not verify

- Segmento 99: no se pudo confirmar si «more than all the bitcoin ever created» pretendía comparar los 352 633 bitcoin con toda la emisión histórica o comparar cada total con la emisión acumulada hasta ese momento, como indican los pasajes técnicos.
- Segmento 189: no se pudo confirmar el sentido pretendido de la comparación entre métodos, porque la lectura literal de este segmento invierte el orden que se desprende de los segmentos 174 y 270.
