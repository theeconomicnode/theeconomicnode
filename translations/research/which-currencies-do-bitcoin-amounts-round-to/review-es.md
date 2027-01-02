# Translation review: /es/research/which-currencies-do-bitcoin-amounts-round-to/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `405af15ce49aeb93186313c06eb66d9ac5ed6bd88f88800a1d8f4d3134288004`; 13137 tokens in, 3231 out; about $0.06.

Segments reviewed this round: [1, 2, 79, 106, 145, 155, 300] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

La traducción puede publicarse como tal solo después de aplicar las correcciones siguientes. La descripción pierde un matiz de aproximación, el título del estudio enlazado omite el periodo y dos referencias del método pueden prestarse a confusión.

## Findings

- **F1** (major, segment 1): «Dólares redondos, como 50» atribuye la redondez a la moneda en vez de al importe y deja la cifra del ejemplo sin unidad explícita en un título que se reutiliza por separado.  
  Proposed fix: ¿Coinciden los importes de Bitcoin con cifras redondas en dólares, como 50 dólares?
- **F2** (critical, segment 2): «Mil millones de transacciones» omite «about» y presenta como exacto un recuento aproximado.  
  Proposed fix: Importes redondos en alrededor de mil millones de transacciones de Bitcoin entre 2020 y 2026 apuntan sobre todo al dólar de EE. UU.; no se detectó ningún patrón en yenes, libras ni yuanes.
- **F3** (critical, segment 106): «En el periodo que cubre ese estudio» sustituye el intervalo explícito «In 2014–25» por una referencia que obliga al lector a consultar el enlace para conocer las fechas.  
  Proposed fix: [En el periodo 2014–25, las monedas de bitcoin de mayor importe se gastaron con más frecuencia, pero la diferencia fue menor en los últimos años]
- **F4** (major, segment 155): En «muestran cuántos pondría allí solo el azar», «allí» puede entenderse como la franja del 3 % al 5 %. El «there» del inglés también admite esa lectura, pero el segmento 79 aclara que se usa esa franja para estimar cuántos importes quedarían cerca de la cifra redonda por azar.  
  Proposed fix: Los importes que quedaban un poco más lejos, del 3 % al 5 % de la cifra redonda, muestran cuántos quedarían a no más del 1 % de esa cifra por puro azar.
- **F5** (major, segment 155): En «colocan sus números redondos en lugares distintos», «sus» puede referirse a los tipos inventados. En inglés, «its» se refiere a la divisa cuyo tipo real se toma como referencia: lo que cambia es qué importes de Bitcoin se convierten en cifras redondas en esa divisa.  
  Proposed fix: Estos tipos varían exactamente igual que el tipo real, pero hacen que otros importes de Bitcoin se conviertan en cifras redondas en esa divisa.

## Could not verify

- Con estos extractos no se puede verificar si las glosas de primera aparición figuran donde corresponde en la página completa ni si la traducción entre corchetes coincide con el título publicado de la página enlazada.

## Minimal-diff review, 2026-12-28

Segments [2, 3, 6, 7, 8, 12, 15, 16, 24, 25, 27, 33, 39, 53, 66, 114, 310, 311, 312, 315, 334, 339, 368] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The description omits the comparison with the other four currencies, and several passages need to state more clearly what was counted or compared.

- **F6** (critical, segment 2): «Sobre todo en cifras redondas en dólares» omits the explicit finding that the concentration at round dollar figures was far greater than at round figures in euros, yen, pounds or yuan.  
  Proposed fix: De 2020 a noviembre de 2026, los importes de Bitcoin de menos de 10 000 dólares se concentraron mucho más en cifras redondas en dólares que en cifras redondas en euros, yenes, libras o yuanes.
- **F7** (major, segment 2): In «No se sabe quién las fijó», «las» points to the round figures. The English leaves open who made the choice of currency, not who set the round figures themselves.  
  Proposed fix: No se sabe quién eligió la unidad.
- **F8** (major, segment 6): «Sumadas, las cifras redondas» makes it sound as though the round figures themselves are added together. The English asks the reader to consider millions of cases together.  
  Proposed fix: Al considerar juntos todos esos casos, las cifras redondas en una divisa, como 50 dólares o 100 euros, podrían hacer que los importes se concentraran en esas cifras.
- **F9** (major, segment 12): «Cayeron en cifras redondas en dólares más que en los importes vecinos» obscures that the comparison is between counts at round and nearby figures. «Atrajeron un exceso mucho menor» then leaves the standalone finding unclear about what the excess measures.  
  Proposed fix: <b>De 2020 a noviembre de 2026, entre los importes de Bitcoin de menos de 10 000 dólares, hubo más coincidencias con cifras redondas en dólares que con cifras cercanas; esa diferencia fue mucho menor para las cifras redondas en euros, yenes, libras y yuanes.</b>
- **F10** (major, segment 39): «Superó los 16 tipos de cambio» reads as a comparison with the exchange rates themselves, and «dieron tanto» does not clearly identify what the invented rates produced. The comparison is between the observed excess and the excess calculated using each invented rate.  
  Proposed fix: El 0.19 del euro es pequeño, pero superó el resultado obtenido con cada uno de los 16 tipos de cambio que inventamos como control. El 0.15 del yuan no superó todos los resultados de su control: 3 de sus 16 tipos de cambio inventados dieron un resultado igual o superior.
- **F11** (critical, segment 53): «Esto es contexto, no una prueba» can be read as saying the comparison is not proof. The English states a methodological limitation: this comparison was not a test.  
  Proposed fix: Así que la comparación solo sirve de contexto, no como comprobación.
- **F12** (critical, segment 66): «El exceso es mayor» can mean only that the excess is greater than in the range mentioned next. The English identifies the under-$3,000 range as the one with the largest excess.  
  Proposed fix: <b>Cómo leer esto:</b> el exceso alcanza su valor máximo entre los importes de menos de 3000 dólares y está cerca de cero a partir de los 30 000 dólares.
- **F13** (critical, segment 312): «Importes de Bitcoin de menos de 10 000 dólares por año» can be read as an annual $10,000 limit. In the English, the limit applies to each amount; the chart groups the results by year.  
  Proposed fix: Gráfico por año de los importes de Bitcoin de menos de 10 000 dólares, de 2020 a noviembre de 2026.
- **F14** (critical, segment 315): «Importes de Bitcoin de menos de 10 000 dólares por año» can be read as an annual $10,000 limit. In the English, the limit applies to each amount; the chart groups the results by year.  
  Proposed fix: Gráfico por año de los importes de Bitcoin de menos de 10 000 dólares, de 2020 a noviembre de 2026.
- **F15** (major, segment 334): «Superó a sus 16 tipos inventados» compares the observed excess with the rates themselves rather than with the results obtained using them. «No superaron a los suyos» can also imply that the yuan and yen did not beat any of their controls, rather than that they did not beat them all.  
  Proposed fix: El exceso del euro, de 0.19 por cada 100 importes, superó el resultado obtenido con cada uno de sus 16 tipos de cambio inventados. Ni el resultado del yuan ni el del yen superaron todos los resultados de sus respectivos controles, y el de la libra quedó por debajo de los de su control.
- **F16** (major, segment 339): «Superó a sus 16 tipos inventados» compares the observed excess with the rates themselves rather than with the results obtained using them. «No superaron a los suyos» can also imply that the yuan and yen did not beat any of their controls, rather than that they did not beat them all.  
  Proposed fix: El exceso del euro, de 0.19 por cada 100 importes, superó el resultado obtenido con cada uno de sus 16 tipos de cambio inventados. Ni el resultado del yuan ni el del yen superaron todos los resultados de sus respectivos controles, y el de la libra quedó por debajo de los de su control.

## Minimal-diff review, 2026-12-29

Segments [103] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Yes. Segment 103 is faithful enough to publish as a labelled translation.

None.

## Minimal-diff review, 2027-01-01

Segments [107, 380, 381] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The Spanish rendering of the cited title omits the study period and names a comparison group the English leaves implicit. Both timestamp labels should preserve the English reference to the first test run without specifying a set of tests.

- **F17** (critical, segment 107): The bracketed Spanish title omits “In 2014–25.” The dates remain in the English link text, but a reader relying on the Spanish title loses the period covered by the finding. The phrase “que las pequeñas” also specifies a comparison group that the English title does not name.  
  Proposed fix: Replace only the bracketed title with: [En el periodo 2014–25, las monedas grandes de bitcoin se gastaron más, pero la diferencia fue menor en el tramo más reciente].
- **F18** (major, segment 380): “La primera ejecución de las pruebas” suggests the first run of a defined set of tests. “The first test run” does not specify which or how many tests were run.  
  Proposed fix: Sello de tiempo comparado con la primera ejecución de prueba
- **F19** (major, segment 381): “Antes de la primera ejecución de las pruebas” can make the cutoff sound like the first run of a test suite rather than the first test run, whatever it included.  
  Proposed fix: Antes de la primera ejecución de prueba
