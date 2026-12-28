# Translation review: /hi/support/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `cd3959cdb983ab589e0b4463f67b7f36f8c582e946f12682deb76a7f04e81bd2`; 12542 tokens in, 1967 out; about $0.02.

## Verdict

Only after the fixes below. The Hindi should distinguish making a contribution from helping raise funds, identify Stripe as the receipt sender, explain the Bitcoin payment terms at first use, and preserve the distinction between research funding and findings.

## Findings

- **F1** (major, segment 2): The standalone description leaves “Lightning” unexplained, so a reader unfamiliar with Bitcoin cannot tell what the third payment option is.  
  Proposed fix: कार्ड, बिटकॉइन या Lightning (बिटकॉइन से तेज़ भुगतान का नेटवर्क) के ज़रिए बिटकॉइन की अर्थव्यवस्था पर स्वतंत्र शोध को सहयोग दें। कोई सदस्यता या विशेष पहुँच नहीं।
- **F2** (major, segment 4): “धन जुटाने में मदद करें” asks readers to help raise funds rather than to help fund the research themselves.  
  Proposed fix: एक आर्थिक प्रणाली के रूप में बिटकॉइन पर स्वतंत्र शोध के लिए आर्थिक योगदान दें। योगदान प्रकाशन का समर्थन करते हैं और उसके निष्कर्षों को प्रभावित नहीं करते।
- **F3** (major, segment 11): In “सुरक्षित चेकआउट, जो आपकी रसीद भेजता है,” the relative clause makes the checkout sound like the sender. The English identifies Stripe as the sender.  
  Proposed fix: सुरक्षित चेकआउट Stripe के प्लेटफ़ॉर्म पर होता है। Stripe आपकी रसीद भेजता है। मासिक योगदान किसी भी समय रोका जा सकता है।
- **F4** (major, segment 12): “ऑन-चेन” is unexplained at first use, so a reader unfamiliar with the term cannot tell what distinguishes this Bitcoin payment option from Lightning.  
  Proposed fix: बिटकॉइन <span>— ऑन-चेन (लेनदेन सीधे बिटकॉइन की ब्लॉकचेन पर दर्ज होता है)</span>
- **F5** (major, segment 16): The first visible use in the page body, “बिटकॉइन — Lightning,” does not explain that Lightning is a network for Bitcoin payments. Readers should not need to have seen the search description.  
  Proposed fix: बिटकॉइन <span>— Lightning (बिटकॉइन से तेज़ भुगतान का नेटवर्क)</span>
- **F6** (major, segment 20): “धन को निष्कर्षों से अलग” reads as separating money itself from the findings. The disclosure is about keeping the funding of the research separate from its findings.  
  Proposed fix: हम शोध के लिए मिलने वाली आर्थिक मदद को उसके निष्कर्षों से कैसे अलग रखते हैं: हमारी <a href="/independence/">स्वतंत्रता नीति</a>।

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [4, 20] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Yes. Segments 4 and 20 are faithful enough to publish as part of the labelled Hindi translation.

None.
