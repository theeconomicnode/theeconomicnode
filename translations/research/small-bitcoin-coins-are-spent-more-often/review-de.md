# Translation review: /de/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `a3d32b5bf63fa1780aec153aabd48679cbab496677f2299d5dbf0697c7909e4e`; 38095 tokens in, 10282 out; about $0.09.

## Verdict

Only after the fixes below. The title blurs the distinction between how often small coins move and how much Bitcoin moves overall, and the description drops the same-age comparison. Several chart labels also obscure what was compared. The German should make those distinctions clear without strengthening the findings.

## Findings

- **F1** (critical, segment 1): “Kleine Coins häufiger ausgegeben, Bitcoin insgesamt weniger” omits “bitcoin” from the first clause and lets “häufiger ausgegeben” carry over to the second. The first clause is about frequency; the second is about the amount of Bitcoin moved.  
  Proposed fix: Kleine Bitcoin-Coins werden häufiger bewegt; insgesamt wird weniger Bitcoin bewegt.
- **F2** (critical, segment 2): “häufiger ausgegeben als 2013-16” drops the same-age comparison. “Insgesamt wird weniger ausgegeben” does not name Bitcoin, and “wie viel davon ältere Coins erklären” omits “just” in the question about aging alone.  
  Proposed fix: Kleine Bitcoin-Coins (unter 0,01 BTC) werden häufiger ausgegeben als gleich alte Coins in den Jahren 2013–16. Insgesamt wird weniger Bitcoin ausgegeben; wie viel dieses Rückgangs allein auf ältere Coins zurückgeht, ist ungeklärt.
- **F3** (critical, segment 4): “bewegen sich häufiger, Bitcoin insgesamt weniger” invites the reader to carry “häufiger” into the second clause. That clause concerns a smaller amount moved, not simply less frequent movement.  
  Proposed fix: Kleine Bitcoin-Coins werden häufiger bewegt; insgesamt wird weniger Bitcoin bewegt.
- **F4** (major, segment 30): “Hohl: 2026” does not identify what is hollow. The English is a chart key for unfilled markers.  
  Proposed fix: Nicht ausgefüllte Punkte: 2026.
- **F5** (major, segment 64): “die reine Alterungsprognose fällt” reads as a forecast of aging. The line shows the hypothetical spending rate implied by aging alone.  
  Proposed fix: Die allein aus der Alterung abgeleitete Umschlagsrate fällt von 0,79 auf 0,60.
- **F6** (major, segment 69): “die reine Alterungsprognose fällt” reads as a forecast of aging rather than a spending rate calculated under the aging-only assumption.  
  Proposed fix: Die allein aus der Alterung abgeleitete Umschlagsrate fällt von 0,79 auf 0,60.
- **F7** (major, segment 73): “Hohl: 2026 (beschreibend)” fails to identify the unfilled chart markers.  
  Proposed fix: Nicht ausgefüllte Punkte: 2026 (nur zur Beschreibung).
- **F8** (major, segment 74): “gleiche Alter” is not an intelligible label for the second comparison, and “die Ausgaben je Alter” can be read as absolute spending amounts rather than rates within age groups.  
  Proposed fix: Die schwarze Linie zeigt den zweiten Vergleich: Die Altersverteilung der Coins bleibt auf dem Stand von 2013–16, während sich die Ausgaberaten in den einzelnen Altersgruppen ändern können.
- **F9** (major, segment 82): “Halbwegs-Schwelle” does not clearly identify the dashed line as the threshold at half of the slowdown.  
  Proposed fix: Die Schwelle bei der Hälfte des Rückgangs ist als gestrichelte Linie eingezeichnet.
- **F10** (major, segment 84): “Erste 3 Monate getrennt” can refer to calendar months or suggest that each month is treated separately. The label refers to a single age group for coins younger than 3 months.  
  Proposed fix: Coins unter 3 Monaten als eigene Altersgruppe
- **F11** (major, segment 85): “Erste 6 Monate getrennt” does not say that the months refer to coin age or that coins younger than 6 months form one group.  
  Proposed fix: Coins unter 6 Monaten als eigene Altersgruppe
- **F12** (major, segment 88): “Halbwegs-Schwelle” does not clearly identify the dashed line as the threshold at half of the slowdown.  
  Proposed fix: Die Schwelle bei der Hälfte des Rückgangs ist als gestrichelte Linie eingezeichnet.
- **F13** (major, segment 90): “Erste 3 Monate getrennt” can be read as a split by calendar month rather than as one group of coins younger than 3 months.  
  Proposed fix: Coins unter 3 Monaten als eigene Altersgruppe
- **F14** (major, segment 91): “Erste 6 Monate getrennt” can be read as a split by calendar month rather than as one group of coins younger than 6 months.  
  Proposed fix: Coins unter 6 Monaten als eigene Altersgruppe
- **F15** (major, segment 96): “Bei zusammengefassten ersten sechs Monaten” can sound as though the first six months of the observation period were pooled. This comparison pools coins by age, not observation months.  
  Proposed fix: Wenn Coins unter sechs Monaten eine eigene Altersgruppe bilden, sind es 47 % bis 51 %.
- **F16** (major, segment 143): “nicht als deren überwiegender Teil geklärt” obscures the distinction between the stated contribution of older coins and the unresolved question of whether they explain most of the decline.  
  Proposed fix: Beim bereits vorhandenen Bitcoin erklärt die Alterung der Coins einen Teil des Rückgangs. Ob sie den überwiegenden Teil erklärt, ist ungeklärt.
- **F17** (major, segment 163): The construction “wie die häufigeren Ausgaben kleiner Coins, als ihr Alter erwarten lässt” breaks the comparison. The question is whether the turnover rise and the higher-than-age-predicted spending frequency reflect the same change.  
  Proposed fix: Beruht der Anstieg des Umschlags in den kleinsten Coin-Größenklassen nach 2022 auf derselben Veränderung wie der Befund, dass kleine Coins häufiger ausgegeben werden, als aufgrund ihres Alters zu erwarten wäre? <span class="muted">Mit <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins move faster, but the gap has narrowed</a> [Große Bitcoin-Coins bewegen sich schneller, aber der Abstand ist kleiner geworden].</span>
- **F18** (major, segment 178): “reine Alterungsprognose M” can be read as a prediction of how the stock will age. M is a prediction of spending velocity given the quarter’s observed age mix and the reference hazards.  
  Proposed fix: einer allein aus der Alterung abgeleiteten Umschlagsrate M (Altersverteilung dieses Quartals × H)
- **F19** (major, segment 221): Placing “(8+ Jahre in der primären Basis)” immediately after “des nächstjüngeren Bands” can make the oldest band sound like the younger donor band. It is the band that borrows the hazard. The English parenthesis is also ambiguous in isolation.  
  Proposed fix: Ein Altersband mit weniger als 0,5 % des Basisbestands übernimmt den Hazard des nächstjüngeren Bands. In der primären Basisperiode betrifft das die Altersgruppe ab 8 Jahren.
- **F20** (major, segment 228): “externe KI-Methodenprüfung” can be read as a review of AI methods. The disclosure says that AI carried out an external review of the study’s methods.  
  Proposed fix: Eine externe KI-Prüfung der Studienmethoden
- **F21** (major, segment 281): “gegnerische Glaubwürdigkeitsprüfung” suggests a review by an opponent rather than an adversarial approach used by the authors’ own AI agents. The later label “Gutachteraudit R1, R2” also drops the qualification that the review was only referee-style.  
  Proposed fix: Use “eine Glaubwürdigkeitsprüfung aus kritischer Gegenperspektive” for the first phrase and “Prüfung im Stil eines Gutachtens R1, R2” for the later label.
- **F22** (major, segment 285): “Begriffe und Daten für Leser werden aus dem Änderungsprotokoll erzeugt” says that both terminology and dates are generated from the log. The entry describes clearer terms for readers and a revision date taken from the log; “Daten” also leaves dates open to being read as data.  
  Proposed fix: <span class="muted">Grund: Website-Audit, Entscheidung des Gründers vom 13. Dezember 2026: verständliche Begriffe für Leser und Datumsangaben aus dem Änderungsprotokoll.</span>
- **F23** (major, segment 289): “die Aussage der exakten Zugehörigkeit zum Quartalsbeginn” does not clearly say what claim was withdrawn: that the study had determined exactly which outputs were already present at quarter start.  
  Proposed fix: ersetzt die Aussage, es sei exakt bestimmt worden, welche Outputs zu Quartalsbeginn bereits vorhanden waren, durch eine Erläuterung der Validierungsgrenzen
- **F24** (major, segment 301): The two historical headlines are quoted only in English. This leaves German readers unable to follow the wording change and omits the required bracketed translations for titles of the project’s own pages.  
  Proposed fix: Überschrift von „Small bitcoin coins are spent more often, while spending from existing bitcoin has slowed“ [Kleine Bitcoin-Coins werden häufiger ausgegeben, während die Ausgaberate des bereits vorhandenen Bitcoin gesunken ist] auf „Small coins move more, while bitcoin as a whole moves less“ [Kleine Coins werden häufiger bewegt, insgesamt wird weniger Bitcoin bewegt] gekürzt.
- **F25** (critical, segment 317): “die Zeit, die jemand ihn gehalten hat” makes the limitation about holding that particular coin. The English is about how long a person held Bitcoin, which may include holding it across changes of outputs.  
  Proposed fix: Das Alter eines Coins zeigt nicht, wie lange jemand Bitcoin gehalten hat.
- **F26** (major, segment 322): “jeder Output” uses the study’s term for a transaction output. Here “output” means a generated file whose byte-for-byte reproducibility is being reported.  
  Proposed fix: und alle erzeugten Dateien lassen sich Byte für Byte identisch reproduzieren.

## Could not verify

- In segment 100, the English phrase “more than all the bitcoin ever created” could attach to the 352,633 BTC or to each total. The German takes it to refer to each total, as supported by segments 178, 228 and 289.
- In segment 193, the English wording appears to attribute the move from 0.74 to 0.54 to using bin-start dating instead of exact quarter-start data, while segments 199–200 and 273–274 assign those values to the methods in the opposite order. The German follows the local English wording; the authors should confirm the intended direction before it is changed.
