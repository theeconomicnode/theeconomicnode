# Translation review: /es/methods/notes/when-is-a-result-economically-meaningful/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `44c4cb889016ce480d5673fc58fc951b740af5642ecd3ae4b9c01b2660020679`; 6459 tokens in, 4445 out; about $0.03.

## Verdict

Solo después de aplicar las correcciones indicadas. La traducción omite que los criterios se fijan antes de ver los datos y deja ambiguo qué se compara en las pruebas del estudio #9 y cómo se interpretan sus resultados.

## Findings

- **F1** (critical, segment 2): «Cómo fijan nuestros estudios el menor efecto relevante y lo que la prueba puede detectar» omite «before seeing the data». La condición temporal se aplica a ambas determinaciones.  
  Proposed fix: Por qué no basta un resultado estadísticamente real: cómo nuestros estudios fijan, antes de ver los datos, el menor efecto relevante y lo que la prueba puede detectar.
- **F2** (major, segment 14): «Para cada resultado que pone a prueba» y «depende del diseño y del resultado» pueden dar a entender que la capacidad de detección depende del resultado obtenido. «Outcome» se refiere aquí a lo que se mide, no a lo que se encontró.  
  Proposed fix: Lo que este diseño puede revelar para cada medida de resultado que evalúa. La detección depende del diseño y de la medida de resultado, así que se declara prueba por prueba, en los términos adecuados (un intervalo, una cota o el tamaño de los efectos ya vistos), y no como un único umbral comparable entre estudios.
- **F3** (major, segment 17): «Las monedas grandes de bitcoin se mueven más rápido, pero la brecha se ha reducido» sustituye el título original de un estudio citado. El glosario exige conservar el título en inglés y añadir la traducción entre corchetes.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins move faster, but the gap has narrowed [Las monedas grandes de bitcoin se mueven más rápido, pero la brecha se ha reducido]</a>
- **F4** (critical, segment 19): «La razón ajustada entre los tamaños de moneda más grande y más pequeño» presenta las cifras como razones entre los tamaños mismos, no como razones estimadas al comparar los grupos de monedas. «El periodo más alto y el más bajo» no aclara que los periodos se ordenan por esas razones, y «la diferencia fue de 8.3» permite leer el factor como una resta.  
  Proposed fix: La razón ajustada para la comparación entre las monedas de mayor tamaño y las de menor tamaño fue de aproximadamente 54 en 2014–19, 38 en 2020–22 y 6.5 en 2023–25. La prueba evaluó si las razones más alta y más baja de los tres periodos diferían por un factor de al menos 2, según el extremo inferior del intervalo. El factor de diferencia fue de 8.3, con un intervalo de 5.9 a 11.3.
- **F5** (critical, segment 20): «Reduciría al menos a la mitad la rotación» permite interpretar «al menos» como un límite sobre la rotación restante. El original exige que la reducción, no lo que queda, sea de al menos la mitad.  
  Proposed fix: Una segunda prueba preguntaba si quitar las monedas más grandes de todas (las creadas con 10 000 BTC o más) reduciría en al menos un 50 % la rotación de las monedas de 100+ BTC en 2020–22.
- **F6** (major, segment 20): «La prueba se informa como no respaldada» parece poner en duda la validez de la prueba. Lo que la prueba no respaldó fue una reducción que alcanzara el umbral fijado.  
  Proposed fix: Es un efecto grande y cercano al umbral, pero el umbral era del 50 %, así que se informa que la prueba no respaldó una reducción de esa magnitud.
- **F7** (major, segment 24): «Un fallo habría sido informativo» puede leerse como un fallo técnico de la prueba, no como el hecho de que la prueba no detectara el efecto.  
  Proposed fix: así que no detectar el efecto habría sido informativo.
- **F8** (major, segment 25): «El stock […] está acotado, no es exacto» atribuye la falta de exactitud al stock, no a lo que se sabe de él. «Su prueba se decidió con esas cotas» sugiere que las cotas sirvieron para elegir la prueba, cuando sirvieron para determinar su resultado.  
  Proposed fix: En el estudio #9, del stock de las monedas más grandes solo se conocen las cotas, no el valor exacto, así que el resultado de la prueba se determinó a partir de esas cotas. El protocolo contemplaba de antemano «sin resolver por las cotas» como resultado posible.

## Could not verify

- En el segmento 24, el texto no especifica qué condición exacta de la prueba designa «a failure»; no se incluyó el protocolo del estudio #9.
