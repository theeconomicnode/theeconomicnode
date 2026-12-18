# Translation review: /tr/methods/notes/how-to-reproduce-a-study/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `c548d53821b877b3ca85af5da7dd7e47648c58aa13858157c1e776a829dd6dc9`; 8096 tokens in, 2555 out; about $0.02.

## Verdict

Only after the fixes below. The description broadens a statement about the study’s numbers into one about trusting the authors generally, and the instructions need to distinguish more clearly how the published files are used and what the fingerprint example refers to.

## Findings

- **F1** (major, segment 2): “Sözümüze güvenmek zorunda değilsiniz” changes “our numbers” to the authors’ word in general. The subject of “anlatır” is also unclear after the colon.  
  Proposed fix: Rakamlarımızın doğruluğunu yalnızca bizim sözümüze dayanarak kabul etmek zorunda değilsiniz. Bu not, bir Bitcoin çalışmasının her tablosunu ve grafiğini, çalışmanın yayımlanmış verileri ve koduyla nasıl yeniden oluşturup yayımlananlarla karşılaştıracağınızı anlatır.
- **F2** (major, segment 5): “Körü körüne güvenmeniz” adds a judgment about blind trust. The English simply says readers need not accept the numbers without verifying them.  
  Proposed fix: Rakamlarımızı doğrulamadan kabul etmek zorunda değilsiniz.
- **F3** (major, segment 18): “Yayımlanmış dosyalara karşı çalıştırıldığında” is a literal rendering of “run against” that reads as running the script in opposition to the files rather than using them.  
  Proposed fix: Betik, yayımlanmış dosyalarla çalıştırıldığında şunu yazdırır:
- **F4** (major, segment 21): “Dış fiyat dosyaları” can be read as files of foreign-market prices. “Outside” describes the source of the files, not the market the prices come from.  
  Proposed fix: dış kaynaklardan alınan ve çalışmada kullanılan fiyat dosyalarının
- **F5** (critical, segment 21): “Tek bir sayı” refers to any number, whereas “a single count” specifically refers to a count recorded in the daily table.  
  Proposed fix: Tablodaki tek bir sayım değeri değişmiş olsaydı, parmak izi tamamen farklı olurdu.

## Could not verify

- The script and its printed output introduced in segments 17–18 were not included in the supplied material.
