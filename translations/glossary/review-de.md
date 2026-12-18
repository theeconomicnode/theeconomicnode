# Translation review: /de/glossary/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `b5b92534e2a18023062dc4c1d94ccc0ce156315da8199f5c0cc4afc6d3068e93`; 22622 tokens in, 9701 out; about $0.07.

## Verdict

Only after the fixes below. The translation needs corrections to how several measures are calculated and interpreted, as well as to labels that could lead readers to confuse spending with issuance or a citation with a quotation.

## Findings

- **F1** (major, segment 1): “Operative Definitionen” suggests practical or organizational definitions rather than definitions that specify how a measure is constructed.  
  Proposed fix: Operationale Definitionen von TEN
- **F2** (major, segment 2): “Genau wie wir zählen” leaves out what is counted and does not clearly connect the counting rules or limitations to the measures.  
  Proposed fix: In einfacher Sprache erklären wir, was unsere Bitcoin-Messgrößen und Schlüsselbegriffe bedeuten, wie wir die Messgrößen genau ermitteln, welche Einschränkungen gelten und wie Sie jeden Eintrag zitieren können.
- **F3** (major, segment 4): “Operative Definitionen” does not convey the research sense of “operational definitions.”  
  Proposed fix: Operationale Definitionen von TEN
- **F4** (major, segment 5): In “wie wir sie zählen,” “sie” can refer to the measures and key words themselves, making the sentence sound as though the project counts glossary terms.  
  Proposed fix: In einfacher Sprache erklären wir, was unsere Messgrößen und Schlüsselbegriffe bedeuten und wie wir die Messgrößen genau ermitteln. Jeden Eintrag können Sie über seinen Link zitieren.
- **F5** (major, segment 6): “Nie an Ort und Stelle geändert” can mean never changed on the spot. The source says an existing version is never overwritten.  
  Proposed fix: Die Formulierung einer Messgröße wird in einer bestehenden Version nie geändert: Eine geänderte Definition wird als neue, datierte Version in unserem <a href="/methods/measures/">Register der Messgrößen</a> veröffentlicht.
- **F6** (major, segment 18): “Neuziehen von Abschnitten der Geschichte” does not clearly convey that the interval is constructed by resampling stretches of historical data.  
  Proposed fix: In unseren Studien ist das der Bereich der Werte, die mit den Daten vereinbar sind. Wir bestimmen ihn durch wiederholte Stichprobenziehung, bei der jeweils ganze Zeitabschnitte aus den historischen Daten gezogen werden. Das bedeutet nicht, dass der wahre Wert mit einer Wahrscheinlichkeit von 95 % in diesem Bereich liegt.
- **F7** (major, segment 24): “Zitat kopieren” suggests copying the wording of the definition; the button copies a bibliographic citation.  
  Proposed fix: Zitierangabe kopieren
- **F8** (major, segment 26): “Ausgaberate” can mean the rate at which coins are issued, whereas this measure concerns spending existing coins.  
  Proposed fix: Altersstandardisierte Ausgabenrate
- **F9** (major, segment 27): “Ausgaberate” in the link label can be read as issuance rather than spending.  
  Proposed fix: Link zur altersstandardisierten Ausgabenrate
- **F10** (major, segment 29): “Eine Ausgaberate” can be read as an issuance rate rather than a spending rate.  
  Proposed fix: Eine Ausgabenrate
- **F11** (major, segment 39): “Zitat kopieren” labels the copied citation as a quotation.  
  Proposed fix: Zitierangabe kopieren
- **F12** (major, segment 54): “Zitat kopieren” labels the copied citation as a quotation.  
  Proposed fix: Zitierangabe kopieren
- **F13** (critical, segment 61): “Der natürliche Logarithmus des Tageshöchstkurses geteilt durch den Tagestiefstkurs” can be read as taking the log of the high first, then dividing by the low. The 0.03 threshold applies to the log of the ratio.  
  Proposed fix: Ein UTC-Tag, an dem der natürliche Logarithmus des Verhältnisses von Tageshöchstkurs zu Tagestiefstkurs (Kraken XBTUSD) höchstens 0,03 beträgt. Der Preis bewegte sich also um etwa 3 % oder weniger.
- **F14** (major, segment 67): “Preist jemand in Bitcoin?” uses “preisen,” which ordinarily means to praise, rather than asking whether anyone sets prices in Bitcoin.  
  Proposed fix: [Legt jemand Preise in Bitcoin fest?]
- **F15** (major, segment 69): “Zitat kopieren” labels the copied citation as a quotation.  
  Proposed fix: Zitierangabe kopieren
- **F16** (major, segment 81): “Zitat kopieren” labels the copied citation as a quotation.  
  Proposed fix: Zitierangabe kopieren
- **F17** (major, segment 89): The inline formula replaces “100,000,000” and “10,000” with dot-grouped literals. The instruction to preserve inline code verbatim takes precedence over German number formatting.  
  Proposed fix: <code class="f">value_sats × close_usd ÷ 100,000,000, classed &lt;100, 100–10,000, &gt;10,000</code>
- **F18** (major, segment 93): “Preist jemand in Bitcoin?” does not convey the setting of prices in Bitcoin.  
  Proposed fix: [Legt jemand Preise in Bitcoin fest?]
- **F19** (major, segment 95): “Zitat kopieren” labels the copied citation as a quotation.  
  Proposed fix: Zitierangabe kopieren
- **F20** (major, segment 109): “Zitat kopieren” labels the copied citation as a quotation.  
  Proposed fix: Zitierangabe kopieren
- **F21** (critical, segment 120): “Kein Anzeichen, dass sie darauf reagieren” broadens the finding to no sign of any response. “No sign they act on it” concerns acting on the temptation.  
  Proposed fix: [Die Anpassung der Mining-Schwierigkeit bei Bitcoin bringt Miner in Versuchung. Keine Anzeichen dafür, dass sie der Versuchung nachgeben]
- **F22** (major, segment 122): “Zitat kopieren” labels the copied citation as a quotation.  
  Proposed fix: Zitierangabe kopieren
- **F23** (major, segment 127): “Gesperrt” can suggest that running the test is blocked. The protocol is locked against changes before the test is run.  
  Proposed fix: Der Test wird vor seiner Durchführung schriftlich festgelegt und gegen Änderungen gesperrt.
- **F24** (critical, segment 133): “Kein Anzeichen, dass sie darauf reagieren” refers to any response rather than acting on the temptation.  
  Proposed fix: [Die Anpassung der Mining-Schwierigkeit bei Bitcoin bringt Miner in Versuchung. Keine Anzeichen dafür, dass sie der Versuchung nachgeben]
- **F25** (major, segment 135): “Zitat kopieren” labels the copied citation as a quotation.  
  Proposed fix: Zitierangabe kopieren
- **F26** (critical, segment 148): “Kein Anzeichen, dass sie darauf reagieren” refers to any response rather than acting on the temptation.  
  Proposed fix: [Die Anpassung der Mining-Schwierigkeit bei Bitcoin bringt Miner in Versuchung. Keine Anzeichen dafür, dass sie der Versuchung nachgeben]
- **F27** (major, segment 150): “Zitat kopieren” labels the copied citation as a quotation.  
  Proposed fix: Zitierangabe kopieren
- **F28** (critical, segment 154): “Nach vorn geschoben” can mean moved to an earlier time in German. The measure concerns how much later the recorded time is than it otherwise would be.  
  Proposed fix: Um wie viel der aufgezeichnete Zeitpunkt des letzten Blocks später liegt, als er sonst läge.
- **F29** (critical, segment 162): “Kein Anzeichen, dass sie darauf reagieren” refers to any response rather than acting on the temptation.  
  Proposed fix: [Die Anpassung der Mining-Schwierigkeit bei Bitcoin bringt Miner in Versuchung. Keine Anzeichen dafür, dass sie der Versuchung nachgeben]
- **F30** (major, segment 164): “Zitat kopieren” labels the copied citation as a quotation.  
  Proposed fix: Zitierangabe kopieren
- **F31** (major, segment 166): “Bei Ausgabe” can mean at issuance. The title refers to the age of a coin when it is spent.  
  Proposed fix: Mittleres Alter beim Ausgeben
- **F32** (major, segment 167): “Bei Ausgabe” in the link label can be understood as at issuance rather than at spending.  
  Proposed fix: Link zum mittleren Alter beim Ausgeben
- **F33** (critical, segment 169): “Im Moment ihrer Ausgabe” can place the measurement at issuance instead of at the moment the coins are spent.  
  Proposed fix: Wie alt Coins im Durchschnitt sind, wenn sie ausgegeben werden.
- **F34** (critical, segment 171): “Blockhöhe bei der Ausgabe” can identify the issuance block. The first height in the subtraction is the block height at spending, not at creation.  
  Proposed fix: Für jeden Coin, der in einer Periode verbraucht wurde, ziehen wir von der Blockhöhe, bei der er ausgegeben wurde, die Blockhöhe ab, bei der er erzeugt wurde. Die Differenz teilen wir durch 144 (Blöcke pro Tag). Jeder Coin wird gleich gewichtet.
- **F35** (major, segment 179): “Zitat kopieren” labels the copied citation as a quotation.  
  Proposed fix: Zitierangabe kopieren
- **F36** (major, segment 188): “1.000” replaces the source literal “1,000” inside inline code that must remain unchanged.  
  Proposed fix: <code class="f">count(amount mod 1,000 sats = 0) ÷ counted outputs</code>
- **F37** (major, segment 192): “Preist jemand in Bitcoin?” does not convey the setting of prices in Bitcoin.  
  Proposed fix: [Legt jemand Preise in Bitcoin fest?]
- **F38** (major, segment 194): “Zitat kopieren” labels the copied citation as a quotation.  
  Proposed fix: Zitierangabe kopieren
- **F39** (major, segment 200): “Coins unter 10.000 sats können nicht erfüllen” leaves the eligibility rule grammatically incomplete.  
  Proposed fix: Coins unter 10.000 sats können dieses Kriterium nicht erfüllen.
- **F40** (major, segment 202): “10.000” replaces the source literal “10,000” inside inline code that must remain unchanged.  
  Proposed fix: <code class="f">count(amount mod 10,000 sats = 0) ÷ counted outputs</code>
- **F41** (major, segment 206): “Preist jemand in Bitcoin?” does not convey the setting of prices in Bitcoin.  
  Proposed fix: [Legt jemand Preise in Bitcoin fest?]
- **F42** (major, segment 208): “Zitat kopieren” labels the copied citation as a quotation.  
  Proposed fix: Zitierangabe kopieren
- **F43** (major, segment 220): “Preist jemand in Bitcoin?” does not convey the setting of prices in Bitcoin.  
  Proposed fix: [Legt jemand Preise in Bitcoin fest?]
- **F44** (major, segment 222): “Zitat kopieren” labels the copied citation as a quotation.  
  Proposed fix: Zitierangabe kopieren
- **F45** (major, segment 231): “Preist jemand in Bitcoin?” does not convey the setting of prices in Bitcoin.  
  Proposed fix: [Legt jemand Preise in Bitcoin fest?]
- **F46** (major, segment 233): “Zitat kopieren” labels the copied citation as a quotation.  
  Proposed fix: Zitierangabe kopieren
- **F47** (major, segment 237): “Unsere wichtigsten Zahlen zu runden Beträgen verwenden diese” makes the relationship unclear: the main figures are calculated using these transactions.  
  Proposed fix: Unsere wichtigsten Kennzahlen zu runden Beträgen beruhen auf solchen Transaktionen.
- **F48** (major, segment 243): “Preist jemand in Bitcoin?” does not convey the setting of prices in Bitcoin.  
  Proposed fix: [Legt jemand Preise in Bitcoin fest?]
- **F49** (major, segment 245): “Zitat kopieren” labels the copied citation as a quotation.  
  Proposed fix: Zitierangabe kopieren
- **F50** (major, segment 257): “Zitat kopieren” labels the copied citation as a quotation.  
  Proposed fix: Zitierangabe kopieren
- **F51** (critical, segment 265): “Legen sie nachträglich fest” asserts that the threshold was decided after the fact. The English says it was stated after the fact and that this timing was disclosed.  
  Proposed fix: Einige ältere Protokolle nennen die Schwelle erst im Nachhinein und weisen darauf hin.
- **F52** (critical, segment 267): “Kein Anzeichen, dass sie darauf reagieren” refers to any response rather than acting on the temptation.  
  Proposed fix: [Die Anpassung der Mining-Schwierigkeit bei Bitcoin bringt Miner in Versuchung. Keine Anzeichen dafür, dass sie der Versuchung nachgeben]
- **F53** (major, segment 269): “Zitat kopieren” labels the copied citation as a quotation.  
  Proposed fix: Zitierangabe kopieren
- **F54** (major, segment 270): “Ausgaberate nach Anzahl” can be understood as the rate of coin issuance by count, not the rate at which existing coins are spent.  
  Proposed fix: Ausgabenrate nach Coin-Anzahl (bestehende Coins)
- **F55** (major, segment 271): “Ausgaberate” in the link label can be read as issuance rather than spending.  
  Proposed fix: Link zur Ausgabenrate nach Coin-Anzahl (bestehende Coins)
- **F56** (major, segment 283): “Zitat kopieren” labels the copied citation as a quotation.  
  Proposed fix: Zitierangabe kopieren
- **F57** (major, segment 284): “Ausgaberate nach Wert” can be understood as an issuance measure rather than a spending measure weighted by value.  
  Proposed fix: Ausgabenrate nach Coin-Wert (bestehende Coins)
- **F58** (major, segment 285): “Ausgaberate” in the link label can be read as issuance rather than spending.  
  Proposed fix: Link zur Ausgabenrate nach Coin-Wert (bestehende Coins)
- **F59** (major, segment 289): “Der Durchschnitt ihrer Quartale” leaves unclear what is averaged. The calculation averages the quarterly measure values, not the quarters themselves.  
  Proposed fix: Der Wert für mehrere Jahre ist der Mittelwert der Quartalswerte in diesem Zeitraum.
- **F60** (major, segment 297): “Zitat kopieren” labels the copied citation as a quotation.  
  Proposed fix: Zitierangabe kopieren
- **F61** (critical, segment 303): “Überschritt die Schwelle” only says the range went above the threshold. The unresolved rule refers to a range that extends to both sides of the threshold.  
  Proposed fix: Ungeklärt: Der Bereich war zu breit oder umfasste Werte sowohl unterhalb als auch oberhalb der Schwelle, sodass die Daten keine Entscheidung zuließen.
- **F62** (major, segment 309): “Zitat kopieren” labels the copied citation as a quotation.  
  Proposed fix: Zitierangabe kopieren
- **F63** (critical, segment 316): “Der mittlere Wert” can be read as the arithmetic mean. The calculation takes the median across qualifying blocks after determining the selected percentile within each block.  
  Proposed fix: Für eine Difficulty-Periode und ein Perzentil (10., 50. oder 90.) bestimmen wir für jeden Block der Periode mit mindestens zwei Transaktionen die Gebührenrate beim gewählten Perzentil. Anschließend bilden wir den Median dieser Werte.
- **F64** (major, segment 324): “Zitat kopieren” labels the copied citation as a quotation.  
  Proposed fix: Zitierangabe kopieren
- **F65** (major, segment 335): “Betriebsguthaben” suggests a business balance. The example applies to any owner repeatedly moving funds used for ongoing transactions.  
  Proposed fix: Wenn ein einzelner Besitzer ein Guthaben für laufende Transaktionen immer wieder verschiebt, steigt der Umschlag.
- **F66** (major, segment 339): “Zitat kopieren” labels the copied citation as a quotation.  
  Proposed fix: Zitierangabe kopieren

## Could not verify

- Whether the separately supplied German attribute strings replace the English aria-labels in the rendered HTML.
- Whether the links and copy buttons work on the rendered page; only the supplied markup and payload text were available.
