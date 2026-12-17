# Translation review: /es/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `8624ea4489f4c28a69881bdc4a5864223a35a0c070eb6fd0d310ecce0bb698d1`; 26336 tokens in, 7298 out; about $0.06.

## Verdict

Only after the fixes below. The description reports a change in fees rather than fee rates, and several passages risk misleading readers about how the study estimated the relationship or which questions remain unresolved.

## Findings

- **F1** (major, segment 1): “Bloques menos frecuentes, comisiones más altas” omits Bitcoin and replaces the reported rise in fees with a comparison of fee levels.  
  Proposed fix: Cuando los bloques de bitcoin llegan con menor frecuencia, suben las comisiones
- **F2** (critical, segment 2): “Las comisiones subieron” reports a rise in fees, not in fee rates. The description also drops Bitcoin, leaves out what is concentrated in “concentración,” and uses “llenado” for how full the blocks were rather than the process of filling them.  
  Proposed fix: Entre 2016 y 2024, las tasas de comisión de Bitcoin subieron cuando los bloques llegaron con menor frecuencia y bajaron cuando llegaron con mayor frecuencia. El cambio fue mayor en el tramo de tasas más bajas. Ocupación de los bloques y concentración de los pools de minería: sin resolver.
- **F3** (major, segment 68): “Llenado” can make the heading sound as though the study asks how blocks are filled. The question is whether how full they are changes the fee response.  
  Proposed fix: Ocupación de los bloques y concentración: ninguna de las dos preguntas está resuelta
- **F4** (major, segment 82): In “el rango cruza el cero, así que queda abierto,” the nearest subject of “queda abierto” is the range. The English says the question remains open, not that the interval is open.  
  Proposed fix: En cuanto a la ocupación de los bloques, el intervalo cruza el cero, así que la pregunta sigue abierta.
- **F5** (major, segment 97): “Mide la relación [...] en cada periodo de dos semanas” implies a separate estimate within each period. The study estimates the relationship using data across the periods.  
  Proposed fix: Este estudio mide la relación entre la oferta y las comisiones con datos de todos los periodos de dos semanas de 2016 a 2024, en tres puntos del mercado de comisiones
- **F6** (major, segment 131): “Interacción de la concentración sobre el rango intercuartílico del HHI” can be read as an interaction acting on the interquartile range. The range specifies how large a change in concentration the estimate represents.  
  Proposed fix: H3 interacción de la concentración para un aumento del HHI igual a su rango intercuartílico, expresada como proporción de |pendiente|:
- **F7** (major, segment 141): “Procesamiento por lotes” can mean generic back-office batch processing, not combining several payments in one transaction. “Aumento de comisiones” can mean market-wide fee increases rather than raising the fee offered for a pending transaction.  
  Proposed fix: la agrupación de varios pagos en una sola transacción por parte de las plataformas de intercambio y la demanda de servicios, el aumento de la comisión ofrecida por una transacción pendiente y la selección de paquetes de transacciones
- **F8** (major, segment 149): “Cambio en la pendiente sobre el rango intercuartílico” can read as a change divided by the interquartile range. The range is the size of the change in concentration; the slope is the denominator.  
  Proposed fix: Cambio en la pendiente asociado a un aumento de la concentración igual a su rango intercuartílico, expresado como proporción de la pendiente:
- **F9** (major, segment 163): “Cambio en la pendiente sobre el rango intercuartílico del HHI” leaves it unclear whether the estimate is for a change of that size or is divided by that range. The rule specifies the former and normalizes by the absolute slope.  
  Proposed fix: H3: para cada límite de concentración, cambio en la pendiente asociado a un aumento del HHI igual a su rango intercuartílico, expresado como proporción de |pendiente| (un valor negativo corresponde a la dirección que predice la hipótesis de restricción).
- **F10** (major, segment 181): “Medida sobre cada periodo de dificultad” can suggest that the slope was estimated separately for each period. The comparison is between one estimate based on nine years of periods and earlier work based on two episodes.  
  Proposed fix: estimada con datos de todos los periodos de dificultad a lo largo de nueve años, en lugar de basarse en dos episodios
- **F11** (major, segment 182): “Mide la relación [...] en cada periodo de dos semanas” implies a separate estimate within each period rather than an estimate based on data across the periods.  
  Proposed fix: Este estudio mide la relación entre la oferta y las comisiones con datos de todos los periodos de dos semanas de 2016 a 2024, en tres puntos del mercado de comisiones
- **F12** (major, segment 189): “Comprobaciones de investigación previa” can read as checks carried out earlier rather than checks of prior research. “Fase A al abrir” does not specify that phase A took place at the start of the study.  
  Proposed fix: Revisión de trabajos previos: fase A al inicio del estudio; fase B sobre la restricción de capacidad antes de congelar el protocolo

## Could not verify

- Segment 163: The English does not make clear whether one H3 bound classified as opposite and the other as having no material interaction would count as “not supported.” The supplied segments do not resolve that reading.
