# Translation review: /de/work-with-us/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-27; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `b0ecb587cfe51c0a14bd6d2bc56b5ef14d5a02328d61e373294083c9acf96669`; 17770 tokens in, 7628 out; about $0.06.

## Verdict

Only after the fixes below. The translation changes what the multi-key-lock result measures, blurs the delivery-day and weekday definitions, and alters several terms about pricing and confidentiality. Some wording also makes recorded Bitcoin movements sound like payments or actions taken by the coins themselves.

## Findings

- **F1** (major, segment 2): “Eine Untersuchung der öffentlichen Blockchain” makes the blockchain the subject of the investigation rather than its source of evidence, and omits that the investigation is original.  
  Proposed fix: Beauftragen Sie eine eigenständige Untersuchung auf Grundlage von Daten aus der öffentlichen Blockchain.
- **F2** (major, segment 12): At first use, “dem Ausgeben von Bitcoin” reads as spending money on purchases. It lacks the required explanation that spending here means movement on the blockchain, not necessarily payment.  
  Proposed fix: etwa zu Gebühren, zum Ausgeben von Bitcoin (also zu Bewegungen auf der Blockchain, nicht unbedingt zu Zahlungen), zum Angebot oder zur Marktstruktur.
- **F3** (major, segment 14): “Was die Belege … verfehlen” suggests that the evidence misses a target, not that some things are absent from what it captures. The English distinguishes those omissions from what the evidence cannot show.  
  Proposed fix: und sagen Ihnen, welche Aussagen die Belege stützen, was sie nicht erfassen und was sich anhand dieser Belege nicht zeigen lässt.
- **F4** (major, segment 19): “Werden gesondert angeboten” says the work is offered separately but does not say that it gets a separate price quote.  
  Proposed fix: Für größere oder ungewöhnliche Projekte sowie für Arbeiten mit vertraulichen Kundendaten erstellen wir ein separates Preisangebot.
- **F5** (critical, segment 21): “Werktage” can include Saturdays in German. The quoted turnaround is in business days.  
  Proposed fix: 1.000 $ · 2 bis 3 Geschäftstage
- **F6** (major, segment 25): “Zurücksetzen der Schwierigkeit” suggests a return to an earlier or default setting. The question refers to Bitcoin’s scheduled mining difficulty adjustment.  
  Proposed fix: vor der Anpassung der Mining-Schwierigkeit
- **F7** (critical, segment 26): “Werktags” can include Saturday, so the two groups being compared can overlap. The English compares Monday through Friday with the weekend.  
  Proposed fix: <span class="who">Unternehmen</span>„Waren die Bitcoin-Gebühren in den letzten zwei Jahren von Montag bis Freitag höher als am Wochenende?“
- **F8** (critical, segment 29): “Werktage” can include Saturdays in German. The quoted turnaround is in business days.  
  Proposed fix: 2.500 $ · 4 bis 5 Geschäftstage
- **F9** (major, segment 33): “Verwenden größere Coins … häufiger” makes coins the users of the locks and can suggest repeated use. The question is whether a larger coin is more likely to have a multi-key lock.  
  Proposed fix: <span class="who">Unternehmen</span>„Weisen größere Bitcoin-Coins (einzelne Stücke Bitcoin) häufiger Sperren mit mehreren Schlüsseln auf, und wie hat sich dieser Zusammenhang verändert?“
- **F10** (major, segment 34): At the end of the German question, “sowohl in ausgelasteten als auch in ruhigen Zeiten” can describe when blocks arrive more slowly. In English it describes the two settings in which the question asks whether fees rise.  
  Proposed fix: <span class="who">Analyst</span>„Steigen die Gebühren sowohl in ausgelasteten als auch in ruhigen Zeiten, wenn die Blöcke von Bitcoin (Zahlungsbündel) langsamer eintreffen?“
- **F11** (major, segment 35): “Überweisungen” suggests bank-style payments to a recipient. “Transfers” does not establish that the movements were payments.  
  Proposed fix: <span class="who">Politischer Entscheidungsträger</span>„Ist der Anteil der Bitcoin-Transfers mit kleinen Beträgen an allen Bitcoin-Transfers seit 2020 gestiegen oder gesunken?“
- **F12** (critical, segment 37): “Werktage” can include Saturdays in German. The quoted turnaround is in business days.  
  Proposed fix: Ab 5.000 $ · 7 bis 10 Geschäftstage
- **F13** (major, segment 41): “Entsprechen … eher” can be read as asking which currency yields exact round matches more often. The English asks how closely the amounts line up with round values.  
  Proposed fix: <span class="who">Forschende</span>„Liegen Bitcoin-Beträge näher an runden Dollarbeträgen als an runden Beträgen in anderen Währungen?“
- **F14** (critical, segment 42): “Halbiert” adds a quantitative claim about the size of the reduction. The English says “cuts,” without specifying the size of the cut.  
  Proposed fix: <span class="who">Fonds</span>„Bitcoin kürzt etwa alle vier Jahre die Blocksubvention (neue Bitcoin), die an Miner gezahlt wird. In wie vielen vergangenen Jahren hätten Gebühren die nächste Kürzung ausgeglichen?“
- **F15** (major, segment 45): “Eine beauftragte Forschungsfrage” makes the question itself sound like the commissioned item. The example is of a question for a commissioned investigation.  
  Proposed fix: Beispielbericht · Beispiel für eine Forschungsfrage in der Auftragsforschung
- **F16** (major, segment 46): “Verwenden größere Bitcoin-Coins häufiger” can suggest how often coins use the arrangements rather than how likely a larger coin is to have one.  
  Proposed fix: <strong>„Weisen größere Bitcoin-Coins häufiger komplexere Schlüsselanordnungen auf, und wie verändert sich dieser Zusammenhang im Zeitverlauf?“</strong>
- **F17** (major, segment 47): “Beim Ausgeben (Bewegen)” does not clearly say that the study observes a coin when it is moved on the blockchain. A reader could take “Ausgeben” to limit the sample to payments.  
  Proposed fix: Die Studie untersucht einzelne Coins, wenn sie ausgegeben werden (das heißt: auf der Blockchain bewegt werden, nicht unbedingt als Zahlung), nicht die Eigentümer oder die Gesamtbestände.
- **F18** (critical, segment 49): “Stiegen Sperren mit mehreren Schlüsseln” reads as an increase in the number of locks. The result is about the share of coins with such a lock at different coin sizes.  
  Proposed fix: Mit zunehmender Coin-Größe, gemessen in Bitcoin, stieg der Anteil der Coins, die eine Sperre mit mehreren Schlüsseln aufwiesen, bis zu einer Größe von etwa 1 Bitcoin an und blieb darüber ungefähr gleich.
- **F19** (critical, segment 64): “Vertrauliche Daten des Kunden” omits “supplied by the client.” The source of the data is part of the condition for keeping the report and findings private.  
  Proposed fix: Stützt sich eine Untersuchung wesentlich auf vertrauliche Daten, die der Kunde bereitgestellt hat, bleiben der Bericht und seine Befunde privat.
- **F20** (critical, segment 64): “Der Kunde kann den Fall nicht ändern” sounds as though the client cannot change the circumstances. The restriction is that the client cannot switch the agreed publication or confidentiality route after seeing the findings.  
  Proposed fix: Wir entscheiden, welche der beiden Regelungen gilt, und halten das im schriftlichen Auftragsumfang fest, bevor wir Daten annehmen. Nachdem der Kunde die Befunde gesehen hat, kann er nicht mehr zur anderen Regelung wechseln.
- **F21** (critical, segment 68): “Buchhaltungsberatung” narrows the disclaimer to bookkeeping. The English excludes advice on accounting more broadly.  
  Proposed fix: Wir bieten keine Anlage- oder Rechtsberatung und keine Beratung zu Fragen des Rechnungswesens oder der Sicherheit an.
- **F22** (major, segment 95): “Analyse auf der Blockchain” can mean the analysis itself is performed on the blockchain. The row describes analysis of data recorded there.  
  Proposed fix: Analyse von Daten auf der Blockchain
- **F23** (critical, segment 104): “Bestätigungsurteil” narrows “an assurance” to a formal opinion, while “Buchhaltungsberatung” narrows “accounting advice” to bookkeeping advice. Both changes narrow the disclaimer.  
  Proposed fix: Diese Arbeit ist weder eine Prüfung noch eine Zertifizierung, eine Zusicherung oder ein Rating. Sie umfasst keine Anlage- oder Rechtsberatung und keine Beratung zu Fragen des Rechnungswesens oder der Sicherheit.

## Could not verify

- Segment 63: The final English sentence does not unambiguously say whether “publicly” also qualifies “cite the work.” The earlier sentence explicitly requires public citation or use to trigger immediate publication.
