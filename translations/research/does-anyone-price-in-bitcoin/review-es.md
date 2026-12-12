# Translation review: /es/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-12; brief sha256 `40a9f8b616453253cb9eb1eb840eae8c80239b4f23406dfc870d9160e2a829a8`; translation sha256 `5d6d01e7ed6df7732504cf7892cdf4c0b5d6a5aba77b0c5bd419b3286de2c003`; 34550 tokens in, 7430 out; about $0.07.

## Verdict

Solo después de las correcciones indicadas. Los cambios necesarios aclaran qué proporciones se midieron, distinguen un descenso de frecuencia de una caída en el valor de los importes y preservan el alcance del análisis y de sus categorías.

## Findings

- **F1** (major, segment 24): «Las cifras de bitcoin redondo de 2023» puede leerse como una referencia a los importes en bitcoin. La advertencia se refiere a las proporciones que muestran las líneas de bitcoin del gráfico.  
  Proposed fix: Las proporciones de salidas redondas en bitcoin en 2023 pueden estar infladas por salidas de <dfn>inscripciones</dfn>
- **F2** (major, segment 269): «La proporción escrita hasta el último satoshi» atribuye la precisión a la proporción. Lo que se escribe con esa precisión es el importe de cada salida.  
  Proposed fix: La proporción de salidas cuyos importes se escribían con precisión de un satoshi pasó de alrededor del 40 % en 2012 a más del 70 % en los últimos años que analizó (60.1 % en el conjunto de todos los años)
- **F3** (critical, segment 269): «Nuestra caída de los importes redondos en bitcoin» puede indicar que bajó el valor de esos importes. Lo que disminuyó en este estudio fue su frecuencia.  
  Proposed fix: El descenso que observamos en la frecuencia de los importes redondos en bitcoin coincide con lo que encontró ese trabajo.
- **F4** (major, segment 270): «Transacciones simples y por lotes» puede dar a entender que el estudio identificó transacciones que efectivamente agrupan pagos. La comparación usa una clase estructural, «transacciones con forma de lote», definida en el segmento 29.  
  Proposed fix: Nuestra distinción entre transacciones simples y transacciones con forma de lote establece el mismo tipo de contraste.
- **F5** (major, segment 271): «Con un desglose por forma de transacción y tamaño, en cada bloque desde 2010» sugiere que el desglose se calculó por separado para cada bloque. El inglés indica que el análisis abarca todos esos bloques.  
  Proposed fix: Nosotros lo hacemos con datos de todos los bloques desde 2010, descontando lo esperado por azar en la medida en dólares y con un desglose por forma de transacción y tamaño,
- **F6** (critical, segment 271): «El descenso de los importes redondos en bitcoin» sugiere una caída de su valor. El hallazgo es que esos importes se volvieron menos frecuentes.  
  Proposed fix: La mayor parte del cambio a largo plazo se debe a que los importes redondos en bitcoin se volvieron menos frecuentes, algo que <a href="https://farside.co.uk/bitcoin-transaction-output-value-precision/">BitMEX</a> ya había observado al estudiar los importes en bitcoin.

## Could not verify

- Segmento 133: «first lead in 2025» no puede significar literalmente la primera ventaja en días tranquilos, pues la misma frase indica que los dólares ya iban por delante en 2020–22. La traducción opta por «ventaja sostenida», interpretación respaldada por los segmentos 70, 75 y 247.
- Segmento 197: «at 10,000 sats or above» no aclara si «or above» se refiere a pasos de redondeo mayores de 10 000 sats, como explicita la traducción. El material solo documenta comparaciones con pasos de 10 000 y 1000 sats.
