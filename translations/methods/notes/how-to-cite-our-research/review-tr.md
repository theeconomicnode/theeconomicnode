# Translation review: /tr/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `c27cbb7738fe55d3bcabf0f05fa5a718e1f86c6a255e411233cfec6bf691bf09`; 9367 tokens in, 4580 out; about $0.03.

## Verdict

Only after the fixes below. The translation omits a citation resource, changes a literal version identifier, narrows the meaning of a finding status, and misstates what the version-specific DOI identifies.

## Findings

- **F1** (major, segment 2): The list ending in “BibTeX ve RIS dosyalarıyla” omits “finding links,” a separate resource the English says the note provides.  
  Proposed fix: Bitcoin üzerine bir çalışma hakkında mı yazıyorsunuz? Çalışmaya, verilerine veya numaralı bir bulgusuna nasıl atıf yapılır? Bu notta hazır atıflar, BibTeX ve RIS dosyaları ve bulgu bağlantıları yer alır.
- **F2** (critical, segment 9): “sürüm 1,0” changes the literal version identifier that readers are instructed to cite. The dot in “1.0” separates version components; it is not a decimal separator.  
  Proposed fix: “sürüm 1.0”
- **F3** (critical, segment 16): “sürüm 1,0 için 1 ve v10” gives the wrong form of the version identifier encoded by the citation key.  
  Proposed fix: (sürüm 1.0 için 1 ve v10)
- **F4** (critical, segment 24): “sınırlandırıldı” and “kapsamını sınırlarsa” make “qualified” and “qualifies” refer only to narrowing a finding’s scope. A later study can qualify a finding by adding a condition or caveat without narrowing its scope.  
  Proposed fix: Replace “sınırlandırıldı” with “koşul veya çekince eklendi” and “kapsamını sınırlarsa” with “bulguya bir koşul veya çekince getirirse”.
- **F5** (major, segment 29): “biri atıf yapılan belirli sürüm için” adds a reference to citation. The DOI identifies the exact version deposited, whether or not anyone has cited it.  
  Proposed fix: biri arşive yüklenen o belirli sürüm için
- **F6** (major, segment 29): “Savunmanız” can be read as a formal defense or rebuttal. The English instruction applies whenever the reader’s argument relies on specific numbers.  
  Proposed fix: Argümanınız belirli sayılara dayanıyorsa, ki neredeyse her zaman böyledir, sürüm DOI'sini kullanın;
- **F7** (major, segment 49): The recommended citation leaves “Methods note” in English rather than using the fixed publication-type label “Yöntem notu,” and it omits the required bracketed Turkish translation of the cited page’s title.  
  Proposed fix: The Economic Node (2026). Cite our research in your paper or article [Araştırmamızı makalenizde veya yazınızda kaynak gösterin]. Yöntem notu. https://theeconomicnode.com/methods/notes/how-to-cite-our-research/

## Could not verify

- Whether “Cite this study” is the label actually displayed on the Turkish study page.
- The sample citation entries, the five-line Python snippet, and its output are not included in the supplied segments.
