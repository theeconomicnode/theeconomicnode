# Translation review: /tr/ai/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `d750d4f2b68522d4913724ee937ee427e3bfc85b535cb778ed457ccd581985ac`; 13186 tokens in, 4052 out; about $0.03.

## Verdict

Only after the fixes below. The translation omits a citation capability, blurs what two numbers refer to, and tells readers to quote the study where the English tells them to cite it.

## Findings

- **F1** (major, segment 2): The description ends at “bulguları sınırlarıyla alıntılayın” and omits “and cite them.” Quoting and citing are separate capabilities in the English.  
  Proposed fix: Claude, ChatGPT ya da bir kodlama asistanını Bitcoin ekonomisi araştırmamıza bağlayın; çalışmalarda arama yapın, bulguları sınırlılıklarıyla birlikte alıntılayın ve bunlara atıfta bulunun.
- **F2** (major, segment 18): “Küçük coin'ler çalışması” does not make clear that the study concerns separate pieces of bitcoin with small amounts, not small cryptocurrencies. It also omits the required first-use gloss.  
  Proposed fix: Replace “Küçük coin'ler çalışmasının arkasındaki verinin” with “Düşük tutarlı coin'ler (her biri ayrı bir bitcoin parçası) üzerine çalışmanın dayandığı verilerin”.
- **F3** (critical, segment 18): “2025 satırlarını” leaves 2025 open to being read as a row count. It identifies the year of the requested rows.  
  Proposed fix: Replace “2025 satırlarını” with “2025 yılına ait satırlarını”.
- **F4** (critical, segment 24): “Her seferinde 200 tane” follows both columns and rows without naming the unit. The English batch size applies to rows, not columns.  
  Proposed fix: <b>Veri</b>: her çalışmanın <a href="/data/">açık verisinin</a> (yeniden kullanımı ücretsiz, CC0) tüm sütunları ve verinin satırları (her seferinde 200 satır).
- **F5** (major, segment 28): “Asistanı değil, çalışmayı alıntılayın” tells readers what to quote. The English tells them which source to cite.  
  Proposed fix: Replace “asistanı değil, çalışmayı alıntılayın” with “kaynak olarak asistanı değil, çalışmayı gösterin”.

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [2] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Publish as a labelled translation only after the fix below.

- **F6** (major, segment 2): In the standalone description, “bulguları sınırlarıyla alıntılayıp atıf yapın” does not clearly say that the quotations should include the findings’ research limitations, and “atıf yapın” leaves the object of the citations unstated.  
  Proposed fix: Çalışmalarda arama yapmak, bulguları sınırlılıklarıyla birlikte alıntılamak ve bu bulgulara atıfta bulunmak için Claude, ChatGPT ya da bir kodlama asistanını Bitcoin ekonomisi araştırmamıza bağlayın.
