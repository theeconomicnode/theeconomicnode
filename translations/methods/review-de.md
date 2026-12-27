# Translation review: /de/methods/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-26; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `083e99180cd96d13ff30888e36b7c17c3bf07f0862afdf20a4158996ffcedba8`; 18044 tokens in, 9078 out; about $0.06.

## Verdict

Only after the fixes below. The German description omits the commitment to publish criticisms and corrections, and several passages change what a timing check, a study limitation, or a publication policy means.

## Findings

- **F1** (critical, segment 2): “Daten und Code sind offen” replaces an explicit commitment to publish data and code and omits criticisms and corrections altogether. “Vorab” adds timing not stated in this description, and “KI versucht ihn zu widerlegen” narrows the reviewers’ role to refutation.  
  Proposed fix: Wie wir Befunde zu Bitcoin prüfen: Wir schreiben jeden Test auf und versehen ihn mit einem Zeitstempel. KI-Modelle suchen nach Schwachstellen, und wir veröffentlichen Daten, Code, Kritik und Korrekturen.
- **F2** (major, segment 6): “Ihn” points back to the test, whereas the paragraph describes scrutiny of each study. “Jede Studie zu widerlegen” narrows looking for weaknesses to trying to refute the study.  
  Proposed fix: <b>Andere suchen nach Schwachstellen.</b> Jede Studie wird von separaten Prüfern auf Schwachstellen untersucht. Diese Prüfer sind KI-Modelle, keine Menschen. Wir veröffentlichen ihre Kritik und unsere Antworten zusammen mit der Studie.
- **F3** (major, segment 12): “Auf Bitcoin festhalten” is an opaque calque in this summary: it does not clearly tell a German reader that the proof is recorded on Bitcoin’s public record.  
  Proposed fix: <b>Den Test vor der Durchführung aufschreiben</b> und einen Nachweis des Plans in der Bitcoin-Blockchain festhalten.
- **F4** (major, segment 13): “Das Ergebnis mit anderen vernünftigen Entscheidungen abgleichen” says to compare a result with decisions themselves. The check is whether the result holds when other reasonable methodological choices are used.  
  Proposed fix: <b>Den Test wie festgelegt durchführen</b> und dann prüfen, ob das Ergebnis auch bei anderen vertretbaren methodischen Entscheidungen Bestand hat.
- **F5** (major, segment 14): “Ihn anfechten und neu aufbauen lassen” makes the test the object of both actions and suggests a formal appeal. The text describes scrutiny by AI reviewers and reconstruction of every chart from the released data.  
  Proposed fix: <b>Die Studie kritisch prüfen und die Grafiken neu erstellen lassen.</b> KI-Modelle suchen nach Schwachstellen in der Studie. Wir veröffentlichen ihre Kritik und unsere Antworten, und jede Grafik wird aus den veröffentlichten Daten neu erstellt.
- **F6** (major, segment 17): “Was eine Studie zu ergänzen beansprucht” makes the link sound as if it points to what the study claims to supplement, rather than what it claims to contribute.  
  Proposed fix: <a href="#adds">Welchen Beitrag eine Studie nach eigener Aussage leistet</a>
- **F7** (critical, segment 19): “Jede Antwort uns etwas lehrt” states as a fact what the English presents conditionally: any of the possible answers would teach the researchers something.  
  Proposed fix: Wir stellen jede Frage so, dass wir aus jeder möglichen Antwort etwas lernen würden: aus einem Ja, einem „Ja, aber“, einem Nein oder einem „da ist nichts“.
- **F8** (major, segment 20): “Die gesamte Aktivität der Studie” can mean the researchers’ own activity. The comparison is with all the activity covered by the study.  
  Proposed fix: So könnte ein winziger Unterschied je Transaktion selbst über die gesamte in der Studie erfasste Aktivität hinweg vernachlässigbar bleiben.
- **F9** (major, segment 22): In “Jede Studienseite erklärt, welche Prüfungen sie erhalten hat und wo sie … zurückbleibt”, “sie” points to the page. The disclosure concerns the checks the study underwent and where the study falls short.  
  Proposed fix: Auf jeder Studienseite steht, welchen Prüfungen die Studie unterzogen wurde und in welchen Punkten sie hinter dem aktuellen Verfahren zurückbleibt.
- **F10** (major, segment 23): “Vor jeder Arbeit” can mean before each task, rather than before any work on the study begins. “Anfechtung” also suggests a formal objection, not a check of whether the research question is worth pursuing.  
  Proposed fix: <b>Die Frage hinterfragen.</b> Noch bevor wir mit der Arbeit beginnen, suchen wir nach Gründen, die gegen die Frage sprechen. Ist sie falsch, uninteressant oder anderswo schon beantwortet?
- **F11** (major, segment 24): “Was wir gesucht haben” says what the researchers were looking for, not what they searched. That distinction matters for the search record.  
  Proposed fix: Wir halten fest, wo und wann wir gesucht haben.
- **F12** (critical, segment 24): “Kein Beleg” can be read as saying that the search record provides no evidence at all. The English says that it does not prove that nothing comparable exists.  
  Proposed fix: Ein Suchprotokoll beweist nicht, dass es nichts Vergleichbares gibt.
- **F13** (critical, segment 26): “Zu diesem Datum bestand” describes existence at that date. The timestamp establishes a deadline: the plan already existed by that date, not necessarily that it was created or in force on that exact date.  
  Proposed fix: Jeder kann dann überprüfen, dass der Plan spätestens an diesem Datum und damit vor den Ergebnissen vorlag.
- **F14** (major, segment 28): “Wir lassen jeden Befund … erneut laufen” treats the finding as something that can be run. The procedure is to repeat the analysis with other reasonable choices to see what happens to the finding.  
  Proposed fix: Für jeden Befund wiederholen wir die Analyse mit den anderen vertretbaren methodischen Entscheidungen, die wir hätten treffen können: mit einem anderen Zeitfenster, einer anderen Stichprobe, einer anderen Messung, einer anderen Art, die Daten zusammenzuzählen, oder einem anderen Umgang mit fehlenden Daten.
- **F15** (major, segment 30): “Anfechtung durch gesonderte Prüfer” sounds like a formal appeal. The stage described here is a critical examination by separate reviewers, not a formal challenge to the publication.  
  Proposed fix: <b>Separate Prüfer suchen nach Schwachstellen.</b>
- **F16** (major, segment 31): “Jede Kritik wird … behoben” makes the criticism itself what is fixed. The researchers fix the issue raised, reject the criticism with reasons, or record the point as a limitation.  
  Proposed fix: <b>Antworten.</b> Wir beantworten jeden Kritikpunkt: Wir beheben das beanstandete Problem, weisen den Einwand mit Begründung zurück oder nehmen den Punkt als Einschränkung auf. Die Prüfberichte und unsere Antworten werden zusammen mit der Studie veröffentlicht.
- **F17** (major, segment 33): “Was die Studie ergänzt” suggests that the authors identify something the study supplements. The check limits what they claim the study contributes.  
  Proposed fix: <b>Beitragsprüfung.</b> Wir vergleichen die vollständigen Ergebnisse mit früheren Arbeiten und beschränken unsere Aussage zum Beitrag der Studie auf das, was die Ergebnisse und Quellen stützen.
- **F18** (major, segment 35): “Oder ihr Forschungsergebnis” equates the outcome itself with a label. The sentence is about labels, including a label for the research outcome.  
  Proposed fix: Jede Studie trägt Bezeichnungen aus ihrem festgelegten Plan (etwa „gestützt“, „nicht geklärt“ oder „ausgeschlossen“) oder eine Bezeichnung für ihr Forschungsergebnis.
- **F19** (major, segment 39): “Wird irgendetwas in Bitcoin ausgepreist” does not plainly ask whether any prices are set in bitcoin. The translated title needs to convey that question without the surrounding explanation.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [Werden manche Preise in Bitcoin festgelegt, oder werden alle in Dollar festgelegt?]
- **F20** (critical, segment 39): “Ein Hinweis, kein Beleg” can rule out evidentiary value that the English explicitly allows. The amount is a clue, but it is not proof that a shop set the price.  
  Proposed fix: Ein in Dollar runder Betrag ist ein Hinweis, aber kein Beweis dafür, dass ein Geschäft diesen Preis festgelegt hat. Für den Betrag könnte es auch andere Erklärungen geben.
- **F21** (critical, segment 40): “Ein bewegter Mensch” and “Menschen, die die Hand wechseln” make people the things being moved or transferred. The example distinguishes movement of a coin from a change of owner. The first occurrence of “Coin” also lacks the required explanation, and “ausgegeben (bewegt)” does not make clear that a payment is not required.  
  Proposed fix: <b>Wird ein Bitcoin-Coin (ein einzelnes Stück Bitcoin) bewegt, wechselt er nicht unbedingt den Besitzer.</b> <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">On Bitcoin, big coins move faster, but the gap has narrowed</a> [Bei Bitcoin bewegen sich große Coins schneller, aber der Abstand ist kleiner geworden] zählt, wie oft Coins ausgegeben werden (das heißt, auf der Blockchain bewegt werden, nicht unbedingt als Zahlung). Ein Coin kann auch zwischen Wallets desselben Besitzers bewegt werden. Die Studie erfasst daher Bewegungen von Coins, keine Besitzerwechsel.
- **F22** (major, segment 41): “Dass sich beide … gemeinsam bewegten” leaves the reader to infer what moved and may suggest that both quantities rose or fell together. The reported association is between slower block arrivals and higher fees.  
  Proposed fix: <a href="/research/when-bitcoin-blocks-come-slower-fees-rise/">When bitcoin blocks come slower, fees rise</a> [Kommen Bitcoin-Blöcke langsamer, steigen die Gebühren] berichtet, dass von 2016 bis 2024 langsamer eintreffende Bitcoin-Blöcke und höhere Gebühren zusammen auftraten.
- **F23** (major, segment 43): “Ursächlich (was es bewirkt)” can mean what effect the observed event has. The English defines a causal finding as one that explains what causes the event.  
  Proposed fix: oder ursächlich (wodurch das beobachtete Geschehen zustande kommt) ist.
- **F24** (major, segment 49): “Jede Studie nennt ihre Quelle und Lizenz” points to the study’s own source and license. The disclosure is about the source and license of the external data.  
  Proposed fix: Jede Studie nennt die Quelle und die Lizenz der externen Daten und legt offen, was mit diesen Daten gemacht wurde und welche Aussagen sich darauf stützen.
- **F25** (critical, segment 49): “Private Unternehmen” can mean all private-sector companies in German, including publicly traded ones. That reading changes the scope of the privacy commitment and conflicts with the preceding permission to name public companies.  
  Proposed fix: Börsennotierte Unternehmen dürfen anhand ihrer eigenen öffentlichen Angaben genannt werden. Wir identifizieren niemals Privatpersonen oder Unternehmen, deren Anteile nicht öffentlich gehandelt werden. Wir bringen niemanden mit einer Adresse in Verbindung, die die betreffende Person oder das betreffende Unternehmen nicht selbst veröffentlicht hat.
- **F26** (major, segment 50): “Was eine Studie zu ergänzen beansprucht” misstates the subject of the heading: what the study says it contributes, not what it claims to supplement.  
  Proposed fix: Welchen Beitrag eine Studie nach eigener Aussage leistet
- **F27** (major, segment 51): “Die Literaturübersicht stützt das” makes the condition for claiming priority sound like the existence or content of a literature summary. The English requires the review of the literature to support the claim.  
  Proposed fix: Wir behaupten nur dann, die Ersten zu sein, wenn die Auswertung der einschlägigen Literatur diese Aussage stützt, und wir stellen bekannte Muster nicht als neue Entdeckungen dar.
- **F28** (major, segment 62): “Unsere Forschung anzufechten” suggests a formal or legal challenge to the research rather than the invitation to raise an objection. The glossary calls this an “Einspruch”.  
  Proposed fix: <a href="/challenge/">Einspruch gegen unsere Forschung zu erheben</a>
- **F29** (major, segment 66): “Unsere Forschung anfechten” again suggests a formal challenge and does not use the glossary’s term for the linked feedback route.  
  Proposed fix: Wir möchten wissen, was Sie anders sehen. Hier können Sie <a href="/challenge/">Einspruch gegen unsere Forschung erheben</a>.

## Could not verify

- Whether either link label in segment 8 is an official page title rather than descriptive link text. If it is a title, the glossary requires the exact English title followed by the German translation in square brackets.
- Whether the quoted heading in segment 51 and the revision label in segment 59 match the wording on the German study pages.
- Whether the labels in segment 35 match the German glossary at the linked destination; that destination’s text was not supplied.
