# Translation review: /de/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `c12581bff3db0b3d7797295f1bbc84a675bb307ace465fe387ec546f00903e17`; 16341 tokens in, 6122 out; about $0.09.

## Verdict

Only after the fixes below. The German needs to preserve the publication status of the example finding, make the spreadsheet instructions unambiguous, and explain more clearly how chance and the study’s limitations affect reuse of the data.

## Findings

- **F1** (major, segment 2): The standalone description says "Daten laden" rather than explicitly saying readers can download the study’s data, and "einen Befund" drops that the finding has already been published.  
  Proposed fix: Sehen Sie sich die Zahlen hinter einer Bitcoin-Studie selbst an: Laden Sie die Daten der Studie herunter, rechnen Sie einen veröffentlichten Befund in wenigen Zeilen nach und gehen Sie eigenen Fragen nach.
- **F2** (major, segment 5): "Zur freien Nutzung für jeden Zweck zum Download bereit" says use is unrestricted but does not clearly say the download itself is free of charge.  
  Proposed fix: Sie können die Daten kostenlos herunterladen und für jeden Zweck verwenden.
- **F3** (major, segment 6): "Addieren Sie drei Spalten" can be read as adding the columns to one another row by row. The example calls for a separate total for each column, followed by one calculation.  
  Proposed fix: Wählen Sie in einer Tabellenkalkulation die Zeilen von 2025 für kleine Beträge aus, bilden Sie für jede der drei Spalten die Summe und führen Sie dann eine kurze Rechnung aus. So erhalten Sie 3,9 %, dieselbe Zahl, die die Studie nennt.
- **F4** (major, segment 13): "In Dollar rund waren, nach Korrektur um den Zufall" leaves unclear that it is the share of outputs with round dollar amounts that is adjusted for chance matches, not the amounts themselves.  
  Proposed fix: Berechnen Sie (<code>usd_near</code> minus die Hälfte von <code>usd_bg</code>) geteilt durch <code>n</code>. Das sollte 3,9 % ergeben: den um Zufallstreffer bereinigten Anteil dieser Outputs mit einem runden Dollarbetrag. Das ist die Zahl aus der Studie.
- **F5** (major, segment 25): "Größten runden Einheit" does not clearly identify which unit determines the column, and "fügt ... hinzu" leaves the addition implicit. This is also the first use of "sats" on the page, without the required definition.  
  Proposed fix: Die Spalten <code>btc_round_*</code> schließen einander aus: Ein Output wird nur einmal gezählt, und zwar in der Spalte für die größte Einheit, von der sein Betrag ein ganzzahliges Vielfaches ist. Ein sat ist ein Hundertmillionstel eines Bitcoins. Für „Vielfaches von 10.000 sats“ werden die Spalten ab 10.000 sats aufwärts summiert; für „Vielfaches von 1.000 sats“ wird <code>btc_round_1000</code> zu dieser Summe addiert.
- **F6** (major, segment 26): "Die Rundheit bei Dollarbeträgen ist um den Zufall bereinigt" makes the adjustment sound like a change to how round the amounts are. The formula instead adjusts the share for amounts that happen to fall near a round dollar figure.  
  Proposed fix: Bei Dollarbeträgen wird der Anteil um Zufallstreffer bereinigt: Der Nettoanteil ist <code>(usd_near − usd_bg / 2) / n</code>, weil manche Beträge zufällig nahe an einem runden Dollarwert liegen.
- **F7** (major, segment 29): "Nach Abzug des Zufalls" does not clearly say what was subtracted from the reported dollar share. The qualification concerns matches expected by chance.  
  Proposed fix: Der erste Befund der Studie lautet: „Von den kleinen Outputs (unter 100 $) in einfachen Transaktionen im Jahr 2025 hatten 3,9 % einen runden Dollarbetrag (bereinigt um Zufallstreffer), und 2,0 % waren Vielfache von 10.000 sats.“ Ein weiterer Befund ergänzt, dass 5,6 % Vielfache von 1.000 sats waren. Jedes der folgenden Beispiele reproduziert alle drei Zahlen.
- **F8** (major, segment 37): "Holt die Tabellen jeder Studie" can sound as though the package fetches all studies’ tables at once. The English says it can fetch the tables for whichever study the reader selects.  
  Proposed fix: Wenn Sie häufig Python verwenden, können Sie mit unserem kleinen quelloffenen Paket <a href="https://pypi.org/project/theeconomicnode/">theeconomicnode</a> die Tabellen der gewünschten Studie von den oben beschriebenen Adressen abrufen, ohne URLs kopieren zu müssen:
- **F9** (major, segment 41): "Sobald die veröffentlichte Zahl übereinstimmt" leaves the comparison implicit: readers should first check that their own calculation gives the published number. "Gebündelte Transaktionen" can also suggest that several transactions were bundled together, rather than that outputs were bundled within a transaction.  
  Proposed fix: Sobald Ihre Berechnung die veröffentlichte Zahl ergibt, ändern Sie jeweils nur eine Sache. Ersetzen Sie <code>year(day) = 2025</code> durch <code>GROUP BY year(day)</code>, um eine Jahresreihe zu erhalten. Setzen Sie <code>size</code> auf <code>large</code>, um das gegenteilige Muster bei großen Outputs zu sehen (siehe den Befund zu großen Outputs). Setzen Sie <code>shape</code> auf <code>batch</code>, um zu sehen, wie sich Transaktionen unterscheiden, in denen mehrere Outputs gebündelt sind (<a href="/methods/notes/when-a-transaction-is-not-a-payment/">when a transaction is not a payment</a> [wenn eine Transaktion keine Zahlung ist] erklärt, warum das wichtig ist).
- **F10** (major, segment 44): "Die Grenzen gelten auch für die Daten" points to the source data rather than to what readers build from them. The English heading warns that the limitations carry over to new work based on the data.  
  Proposed fix: <b>Die Einschränkungen gelten auch für Auswertungen, die auf diesen Daten beruhen.</b>

## Could not verify

- The German heading corresponding to “What it doesn't show” on the cited study page was not supplied, so I could not verify that “Was die Studie nicht zeigt” in segment 44 matches it exactly.
