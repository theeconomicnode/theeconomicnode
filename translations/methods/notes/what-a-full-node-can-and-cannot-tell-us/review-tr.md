# Translation review: /tr/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `e1b0c1a486ce6cf2d927189052884a97e0f2e441160b8621e2bac7f4f3951f78`; 8431 tokens in, 3263 out; about $0.02.

## Verdict

Only after the fixes below. The description should identify the node as a Bitcoin full node and distinguish exact recording from complete recording. The limitation disclosure should say that each study identifies the limits that matter for its result, not that it gives them names.

## Findings

- **F1** (major, segment 2): “Tam düğümün” omits “Bitcoin,” and “neyi tam kaydettiği” can mean what the node records in full rather than what it records exactly.  
  Proposed fix: Bir Bitcoin tam düğümünün neyi tam olarak kaydettiği, neler hakkında ancak çıkarım yapılabileceği, neyi hiçbir zaman gözlemleyemeyeceği ve çalışmalarımızın her kanıt türünü nasıl etiketlediği.
- **F2** (major, segment 31): “Önemli olanları adlandırır” says the section gives those limits names. The English says it identifies which limits matter for the study’s result.  
  Proposed fix: Her çalışmanın “Neyi göstermiyor” bölümü, çalışmanın sonucu açısından hangi sınırlılıkların önemli olduğunu belirtir.

## Could not verify

- Segment 26: The linked page’s title is not supplied, so it is unclear whether “how our methods work” is a descriptive link label or a title that must be retained in English with a bracketed translation.
- Segment 35: The English does not specify whether the machine runs the full node or the data extraction process. The Turkish leaves the same referent implicit.
