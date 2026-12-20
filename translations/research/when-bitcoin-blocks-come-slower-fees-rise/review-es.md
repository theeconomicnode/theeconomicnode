# Translation review: /es/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `f82bb85c31bdb4a7f2640fb32dfcc6525b897653fb715ccb0888fa669413fa80`; 30519 tokens in, 6103 out; about $0.06.

## Verdict

Only after the fixes below. The translation labels two unresolved classifications as supported observations. It also drops Bitcoin from both copies of the headline and obscures parts of the search description and several chart labels.

## Findings

- **F1** (major, segment 1): “Con bloques más lentos” omits Bitcoin, so the title does not identify its subject on its own. It also makes the individual blocks sound slow, rather than saying that blocks arrived less frequently.  
  Proposed fix: Cuando los bloques de Bitcoin llegaron con menor frecuencia, las comisiones fueron más altas
- **F2** (major, segment 2): The description omits Bitcoin. “Bajaron con más, más las baratas” does not clearly say that rates fell when blocks arrived more frequently and that the lowest rates changed the most. “Ocupación y concentración de pools” does not tell a standalone reader what the two unresolved questions concern.  
  Proposed fix: Entre 2016 y 2024, las tasas de comisión de Bitcoin subieron cuando los bloques llegaron con menor frecuencia y bajaron cuando llegaron con mayor frecuencia. Las tasas más bajas fueron las que más cambiaron. Quedó sin resolver si el efecto era más fuerte con bloques más llenos o cuando unos pocos pools de minería (grupos de mineros) encontraban la mayoría de los bloques.
- **F3** (major, segment 4): “Con bloques más lentos” drops Bitcoin from the headline and makes the comparison sound like one about the speed of individual blocks, not the rate at which blocks arrived.  
  Proposed fix: Cuando los bloques de Bitcoin llegaron con menor frecuencia, las comisiones fueron más altas
- **F4** (major, segment 32): In the standalone chart title, “Bloques más lentos” can be read as slower individual blocks rather than fewer blocks arriving per day.  
  Proposed fix: Cuando llegaron menos bloques al día, las comisiones fueron más altas
- **F5** (major, segment 34): “Menos bloques (más lentos)” and “los bloques llegaron más lentos” attach slowness to the blocks. The horizontal axis measures a change in arrival frequency, not the speed of an individual block.  
  Proposed fix: Oferta de bloques de Bitcoin y tasas de comisión: diagrama de dispersión de 241 pares de periodos de dificultad consecutivos, de 2016 a 2024. El eje horizontal muestra el cambio en el número de bloques al día, con menos bloques al día hacia la derecha; el eje vertical muestra el cambio en la tasa de comisión mediana. Los puntos siguen una tendencia ascendente hacia la derecha: cuando los bloques llegaron con menor frecuencia, la tasa de comisión mediana subió.
- **F6** (major, segment 36): “Bloques más rápidos” sounds like a label for individual blocks. This side of the axis shows an increase in blocks per day.  
  Proposed fix: ← Más bloques al día
- **F7** (major, segment 37): “Bloques más lentos” sounds like a label for individual blocks. This side of the axis shows a decrease in blocks per day.  
  Proposed fix: Menos bloques al día →
- **F8** (major, segment 40): “Menos bloques (más lentos)” and “los bloques llegaron más lentos” attach slowness to the blocks. The horizontal axis measures a change in arrival frequency, not the speed of an individual block.  
  Proposed fix: Oferta de bloques de Bitcoin y tasas de comisión: diagrama de dispersión de 241 pares de periodos de dificultad consecutivos, de 2016 a 2024. El eje horizontal muestra el cambio en el número de bloques al día, con menos bloques al día hacia la derecha; el eje vertical muestra el cambio en la tasa de comisión mediana. Los puntos siguen una tendencia ascendente hacia la derecha: cuando los bloques llegaron con menor frecuencia, la tasa de comisión mediana subió.
- **F9** (major, segment 42): “Bloques más rápidos” sounds like a label for individual blocks. This side of the axis shows an increase in blocks per day.  
  Proposed fix: ← Más bloques al día
- **F10** (major, segment 43): “Bloques más lentos” sounds like a label for individual blocks. This side of the axis shows a decrease in blocks per day.  
  Proposed fix: Menos bloques al día →
- **F11** (major, segment 52): “El extremo barato del mercado de comisiones subió más” says that a market segment rose without clearly naming what rose. The standalone title should make clear that the lowest fee rates rose the most.  
  Proposed fix: Las tasas de comisión más bajas fueron las que más subieron
- **F12** (major, segment 136): “Si la ocupación de los bloques o la concentración de los pools de minería cambian esa respuesta sigue sin resolver” can read as a malformed conditional. The limitation is that whether either factor changes the response remains unresolved.  
  Proposed fix: Sigue sin resolverse si la ocupación de los bloques o la concentración de los pools de minería cambian esa respuesta.
- **F13** (critical, segment 151): “Observación · Respaldado” changes both the claim type and the result. The English labels the block-fullness result an unresolved classification, not a supported observation.  
  Proposed fix: <span class="fmeta"><a href="#finding-N1">Hallazgo 3</a> · Clasificación · <b>Sin resolver</b></span><br>Pendiente de los periodos más llenos menos la de los menos llenos, como proporción de la pendiente de la mediana: -49 % (de -144 % a +14 %).
- **F14** (critical, segment 152): “Observación · Respaldado” changes both the claim type and the result. The English labels the mining-concentration result an unresolved classification, and the translated body itself still says “en conjunto sin resolver”.  
  Proposed fix: <span class="fmeta"><a href="#finding-N2">Hallazgo 4</a> · Clasificación · <b>Sin resolver</b></span><br>Cambio de la pendiente a lo largo del rango intercuartílico de concentración, como proporción de la pendiente: límite inferior +44 % (de -13 % a +148 %), límite superior +28 % (de +12 % a +199 %, opuesto a la predicción de restricción); en conjunto sin resolver según la regla fijada de antemano.

## Could not verify

- In segment 166, “only if both are opposite or no material interaction” is ambiguous about whether one bound can be classified as opposite and the other as showing no material interaction. The Spanish permits that combination; the full P020 rule was not supplied to verify it.
