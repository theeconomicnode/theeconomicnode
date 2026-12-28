# Translation review: /es/work-with-us/sample-standard/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-28; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `b76284ddfa0fbd5501dc56cc8769841b78003df06b8aa8d4e2450c001cbf5153`; 18812 tokens in, 9117 out; about $0.06.

## Verdict

Solo después de aplicar las correcciones indicadas. La traducción omite parte de la procedencia de la evidencia y, en varios rótulos y pasajes técnicos, puede llevar al lector a interpretar mal qué se midió, a qué grupo corresponde una cifra o qué permite concluir el estudio.

## Findings

- **F1** (major, segment 1): «Muestra estándar» presenta la muestra como estándar, no la investigación. «Monedas de bitcoin grandes y varias claves» pierde la comparación de tamaños y no dice que las claves se especifican en los bloqueos.  
  Proposed fix: Muestra de una investigación estándar: monedas de bitcoin de mayor tamaño y bloqueos de varias claves
- **F2** (major, segment 2): «Informe de muestra estándar» no identifica la investigación estándar como el tipo de encargo. «Nuestro estudio publicado» omite que el estudio examinó la cadena de bloques pública.  
  Proposed fix: Informe de muestra de una investigación estándar: un cliente pregunta cómo se bloquean las monedas de bitcoin según su tamaño. La evidencia procede de nuestro propio estudio publicado sobre la cadena de bloques pública.
- **F3** (major, segment 5): «Las monedas de bitcoin más grandes usen bloqueos» presenta a las monedas como las que usan el bloqueo, en lugar de preguntar qué tipo de bloqueo tienen.  
  Proposed fix: ¿Es más probable que las monedas de bitcoin de mayor tamaño tengan bloqueos de varias claves?
- **F4** (critical, segment 7): «No promete que nada sea seguro o correcto» puede leerse como que no se promete que todo sea inseguro o incorrecto, en vez de como la ausencia de cualquier promesa de seguridad o corrección.  
  Proposed fix: No es una auditoría, una certificación ni una calificación, y no ofrece garantía alguna de seguridad ni de corrección.
- **F5** (major, segment 9): «Tamaños de investigación» puede entenderse como una referencia al tamaño de las muestras. El enlace lleva a las opciones de alcance de los encargos.  
  Proposed fix: <a href="/work-with-us/#sizes">Consulte las opciones de alcance de la investigación</a>
- **F6** (major, segment 10): «Cliente ilustrativo» no deja claro que se trata del cliente ficticio del ejemplo.  
  Proposed fix: Preparado por The Economic Node para un cliente ficticio · Fecha del informe: 24 de diciembre de 2026
- **F7** (critical, segment 12): «Los tres periodos analizados» borra la distinción entre los tres periodos en que se hicieron las pruebas y los cuatro periodos que abarca el análisis.  
  Proposed fix: En cada uno de los tres periodos en que se realizaron las pruebas, las monedas de 0.1 a 1 bitcoin mostraron un bloqueo de varias claves con más frecuencia que las monedas de menos de 0.01 bitcoin.
- **F8** (critical, segment 14): «Un nuevo aumento» puede leerse como un repunte en el tiempo, no como un aumento adicional al pasar a monedas mayores. «Ambos resultados» desplaza la salvedad final: el estudio no elige entre las dos formas de medir el tamaño.  
  Proposed fix: <strong>3. El patrón depende de cómo se mida el tamaño de la moneda.</strong> Al medir el tamaño en bitcoin, no se observó un aumento adicional claro de la proporción por encima de 1 bitcoin. Al medirlo en dólares, la proporción más alta se observó en el grupo de $10 000–$100 000 tanto en 2020–22 como en 2023–25 (cifras en la sección 3). El estudio presenta los resultados de ambas formas de medir el tamaño y no elige entre ellas.
- **F9** (critical, segment 20): «Un bloqueo con varias claves» no conserva el criterio observado: el bloqueo especificaba varias claves. No se midió cuántas claves se usaron.  
  Proposed fix: En Bitcoin, las monedas de tamaño medio mostraron con más frecuencia que las diminutas un bloqueo que especificaba varias claves, en los tres periodos
- **F10** (major, segment 21): Leído por separado, «De cada 100 monedas» no identifica que son monedas de bitcoin. «Un bloqueo con varias claves» tampoco explicita que se cuenta lo que el bloqueo especifica.  
  Proposed fix: De cada 100 monedas de bitcoin, cuántas tenían un bloqueo que especificaba varias claves: monedas diminutas frente a monedas de tamaño medio
- **F11** (critical, segment 26): «Un bloqueo con varias claves» pierde la distinción entre las claves que el bloqueo especifica y las que se usaron.  
  Proposed fix: Las monedas diminutas de bitcoin rara vez mostraron un bloqueo que especificara varias claves. Las de tamaño medio mostraron ese tipo de bloqueo con más frecuencia, de 2017 a 2025.
- **F12** (major, segment 29): «Usen disposiciones de claves» atribuye el uso a las monedas y puede hacer pensar en reglas sobre las claves, en lugar de en cómo están configuradas.  
  Proposed fix: “¿Es más probable que las monedas de bitcoin de mayor tamaño tengan configuraciones de claves más complejas, y cómo está cambiando esa relación con el tiempo?”
- **F13** (major, segment 33): «La blockchain pública de Bitcoin, leída por nuestro propio estudio» no expresa con claridad que el estudio examinó los datos de esa cadena.  
  Proposed fix: La cadena de bloques pública de Bitcoin, que examinamos en nuestro propio estudio publicado (22 de diciembre de 2026)
- **F14** (major, segment 50): «Mayores proporciones de bloqueos» puede leerse como una proporción calculada sobre los bloqueos, no sobre las monedas. El encabezado tampoco identifica las monedas como monedas de bitcoin.  
  Proposed fix: Las monedas de bitcoin de tamaño medio mostraron bloqueos de varias claves con más frecuencia
- **F15** (major, segment 51): «La primera prueba del estudio se cumplió» puede confundirse con que se realizó la prueba. Lo que se cumplió fue su criterio.  
  Proposed fix: El criterio de la primera prueba del estudio se cumplió en cada uno de los tres periodos.
- **F16** (major, segment 52): El rótulo «Proporción de monedas gastadas por separado» no identifica, por sí solo, de qué monedas se trata.  
  Proposed fix: Proporción de monedas de bitcoin gastadas por separado que mostraron un bloqueo de varias claves, según el tamaño de la moneda y el periodo
- **F17** (critical, segment 58): «Un aumento posterior consistente» puede leerse como un aumento en un periodo posterior. La limitación se refiere a si la proporción seguía aumentando de forma consistente en los grupos de mayor tamaño.  
  Proposed fix: Los resultados no establecen que la proporción siguiera aumentando de manera consistente a medida que aumentaba el tamaño de las monedas.
- **F18** (critical, segment 62): «Ese día» no identifica el día del gasto. «Por encima de ese valor» trata el intervalo de $10 000–$100 000 como un solo valor y deja incierto a partir de qué grupo se observó una proporción menor.  
  Proposed fix: Al agrupar las monedas por su valor en dólares el día en que se gastaron, la proporción también aumentó con el valor de la moneda. En 2020–22 y en 2023–25 fue más alta en el grupo de $10 000–$100 000 y más baja en los grupos de mayor valor. El estudio presenta ambas agrupaciones y no elige entre ellas.
- **F19** (major, segment 63): Como rótulo independiente, «el valor en dólares de la moneda ese día» no especifica qué día se usa para la valoración ni identifica las monedas como monedas de bitcoin.  
  Proposed fix: Proporción de monedas de bitcoin gastadas por separado que mostraron un bloqueo de varias claves, según su valor en dólares el día en que se gastaron
- **F20** (critical, segment 72): «4.2 veces más a menudo» puede interpretarse como 4.2 veces adicionales sobre la proporción de referencia. Las cifras son razones directas entre dos proporciones.  
  Proposed fix: La proporción de monedas de tamaño medio que mostraron un bloqueo de varias claves fue 4.2 veces la de las monedas diminutas en 2017–19 (intervalo del 95 %: 3.4 a 5.0), 5.8 veces en 2020–22 (5.2 a 6.3) y 23.7 veces en 2023–25 (20.0 a 28.4).
- **F21** (critical, segment 75): «Esa última cifra» parece señalar 0.79, el último valor de la lista. El intervalo corresponde a 0.30, la cifra de 2020–22 para el último grupo de tamaño.  
  Proposed fix: En el grupo de 100 bitcoin o más, la razón de 2020–22 fue de 0.30, con un intervalo de 0.21 a 0.42.
- **F22** (critical, segment 76): «No establece una inversión» no dice qué podría haberse invertido y puede leerse en sentido financiero. La salvedad es que el escenario no establece que se haya invertido el patrón.  
  Proposed fix: Este escenario es una prueba de sensibilidad de cota superior, no una estimación de cuántos bloqueos quedaron ocultos, y no establece que el patrón se haya invertido.
- **F23** (critical, segment 78): «Gastar monedas de muchas personas» atribuye la propiedad de las monedas a esas personas. El inglés solo dice que el servicio puede gastarlas por cuenta de ellas. «Monederos» tampoco es el término fijado para «wallet».  
  Proposed fix: Un propietario puede tener muchas monedas, y una plataforma de intercambio o un servicio de billetera puede gastar monedas por cuenta de muchas personas.
- **F24** (major, segment 80): «Disposiciones de firma» puede entenderse como normas o cláusulas sobre la firma. Aquí se trata de cómo está configurada la firma.  
  Proposed fix: <strong>Seguridad real o configuración de firma.</strong>
- **F25** (critical, segment 81): «Todo el bitcoin existente» cambia el referente de la limitación: el inglés habla de todo el bitcoin en manos de sus tenedores, no de todo el bitcoin existente.  
  Proposed fix: Solo se cuentan las monedas gastadas, por lo que estas proporciones no se refieren a todo el bitcoin en manos de sus tenedores.
- **F26** (major, segment 84): «Asociado con intercambios» puede referirse a operaciones de intercambio. El inglés se refiere a las plataformas y a otros servicios que custodian monedas por cuenta de muchas personas.  
  Proposed fix: Una investigación adicional podría examinar en qué medida el patrón observado según el tamaño de las monedas está asociado con plataformas de intercambio y otros servicios que custodian monedas por cuenta de muchas personas.
- **F27** (critical, segment 87): «Proporción diminuta» describe la proporción como pequeña en vez de identificar el grupo de monedas diminutas. «Un aumento […] sobre las monedas de tamaño medio» tampoco identifica con claridad que el 50 % se calcula respecto de la proporción de ese grupo.  
  Proposed fix: La proporción del grupo de monedas de tamaño medio debe ser al menos el doble de la del grupo de monedas diminutas, con intervalos por encima del valor que indica que no hay diferencia. Ningún grupo de monedas de más de 1 bitcoin puede mostrar una proporción un 50 % o más superior a la del grupo de tamaño medio.
- **F28** (major, segment 90): «La lista de sumas de verificación pasó, 36 de 36 líneas» no expresa con claridad que la comprobación fue satisfactoria en cada una de las 36 líneas.  
  Proposed fix: Las 36 de 36 líneas de la lista de sumas de verificación superaron la comprobación, y el SHA-256 del archivo de resultados coincide con el registrado en los metadatos del estudio.
- **F29** (major, segment 93): «Los resultados informados son la nueva ejecución» confunde los resultados publicados con la ejecución que los produjo.  
  Proposed fix: Los resultados presentados proceden de la segunda ejecución del estudio, realizada con la semilla aleatoria del protocolo.
- **F30** (major, segment 98): «Vea los tamaños» no indica qué se ofrece en el enlace y puede confundirse con los tamaños de las monedas analizadas.  
  Proposed fix: <a href="/work-with-us/">Consulte las opciones de alcance y cómo funciona un encargo</a>

## Could not verify

Nothing listed.
