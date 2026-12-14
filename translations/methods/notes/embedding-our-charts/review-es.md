# Translation review: /es/methods/notes/embedding-our-charts/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `435acda65c1447daf723afd08e2dbf0700bf1935fb56058b839a515487c47613`; 6065 tokens in, 2782 out; about $0.02.

## Verdict

Only after the fixes below. The translation should make the instruction to retain the attribution band explicit and preserve both the trend and the limitation stated in segment 32.

## Findings

- **F1** (major, segment 17): “No recorte la franja” can be read as an instruction not to trim the band itself. The English asks readers not to crop the band out of the image.  
  Proposed fix: Por favor, no elimine la franja al recortar la imagen.
- **F2** (critical, segment 32): “La caída de los importes redondos en bitcoin” can mean that the amounts themselves got smaller. The trend concerns how often amounts are round in bitcoin, not their size.  
  Proposed fix: El gráfico principal del estudio #1 muestra que los importes redondos en bitcoin se observan con menor frecuencia
- **F3** (critical, segment 32): “Ningún resultado aquí demuestra” sets a higher bar than “no result here shows.” In this negative statement, the change weakens the limitation: it leaves open the possibility that a result shows the pricing practice without proving it.  
  Proposed fix: “Ningún resultado aquí muestra que los bienes o servicios tengan precios en dólares ni en bitcoin”.

## Could not verify

- The supplied segments do not establish whether the decline in segment 32 is measured as a count or a share of outputs.
- The chart’s credit band and the code examples introduced in the text were not supplied for review.
