# Translation review: /tr/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `37893d0bf824fed433eae084de1a5a25487adaf42eebf759fb50a496438c1160`; 8605 tokens in, 3178 out; about $0.02.

## Verdict

Only after the fixes below. The translation risks misreporting what the 2.0% measures, presents further exploration as an extension of the study itself, and uses wording that can be mistaken for a claim about the data’s file format.

## Findings

- **F1** (major, segment 5): “Çalışmanın nasıl daha ileri götürülebileceğini” makes the published study itself the thing readers will extend. The note shows readers how to go further with their own analysis of the data.  
  Proposed fix: Replace “çalışmanın nasıl daha ileri götürülebileceğini” with “bu verilerle analizinizi nasıl ilerletebileceğinizi”.
- **F2** (major, segment 14): “Bunlar düz dosyalardır” can be read as a technical claim that the datasets are flat files. “Plain files” here means that readers access the files directly, without an API key or registration.  
  Proposed fix: Replace “API anahtarı veya kayıt gerekmez: bunlar düz dosyalardır.” with “dosyalara doğrudan erişmek için API anahtarı veya kayıt gerekmez.”
- **F3** (critical, segment 22): “%2,0'ı 10.000 sats'a yuvarlaktı” can be read as saying the amounts were rounded to 10.000 sats. This percentage counts outputs whose amounts were already exact multiples of 10.000 sats, as segment 18 specifies.  
  Proposed fix: Replace “%2,0'ı 10.000 sats'a yuvarlaktı” with “%2,0'ının tutarı 10.000 sats'ın tam katıydı”.

## Could not verify

- The code examples referred to in the prose were not supplied, so their alignment with the surrounding translated instructions could not be checked.
- The study’s section headings were not supplied, so the cross-reference to “What it doesn't show” could not be checked against the destination heading.
