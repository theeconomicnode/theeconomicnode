# Translation review: /es/ai/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `f74ac0d706a154a908da9f408662b364b686a19bfe668d31a04fbea71ef169c6`; 13059 tokens in, 2360 out; about $0.02.

## Verdict

Only after the fixes below. The description omits the economic scope and merges quoting findings with citing sources. Several instructions and examples also need clarification, and the description of the findings needs to distinguish what was tested from what was set in advance.

## Findings

- **F1** (major, segment 2): “Investigación sobre Bitcoin” drops the economic scope. “Citar hallazgos con sus límites” merges two distinct functions: quoting findings with their limitations and providing citations.  
  Proposed fix: Conecte Claude, ChatGPT o un asistente de programación a nuestra investigación sobre la economía de Bitcoin para buscar estudios, reproducir textualmente sus hallazgos junto con sus limitaciones e incluir las referencias correspondientes.
- **F2** (major, segment 4): After “Siga los pasos de aquí”, the unstated subject of “podrá consultar nuestros estudios y responder” reads as the person following the steps. The English says the AI will be able to look up the studies and answer from them.  
  Proposed fix: Pregunte a ChatGPT, Claude u otra IA sobre nuestra investigación de Bitcoin. Siga los pasos que se indican aquí y la herramienta de IA podrá consultar nuestros estudios y responder a partir de ellos.
- **F3** (major, segment 11): “Elija ninguna autenticación” can be read as an instruction to leave the authentication setting unselected rather than to select the option that requires no authentication.  
  Proposed fix: pegue la dirección y seleccione la opción sin autenticación.
- **F4** (major, segment 13): “Añada un servidor de tipo <code>http</code> y la dirección de arriba” presents the server and address as two things to add. The address is a setting of that server.  
  Proposed fix: añada un servidor con el tipo <code>http</code> y use la dirección indicada arriba para ese servidor. Por ejemplo:
- **F5** (major, segment 18): At its first use, “monedas pequeñas” is not glossed and can suggest small physical coins instead of separate pieces of bitcoin with low amounts.  
  Proposed fix: «Muéstreme las filas de 2025 de los datos del estudio sobre monedas de bitcoin de bajo importe (porciones separadas de bitcoin).»
- **F6** (major, segment 19): “Bloques más lentos” can suggest that the blocks themselves were slower to process or transmit. The study reference concerns longer intervals between blocks.  
  Proposed fix: «Deme una referencia en formato BibTeX del estudio sobre los intervalos más largos entre bloques y las comisiones.»
- **F7** (critical, segment 22): In “cada hallazgo individual con cómo se puso a prueba (fijado de antemano, o exploratorio)”, the masculine qualifiers can attach to “hallazgo”, implying that a finding itself was set in advance. The English distinguishes tests set in advance from exploratory tests.  
  Proposed fix: <b>Estudios y hallazgos</b>: la pregunta de cada estudio, su hallazgo en una frase, cada hallazgo individual con una explicación de cómo se puso a prueba (mediante una prueba fijada de antemano o una exploratoria), lo que el estudio no muestra y sus limitaciones.

## Could not verify

- Whether the Spanish labels supplied in brackets in segments 5 and 10 match the labels readers actually see in those interfaces.
