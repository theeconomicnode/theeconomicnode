# Translation review: /pt/methods/notes/how-to-reproduce-a-study/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `8dc3a3c4c374f71e5467199b3d264beac0d76cc65ac754b9c3b582c343cbca26`; 6232 tokens in, 1557 out; about $0.01.

## Verdict

Only after the fix below. The description turns the reader’s option to verify the results into an instruction.

## Findings

- **F1** (major, segment 2): “Não aceite nossos números sem verificar” tells readers not to accept the numbers without checking. “You don't have to take our numbers on trust” says they can check for themselves, not that they should.  
  Proposed fix: Você não precisa aceitar nossos números sem verificá-los: veja como reconstruir cada tabela e cada gráfico de um estudo sobre Bitcoin a partir dos dados e do código publicados com o estudo e comparar os resultados.

## Could not verify

- The script and terminal output referred to in segments 17–19 were not included, so those blocks could not be compared.
