# Translation review: /de/licence/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `3e7691571d1ed7f72a3c2d08461bc75d054ce14e7fe49a06a47c9a476660aec4`; 12124 tokens in, 3373 out; about $0.03.

## Verdict

Only after the fixes below. The German needs to state the reuse permissions and attribution requirements directly, make clear that the MIT notice must accompany the relevant copies, and distinguish a permission the licenses do not grant from an outright prohibition.

## Findings

- **F1** (major, segment 2): “wiederverwenden können” describes what readers can do rather than what the licenses permit. The standalone description should state the permission directly.  
  Proposed fix: Wie Sie die Forschung von The Economic Node wiederverwenden dürfen: Text und Diagramme unter CC BY 4.0, Code unter MIT, Datensätze unter CC0 1.0.
- **F2** (major, segment 4): “Sie können sie kostenlos kopieren” leaves the permission implicit. “You may” expressly permits copying, sharing and building on the research, including for commercial purposes.  
  Proposed fix: Sie dürfen sie kostenlos kopieren, teilen und darauf aufbauen, auch um Geld zu verdienen.
- **F3** (major, segment 10): “Nennen Sie The Economic Node” asks readers to mention the project without specifying that it must be credited as the source.  
  Proposed fix: Nennen Sie The Economic Node als Quelle, verlinken Sie die Studie und ihre Lizenz und geben Sie an, wenn Sie etwas geändert haben.
- **F4** (critical, segment 13): “bei umfangreichen Kopien … den … Hinweis bei[behalten]” does not clearly require the notice to accompany the copies. “Umfangreich” can also be read as referring to absolute size rather than to how much of the code is copied.  
  Proposed fix: Fügen Sie den Urheberrechts- und Lizenzhinweis Kopien des gesamten Codes oder wesentlicher Teile davon bei.
- **F5** (major, segment 15): “public domain dedication” is left in English. It is an explanation of CC0, not part of the fixed name “CC0 1.0 Universal”, and German readers may miss what it means.  
  Proposed fix: <a href="https://creativecommons.org/publicdomain/zero/1.0/">CC0 1.0 Universal (Freigabe als gemeinfrei)</a>
- **F6** (major, segment 17): “So nennen Sie uns” reads as a heading about what to call the project, not how to credit it when reusing its work.  
  Proposed fix: So geben Sie uns als Quelle an
- **F7** (major, segment 20): “unterstützen” can be read as providing practical or financial support. “Endorse” also covers publicly backing the reader or approving their use, even if no assistance is provided.  
  Proposed fix: Bitte erwecken Sie nicht den Eindruck, dass wir hinter Ihnen stehen oder Ihre Nutzung unserer Arbeit gutheißen.
- **F8** (critical, segment 23): “die Lizenzen erlauben nicht” can read as a prohibition. The English says only that the licenses themselves grant no permission to use the name and design as the reader’s own branding.  
  Proposed fix: <b>Unser Name.</b> „The Economic Node“ und das Design der Website kennzeichnen uns; die Lizenzen räumen Ihnen kein Recht ein, beides für Ihren eigenen Markenauftritt zu verwenden.
- **F9** (major, segment 25): “Die öffentliche Forschung” can mean publicly funded or public-sector research. Here “public” refers to the project’s publicly accessible research.  
  Proposed fix: Die öffentlich zugängliche Forschung sowie die Daten und der Code, die zu ihrer Reproduktion nötig sind, bleiben kostenlos.

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [2, 4, 10, 17, 23] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fix below. The German should make clear that the licenses do not grant permission to use the name or site design as part of the reader’s own branding, not just as their own mark.

- **F10** (major, segment 23): “als Ihre eigene Marke” can be read as referring only to use as the reader’s own mark. “As your own branding” also covers using the name or design as part of the reader’s own visual or brand identity.  
  Proposed fix: <b>Unser Name.</b> „The Economic Node“ und das Design der Website kennzeichnen uns; die Lizenzen geben Ihnen nicht das Recht, den Namen oder das Design als Teil Ihres eigenen Markenauftritts zu verwenden.
