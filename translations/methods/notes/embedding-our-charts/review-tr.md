# Translation review: /tr/methods/notes/embedding-our-charts/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `014ad054e3bad1abcd62495b6851d0caa107597eaf836dcb7ca00ab15cf4f426`; 15425 tokens in, 3753 out; about $0.07.

## Verdict

Only after the fixes below. The translation needs to preserve the permission to reuse the charts, make clear what the print width and the reported decline refer to, and retain the English title in the recommended citation.

## Findings

- **F1** (major, segment 5): “Ücretsiz kullanabilirsiniz” says there is no charge, but “free to use anywhere” is also a grant of permission to reuse the charts in any medium.  
  Proposed fix: Evet, grafiklerimizi baskı dâhil her yerde serbestçe kullanabilirsiniz. Bizi kaynak olarak gösteren satır zaten görselin içinde yer alır; bu satırı koruyun.
- **F2** (major, segment 9): In the cited title, “yoksa her şey dolar mı?” does not clearly refer to pricing. The English asks whether everything is priced in dollars, not whether everything is dollars.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa tüm fiyatlar dolar cinsinden mi?]
- **F3** (critical, segment 29): In “üç kaynak satırı altta eksiksiz yer alır ve altı inç genişliğinde basıldığında,” the credit lines can be read as the thing printed six inches wide. The width applies to the whole image.  
  Proposed fix: Bu komut, o çalışmanın ana grafiğini 1.200 × 1.604 piksel boyutunda bir görsel olarak verir; üç kaynak satırı da görselin altında eksiksiz yer alır. Görsel altı inç genişliğinde basıldığında, bu satırlar yaklaşık olarak normal gövde metni boyutunda olur.
- **F4** (critical, segment 35): “Yuvarlak tutarlı çıktıların azaldığını” reads as a decline in the number of outputs. “Bitcoin-round amounts falling” does not specify whether the chart shows a count, a share, or another measure of how often those amounts appeared.  
  Proposed fix: Çalışmanın ana grafiği, bitcoin cinsinden yuvarlak tutarların daha az görüldüğünü gösterir
- **F5** (major, segment 38): “Yoksa her şey dolar mı?” again loses the reference to pricing in the translated study title.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa tüm fiyatlar dolar cinsinden mi?]
- **F6** (major, segment 53): The recommended citation replaces “Can you use our charts on your website or in slides?” with the Turkish title. The glossary requires the exact English title followed by the translation in square brackets.  
  Proposed fix: The Economic Node (2026). Can you use our charts on your website or in slides? [Grafiklerimizi sitenizde veya slaytlarda kullanabilir misiniz?]. Rehber. https://theeconomicnode.com/methods/notes/embedding-our-charts/

## Could not verify

- Whether the control labels match the live interface, including any official Turkish labels.
- The exact measure plotted in the linked study’s main chart; segment 35 does not say whether it is a count, a share, or another measure.
- Whether the quoted caveat in segment 35 matches the wording on the Turkish study page, which was not supplied.

## Minimal-diff review, 2026-12-28

Segments [29] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Segment 29 should make clear that six inches is the printed width of the image and that the three lines are part of the chart’s attribution, not three separate source references.

- **F7** (critical, segment 29): In “üç kaynak satırı altta eksiksiz yer alır ve altı inç genişliğinde basıldığında,” the shared subject makes “altı inç genişliğinde” read as the width of the credit lines. The image is printed six inches wide; the text on those lines is then about the size of ordinary body text.  
  Proposed fix: Split the sentence after “yer alır” and replace the remainder with: “Görsel altı inç genişliğinde basıldığında bu satırlardaki yazı yaklaşık olarak normal gövde metniyle aynı boyutta olur.”
- **F8** (major, segment 29): “Üç kaynak satırı” can be read as three separate source references. The English means the three lines of a single attribution, which includes the licence. Elsewhere on the page, “credit” is rendered as “kaynak belirtimi.”  
  Proposed fix: Replace “üç kaynak satırı altta eksiksiz yer alır” with “kaynak belirtiminin üç satırı da altta eksiksiz yer alır.”
