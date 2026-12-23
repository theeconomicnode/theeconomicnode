# Translation review: /tr/methods/notes/how-to-reproduce-a-study/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `427ae9497702b06f6a4894eca87bfc227cdcf0b43cd064d933d11e1869c6d5db`; 12447 tokens in, 3253 out; about $0.03.

## Verdict

Only after the fixes below. The description should explain what the guide covers rather than direct readers to run the check, and the body should distinguish inspecting how a study was produced from installing software, and an optional reader check from the publisher’s automatic check.

## Findings

- **F1** (major, segment 2): “Körü körüne” adds an accusation of blind trust that the English does not make. “Yeniden oluşturup karşılaştırın” turns the standalone description of what the guide teaches into a command to do it.  
  Proposed fix: Rakamlarımızı doğrulamadan kabul etmek zorunda değilsiniz. Bu rehber, bir Bitcoin çalışmasının her tablosunu ve grafiğini, çalışmanın yayımlanmış verilerini ve kodunu kullanarak nasıl yeniden oluşturacağınızı ve yayımlananlarla nasıl karşılaştıracağınızı gösterir.
- **F2** (major, segment 8): “Bir çalışmanın nasıl kurulduğunu” can read as how to set up or install the study in this command-line context. The English says readers can inspect how the study was produced without running anything.  
  Proposed fix: Bir çalışmanın nasıl hazırlandığını görmek için hiçbir şey çalıştırmanız gerekmez:
- **F3** (major, segment 27): “Bu yalnızca okurun seçebileceği bir şey değildir” puts the emphasis on who can choose to run the check. The English contrasts a check readers can run if they wish with one the publisher runs automatically.  
  Proposed fix: Okurlar isterlerse bu kontrolü kendileri yapabilir; biz de aynı kontrolü otomatik olarak yapıyoruz.

## Could not verify

- The script and sample terminal output introduced in segments 18 and 19 were not included, so their preservation in the translation could not be checked.
