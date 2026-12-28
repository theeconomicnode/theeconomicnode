# Translation review: /es/privacy/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `90b6224aeae29e14bf38c7222da3d6dcb48447ca20f556e04a393c4e082fb679`; 14161 tokens in, 3486 out; about $0.03.

## Verdict

Only after the fixes below. The translation changes the scope of the promise not to identify companies and makes several privacy disclosures less clear than the English.

## Findings

- **F1** (major, segment 10): In «los enlaces a páginas que hemos traducido se abren en él», «él» can be read as referring to the browser rather than the remembered language. The English says the translated pages open in that language.  
  Proposed fix: Si lee una de nuestras páginas traducidas, su navegador recuerda ese idioma en su propio almacenamiento local, no en una cookie. Ese dato nunca se nos envía. Cuando sigue un enlace a una página que hemos traducido, la página se abre en el idioma que su navegador recordó.
- **F2** (major, segment 14): In «Los consultamos solo como totales», «Los» has no clear antecedent and can point to «canales» or «lectores». The aggregate-only restriction applies to the recorded signup-source data.  
  Proposed fix: Solo consultamos esos datos de procedencia en forma de totales.
- **F3** (critical, segment 20): «Empresas privadas» commonly means companies outside the public sector, including companies that trade on a stock exchange. This broadens the promise not to identify companies and makes it conflict with the stated exception for listed companies.  
  Proposed fix: Nunca identificamos a particulares ni a empresas que no cotizan en bolsa, ni identificamos las direcciones no publicadas de nadie; podemos mencionar por su nombre a las empresas que cotizan en bolsa a partir de la información que ellas mismas divulgan públicamente.
- **F4** (major, segment 24): «No inicia sesión de visitantes» is not idiomatic and obscures the disclosure that the app does not sign visitors in.  
  Proposed fix: La aplicación no inicia sesiones para los visitantes ni recoge, guarda ni comparte datos sobre ningún usuario de YouTube o Google.

## Could not verify

Nothing listed.
