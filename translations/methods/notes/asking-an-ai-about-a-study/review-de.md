# Translation review: /de/methods/notes/asking-an-ai-about-a-study/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `4cbb4fa460e19a8cbf06b1ab6020ee60e34a83159d8d2a826f2f91379a063412`; 16883 tokens in, 3846 out; about $0.07.

## Verdict

Only after the fixes below. The German description makes the reliability of AI answers sound guaranteed, and the instructions blur the distinction between searching the web and opening web pages.

## Findings

- **F1** (critical, segment 2): “Antworten bleiben studientreu” reads as an unconditional assurance. The English presents keeping answers faithful to the study as part of how the reader uses the AI, not as a guarantee.  
  Proposed fix: Lassen Sie sich eine Bitcoin-Studie von einer KI so erklären, wie es für Sie passt. Stellen Sie Fragen, erkunden Sie die Daten und suchen Sie selbst nach neuen Erkenntnissen. Achten Sie dabei darauf, dass die Antworten bei dem bleiben, was die Studie aussagt.
- **F2** (major, segment 21): In “oder <b>Copy prompt</b> (Prompt kopieren) und fügen Sie ihn … ein”, the paste instruction can read as applying to both options, and “ihn” has no clear antecedent outside the button label. Pasting is the alternative to opening a conversation in ChatGPT or Claude.  
  Proposed fix: Wählen Sie ChatGPT oder Claude, um ein neues Gespräch mit einer bereits ausgefüllten Startnachricht zu öffnen. Alternativ wählen Sie <b>Copy prompt</b> (Prompt kopieren) und fügen den kopierten Text in einen beliebigen anderen Assistenten ein.
- **F3** (major, segment 31): “Nicht im Web suchen können” refers to web search. The English refers to models that cannot browse web pages, which matters when deciding whether sending a link is enough.  
  Proposed fix: Die flexibelste Methode funktioniert mit jedem Assistenten, auch mit Open-Weight-Modellen, die lokal mit kostenlosen Werkzeugen laufen und von denen viele keine Webseiten aufrufen können:
- **F4** (critical, segment 35): “Ob das Modell im Web suchen kann” weakens the claim about the attached-file method: the English says it does not require the model to browse the web at all, not merely that it does not require web search.  
  Proposed fix: Da Sie die Datei zusammen mit Ihrer Frage bereitstellen, stützt sich die Antwort auf die Datei und nicht darauf, woran sich das Modell erinnert. Dabei spielt es keine Rolle, ob das Modell Webseiten aufrufen kann oder ob ein Dienst online bleibt.
- **F5** (major, segment 43): “Dollar-Rundung” can be read as an act of rounding amounts. The question is about the observed pattern of amounts being round when expressed in dollars, not about anyone rounding them.  
  Proposed fix: „Warum zeigt das Ergebnis zu Beträgen, die in Dollar ausgedrückt rund sind, nicht, dass Preise in Dollar festgelegt werden?“

## Could not verify

- Whether the German interface labels match the labels displayed on the localized study pages.
- The Python script and the example answer referred to in segments 50–52 were not supplied, so the stated output could not be checked against them.
