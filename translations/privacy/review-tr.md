# Translation review: /tr/privacy/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `9c09d8ce0bb193db91c3759a3655b5e7c2dc7dbb2e10e06fec7a01d1f930c66c`; 14426 tokens in, 5227 out; about $0.04.

## Verdict

Only after the fixes below. The Turkish needs to state more precisely what the site records, whom the research does not identify, and what the YouTube app does not do. The standalone description also needs to say that the page explains how the app uses Google data.

## Findings

- **F1** (major, segment 2): The standalone description leaves the object of “kimin işlediği” implicit and replaces “how our YouTube app uses Google data” with the awkward nominal phrase “YouTube uygulamamızın Google verilerini kullanımı.”  
  Proposed fix: The Economic Node’un okurlar, aboneler ve kendisine yazan kişiler hakkında hangi bilgileri topladığı (çok az bilgi), bu bilgileri kimin işlediği ve YouTube uygulamamızın Google verilerini nasıl kullandığı.
- **F2** (major, segment 9): “Aralarından tahmin edilecek iki yanıt” makes the answers sound like things the reader must guess rather than choices for answering the question. “Sizinle ilgili hiçbir şey değil” does not clearly say that the service records nothing about the reader.  
  Proposed fix: <b>Tahmin düğmeleri.</b> Bazı çalışma sayfaları bir sonraki çalışmanın sorusunu sorar ve tahmininizi belirtmek için seçebileceğiniz iki yanıt sunar. Bir yanıta dokunursanız, aynı hizmet bu dokunuşu bir ziyaret gibi sayar. Yalnızca hangi soruda iki yanıttan hangisini seçtiğinizi kaydeder; sizinle ilgili hiçbir bilgi kaydetmez. Çerez bırakılmaz. Abone olursanız tahmininiz e-posta adresinizle ilişkilendirilmez ve biz yalnızca toplamları görürüz.
- **F3** (major, segment 12): “GitHub deposumuzun sürümlerinde” can be read as saying the files are stored in versions of the repository itself. The English refers to the repository’s GitHub Releases.  
  Proposed fix: Bölümlerin ses dosyaları, herkese açık GitHub depomuzun Sürümler (Releases) bölümünde saklanır.
- **F4** (major, segment 18): “İtiraz söz konusuysa ... ele almak” leaves the object of “ele almak” unstated. It can read as though the challenge procedure applies to the message and address, rather than to the challenge itself.  
  Proposed fix: <a href="mailto:research@theeconomicnode.com">research@theeconomicnode.com</a> adresine e-posta gönderirseniz, mesajınızı ve adresinizi yalnızca size yanıt vermek ve araştırmamıza itiraz ediyorsanız bu itirazı <a href="/challenge/">itiraz sayfamızın</a> anlattığı biçimde ele almak için kullanırız.
- **F5** (major, segment 18): “Açılan konular” is generic. The disclosure is specifically about records opened through GitHub’s Issues feature, not repository topics generally.  
  Proposed fix: <a href="https://github.com/theeconomicnode/theeconomicnode">GitHub depomuzda</a> Issues özelliği üzerinden açılan kayıtlar herkese açıktır ve GitHub’ın şartlarına tabidir.
- **F6** (critical, segment 20): “Özel şirketleri” can include publicly traded companies in Turkish, since it can mean companies in the private sector. That obscures the distinction from “halka açık şirketler.” In the same sentence, “belirlemeyiz” reads as a claim about not determining identities or addresses, whereas the contrast with naming public companies concerns what the research discloses.  
  Proposed fix: Bireylerin veya halka açık olmayan şirketlerin kimliklerini ya da herhangi bir kişi veya kuruluşun yayımlanmamış adreslerini asla açıklamayız. Halka açık şirketlerin adlarını ise kendi kamuya açık açıklamalarına dayanarak verebiliriz.
- **F7** (critical, segment 24): “Ziyaretçilerin oturum açmasını sağlamaz” says the app does not facilitate or ensure sign-in by visitors. The English specifically says the app does not sign visitors in.  
  Proposed fix: Uygulama ziyaretçiler adına oturum açmaz ve hiçbir YouTube veya Google kullanıcısı hakkında veri toplamaz, saklamaz veya paylaşmaz.

## Could not verify

Nothing listed.
