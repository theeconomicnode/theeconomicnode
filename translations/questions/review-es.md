# Translation review: /es/questions/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `3120796aab0a41e7f1b4dc5a54b1e605361817bd7f2d484add2dbf6244dd96c1`; 14099 tokens in, 6613 out; about $0.05.

## Verdict

Solo después de aplicar las correcciones siguientes. La traducción conserva la estructura de la página, pero algunas formulaciones cambian o vuelven ambiguos los grupos comparados, la magnitud de los hallazgos y el alcance de las limitaciones.

## Findings

- **F1** (critical, segment 9): «Tramos grandes de bitcoin» y «tramos pequeños» sugieren intervalos de importes. El inglés compara importes redondos en dólares con importes que coinciden con múltiplos de incrementos de distinto tamaño en bitcoin.  
  Proposed fix: La cadena de bloques no puede decir en qué moneda se fija un precio. Solo hay un indicio débil: entre los importes de menos de 100 dólares en 2025, los importes redondos en dólares fueron más frecuentes que los múltiplos de incrementos grandes en bitcoin, pero no más frecuentes que los múltiplos de incrementos pequeños en bitcoin.
- **F2** (major, segment 12): «Se gasta» aparece por primera vez sin la glosa exigida. Fuera de contexto, la pregunta se puede entender como referida a compras o pagos, no a movimientos en la cadena.  
  Proposed fix: <a href="/questions/bitcoin-spent-less/">¿El bitcoin se gasta menos que antes? (Aquí, «gastar» significa moverlo en la cadena, no necesariamente hacer un pago).</a>
- **F3** (major, segment 13): «Las monedas pequeñas» es la primera aparición de «monedas» en la página. Sin la glosa, puede entenderse como monedas físicas o como divisas, no como piezas individuales de bitcoin.  
  Proposed fix: Las monedas pequeñas de bitcoin (piezas individuales de bitcoin) se gastaron últimamente con algo más de frecuencia que las monedas pequeñas de la misma antigüedad entre 2013 y 2016.
- **F4** (critical, segment 13): «Que en 2016 y 2017» permite leer los dos años como referencias separadas. El inglés da un solo periodo de comparación: «2016 to 2017».  
  Proposed fix: Pero cada año se gastó una proporción menor de todo el bitcoin existente que en el periodo de 2016 a 2017.
- **F5** (critical, segment 17): «Monedas de 100 o más» no identifica la unidad del umbral. Además, «39 veces más a menudo» puede leerse como un aumento de 39 veces sobre la frecuencia de referencia, cuando el inglés da una razón de aproximadamente 39 a 1.  
  Proposed fix: Durante doce años, la frecuencia con que se gastó el bitcoin contenido en monedas de 100 bitcoin o más fue aproximadamente 39 veces la del bitcoin contenido en las monedas más pequeñas.
- **F6** (major, segment 20): «Cuando los bloques son lentos» puede entenderse como que cada bloque se procesa lentamente. La pregunta se refiere a que los bloques tardan más en llegar.  
  Proposed fix: <a href="/questions/slow-blocks-fees/">¿Suben las comisiones de Bitcoin cuando los bloques tardan más en llegar?</a>
- **F7** (critical, segment 25): En «no encontramos, en promedio, ninguna ralentización», «en promedio» parece calificar el acto de encontrar. Lo que se evalúa es la magnitud de la ralentización promedio a lo largo de los 235 periodos, no si hubo una ralentización relevante en algún periodo aislado.  
  Proposed fix: Al examinar 235 periodos, no encontramos una ralentización promedio lo bastante grande como para ser relevante. Esto no permite descartar ralentizaciones aisladas ni que un solo minero haya actuado por su cuenta.
- **F8** (major, segment 29): «Después de llegar» deja sin identificar el punto desde el que se cuenta la hora y puede sugerir que se observó la llegada de fondos a manos de alguien. «Eso se fue diluyendo en su mayor parte» tampoco identifica con claridad qué disminuyó: la diferencia en el número de monedas gastadas según el momento.  
  Proposed fix: De 2015 a 2018, se gastaron más monedas de bitcoin aproximadamente una hora (de seis a siete bloques) después de aparecer en la cadena que justo antes o después de ese momento. Con el tiempo, esa diferencia desapareció en gran medida. Se contaron monedas, no personas.
- **F9** (critical, segment 33): «Unos 2.7 de cada 100 más […] de lo que darían los importes cercanos» no deja claro que 2.7 es el número adicional por cada 100 importes respecto de lo esperado, no la proporción total de importes redondos.  
  Proposed fix: De 2020 a noviembre de 2026, entre los importes de bitcoin inferiores a 10 000 dólares, se observaron más importes redondos en dólares de los que cabría esperar a partir de importes de valores cercanos: unos 2.7 más por cada 100. El exceso fue mucho menor para el euro, el yen, la libra y el yuan.
- **F10** (critical, segment 33): «No es una clasificación de uso» puede entenderse como que no se clasifican los tipos de uso. La limitación es que el resultado no ordena las monedas según cuánto se usan.  
  Proposed fix: Esto no indica cuáles de esas monedas se usaron más.
- **F11** (major, segment 36): «Usan las monedas […] la multifirma» presenta a las monedas como agentes y deja sin explicar «multifirma» en una pregunta que puede leerse por separado. Se compara cómo están bloqueadas las monedas, no qué deciden hacer sus usuarios.  
  Proposed fix: <a href="/questions/multisig-by-coin-size/">¿Es más frecuente que las monedas de bitcoin de mayor tamaño estén bloqueadas con varias claves?</a>
- **F12** (critical, segment 37): «Más de cuatro veces más a menudo» permite leer un aumento de más de cuatro veces sobre la frecuencia de referencia. El inglés dice que la frecuencia observada superó el cuádruple de la frecuencia de referencia.  
  Proposed fix: De 2017 a 2025, la proporción de monedas de bitcoin de tamaño medio bloqueadas con varias claves a la vez superó el cuádruple de la proporción correspondiente a las monedas diminutas.
- **F13** (critical, segment 37): «No muestra seguridad» puede entenderse como que el estudio no encontró seguridad. La limitación es que el recuento no permite evaluarla.  
  Proposed fix: Este recuento no permite evaluar la seguridad.
- **F14** (major, segment 47): «Cuando se mueve una billetera» sugiere que se desplaza la billetera misma, no que se mueven fondos de ella.  
  Proposed fix: <span>Cuando se mueven fondos de una billetera antigua de Bitcoin, ¿significa que alguien está vendiendo?</span><span class="qst qst-in-progress">Prueba en curso</span>
- **F15** (major, segment 48): «Halving» queda sin explicar en una pregunta que debe poder entenderse por sí sola. Un lector no familiarizado con el término no puede saber qué se reduce a la mitad.  
  Proposed fix: <span>¿Pueden las comisiones cubrir el costo de la seguridad de Bitcoin después de que se reduzca a la mitad la cantidad de bitcoin nuevo que reciben los mineros por bloque?</span><span class="qst qst-planned">Prevista</span>

## Could not verify

- El segmento 17 no explicita la unidad de «100 or more» en inglés. La corrección propuesta interpreta, por el contexto, que el umbral es de 100 bitcoin por moneda.
