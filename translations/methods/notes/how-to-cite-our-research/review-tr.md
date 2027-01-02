# Translation review: /tr/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `c5590678d93b185a904d83f6241f1fbb843fefd043392a571a2cf15ee8d40fca`; 16942 tokens in, 6427 out; about $0.10.

## Verdict

Only after the fixes below. The translation drops the distinction between quoting and citing from the title, alters a version identifier, narrows a finding-status label, and replaces the original English title in the recommended citation.

## Findings

- **F1** (major, segment 1): “Nasıl atıf yaparsınız?” covers citing but omits quoting, so the standalone title names only half the guide's subject.  
  Proposed fix: Çalışmalarımızdan birinden nasıl alıntı yapar ya da o çalışmaya nasıl atıfta bulunursunuz?
- **F2** (major, segment 2): “BibTeX, RIS” names the formats but omits that the guide provides files readers can use.  
  Proposed fix: Bir Bitcoin çalışması hakkında mı yazıyorsunuz? Çalışmayı, verilerini veya numaralı bir bulguyu kaynak gösterme yolları: hazır atıflar, BibTeX ve RIS dosyaları, bulgu bağlantıları.
- **F3** (major, segment 4): “Nasıl atıf yaparsınız?” omits “quote or” from the heading.  
  Proposed fix: Çalışmalarımızdan birinden nasıl alıntı yapar ya da o çalışmaya nasıl atıfta bulunursunuz?
- **F4** (major, segment 5): “Bu çalışmayı atıfla” is not idiomatic Turkish and is presented as if it were the interface label. The English names a specific section the reader must find.  
  Proposed fix: Makalenin altındaki <b>Cite this study</b> bölümünü açın, bir biçim seçin ve kopyala düğmesine dokunun.
- **F5** (major, segment 5): “Yoksa her şey dolar mı?” drops the pricing relation from the second half of the cited study's translated title. The question is whether everything is priced in dollars, not whether everything is dollars.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlanıyor?]
- **F6** (major, segment 9): “Yoksa her şey dolar mı?” does not clearly say that everything is priced in dollars.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlanıyor?]
- **F7** (critical, segment 19): “1,4 sürümü” treats the version identifier 1.4 as a decimal to be localized. The parenthesis also leaves it unclear that 1 is the study number and v14 represents the version.  
  Proposed fix: Anahtar çalışma numarasını ve sürümü içerir (bu örnekte çalışma numarası 1, 1.4 sürümünün kodu ise v14'tür).
- **F8** (major, segment 19): “Eski bir kaynak” means an old source, but the English says an old reference will not silently point to new numbers.  
  Proposed fix: Böylece sonraki bir sürüm farklı bir anahtar alır ve eski bir atıf, okur fark etmeden yeni sayılara yönlendirmez.
- **F9** (major, segment 23): “Gözden geçirilmiş bir veri seti” can mean a dataset that was reviewed but not changed. The English says a revised dataset gets a new path.  
  Proposed fix: Değişiklik yapılan veri seti yeni bir adres yolunda yayımlanır.
- **F10** (critical, segment 25): “Bitcoin tutarlarının yuvarlanmasındaki düşüş” can read as a decline in the act of rounding amounts. The finding concerns how often amounts were round in bitcoin, not whether anyone rounded them.  
  Proposed fix: Bitcoin cinsinden yuvarlak tutarların daha seyrek görülmesi, bu çalışmanın numaralı bulgularından biridir ve <a href="/research/does-anyone-price-in-bitcoin/#finding-F2">kendi bağlantısı</a> vardır.
- **F11** (critical, segment 27): “Kapsamı sınırlandırıldı” and “bulgunun kapsamını sınırlandırırsa” narrow “qualified” and “qualifies” to a change in scope. A later study can also qualify a finding by adding a condition on its interpretation. The label “çelişildi” is also unclear about what contradicted the finding.  
  Proposed fix: Bir bulgunun <b>durumu</b> (desteklendi, bulguya koşul veya sınırlama getirildi, bulguyla çelişen sonuç elde edildi vb.) çalışmanın sürümünden farklıdır. Durum, güncel değerlendirmedir ve sonraki bir çalışma bulguyu yeniden üretirse, bulguya bir koşul veya sınırlama getirirse ya da bulguyla çelişen bir sonuç verirse değişir.
- **F12** (major, segment 27): “Bulgunun durumunu aktarıyorsanız” extends the instruction to any reporting or paraphrase of the status. The English gives this instruction for quoting the status.  
  Proposed fix: Dolayısıyla bir atıf sürümü ve bulguyu belirtir; bulgunun durumunu alıntılıyorsanız, o tarihten bu yana değişmiş olabileceği için durumu okuduğunuz tarihi de yazın.
- **F13** (major, segment 32): “Her zaman en yeni sürüme yönlendiren ‘tüm sürümler’” attaches the redirect behavior to “all versions” rather than to the all-versions DOI. Readers need to know which identifier will take them to a later version.  
  Proposed fix: İki DOI alır: biri tam olarak o sürüm için, diğeri “tüm sürümler” için. “Tüm sürümler” DOI'si her zaman en yeni sürüme yönlendirir.
- **F14** (major, segment 35): “10.000 sat'ın” is the first use of the unit on this page, but the required first-use definition is missing. A general reader cannot tell what unit the two rounding steps use.  
  Proposed fix: Karşılaştırmadan önce şu tanımı ekleyin: “Bir sat, bir bitcoin'in yüz milyonda biridir.”
- **F15** (major, segment 40): “Yoksa her şey dolar mı?” omits that the alternative concerns what things are priced in.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlanıyor?]
- **F16** (major, segment 55): The recommended citation replaces the original English page title with “Çalışmalarımızdan birine nasıl atıf yaparsınız?” The citation must retain the exact English title and give its Turkish translation in brackets.  
  Proposed fix: The Economic Node (2026). How do you quote or cite one of our studies? [Çalışmalarımızdan birinden nasıl alıntı yapar ya da o çalışmaya nasıl atıfta bulunursunuz?]. Rehber. https://theeconomicnode.com/methods/notes/how-to-cite-our-research/

## Could not verify

- Whether the linked study already has an approved Turkish title and whether the Turkish interface localizes the “Cite this study” label; neither was supplied.

## Minimal-diff review, 2026-12-28

Segments [19, 23] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Segment 19 confuses an existing citation with the source itself, and segment 23 shifts the emphasis from identifying the exact table used to finding it precisely.

- **F17** (major, segment 19): “Eski bir kaynak” means an old source, but “an old reference” here means an existing citation. The point is that the citation will not silently redirect to new numbers.  
  Proposed fix: Böylece sonraki bir sürüm farklı bir anahtar alır ve eski bir atıf, okur fark etmeden yeni sayılara yönlendirmez.
- **F18** (major, segment 23): In “kullandığınız tabloyu tam olarak bulabilmesinin,” “tam olarak” modifies the act of finding. The English specifies which table readers can find: the very one used in the analysis.  
  Proposed fix: Yine de atıf yapmanızı istiyoruz; çünkü okurlarınızın sizinle aynı tabloya ulaşabilmesinin tek yolu budur.

## Minimal-diff review, 2026-12-30

Segments [19] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fix below. The parenthetical must distinguish the study number from the version code.

- **F19** (critical, segment 19): “1 ve v16, 1.6 sürümü demektir” says that both “1” and “v16” denote version 1.6. In the English, “1” is the study number and only “v16” denotes version 1.6.  
  Proposed fix: Replace the parenthetical with “(1 çalışma numarasını, v16 ise 1.6 sürümünü gösterir)”.

## Minimal-diff review, 2026-12-31

Segments [19, 23] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Segment 19 must distinguish the study number from the version code, and segment 23 must say that the citation lets readers find the exact table the author used.

- **F20** (critical, segment 19): “1 ve v16, 1.6 sürümü demektir” makes both parts of the citation key denote version 1.6. In the English, 1 is the study number and v16 denotes version 1.6.  
  Proposed fix: (çalışma numarası için 1, 1.6 sürümü için v16)
- **F21** (major, segment 23): “sizinle aynı tabloya” says readers can reach the same table as the author, but does not specify that it is the exact table the author used.  
  Proposed fix: Yine de atıf yapmanızı istiyoruz; çünkü okurlarınızın kullandığınız tablonun aynısına ulaşabilmesinin tek yolu budur.
