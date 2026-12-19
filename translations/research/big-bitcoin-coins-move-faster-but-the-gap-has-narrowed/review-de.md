# Translation review: /de/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `eb35e93773a7246a9a3adc68938b9c4d79e7efc2395281a3e93c5fcde9ca5d9f`; 37525 tokens in, 10237 out; about $0.09.

## Verdict

Only after the fixes below. The German text is suitable for publication as a labelled translation once it distinguishes issuance from spending in the stock check, preserves the distinction between spending volume and turnover, and clarifies the affected chart instructions and methods labels.

## Findings

- **F1** (major, segment 2): “Große Coins schlugen … viel schneller um” can read as the coins flipping or changing abruptly rather than turning over more frequently. “Der Abstand fiel von etwa 54- auf 6,5-fach” does not clearly say what the multiples compare.  
  Proposed fix: Lässt sich aus der Größe eines Bitcoin-Coins vorhersagen, wie oft er bewegt wird? Große Coins hatten 2014–2025 eine wesentlich höhere Umschlagshäufigkeit als kleine. Das Verhältnis der Umschlagshäufigkeiten sank jedoch von etwa 54 auf 6,5 in den Jahren 2023–25.
- **F2** (major, segment 18): “Wobei Wechselgeld als neuer Coin an den Absender zurückgeht” reads as though every spend produces change. “Any change” makes the return conditional on there being change.  
  Proposed fix: Jeder wird durch eine Transaktion erzeugt und von einer späteren Transaktion vollständig verbraucht, wobei etwaiges Wechselgeld als neuer Coin an den Absender zurückgeht.
- **F3** (major, segment 74): “Jede Stufe auf der Skala bedeutet eine Vervielfachung: 1, 3, 10, 30, 100” can be read as listing successive multiplication factors, rather than the values marked on a multiplicative scale.  
  Proposed fix: Die Skala ist multiplikativ; die Skalenmarken liegen bei 1, 3, 10, 30 und 100.
- **F4** (major, segment 93): “Mindestens die Hälfte der Ausgaberate … ausmachen” suggests an additive share of the rate, like the share of spending in the preceding clause. The test instead asks how much the rate falls when those coins are removed from both spending and holdings.  
  Proposed fix: Auf diese Coins entfiel also mehr als die Hälfte des ausgegebenen Bitcoin-Betrags. Die Daten können aber nicht belegen, dass die Umschlagshäufigkeit in diesem Zeitraum ohne diese Coins um mindestens die Hälfte niedriger gewesen wäre.
- **F5** (major, segment 118): “Jede Stufe auf der Skala vervielfacht” leaves the verb without an object and fails to explain how to read the scale.  
  Proposed fix: Gleich große Schritte auf der Skala entsprechen gleichen Multiplikationsfaktoren, nicht gleichen absoluten Abständen.
- **F6** (major, segment 131): In “ob es auf die Hälfte des Niveaus von 2020–22 oder darunter fiel,” the neuter pronoun can refer to “das Jahr” but not to the earlier “der Wert.” The test threshold applies to the turnover rate.  
  Proposed fix: Bei der vorab festgelegten Prüfung ging es darum, ob die Umschlagshäufigkeit auf höchstens die Hälfte ihres Niveaus von 2020–22 gesunken war.
- **F7** (major, segment 149): “Setzte sich … fest” suggests bitcoin became stuck or immobile. The question is why the amount held in those size bands increased, not why the coins could not move.  
  Proposed fix: Warum nahm der Bitcoin-Bestand in Coins von 0,001 bis 1 BTC nach 2020 so stark zu?
- **F8** (major, segment 152): “Große Inhaber ausgeben” does not clearly identify holders with large bitcoin balances; it can instead suggest large businesses or institutions. That distinction is central to the limitation.  
  Proposed fix: Dass große Coins bewegt werden, ist nicht gleichbedeutend damit, dass Inhaber großer Bitcoin-Bestände Bitcoin ausgeben. Und ein Muster aus einem Zeitraum gilt im nächsten möglicherweise nicht.
- **F9** (major, segment 158): “Große Inhaber geben aus” leaves unclear both what makes the holders large and what they are spending.  
  Proposed fix: Heißt das, dass Inhaber großer Bitcoin-Bestände Bitcoin ausgeben?
- **F10** (major, segment 198): “Übertragungen von Diensten” can mean transfers of services themselves. The possible mechanism is transfers carried out by service operators.  
  Proposed fix: Übertragungen durch Dienstanbieter, Wechselgeld, Coin-Auswahl und Gebühren sind mögliche Mechanismen.
- **F11** (major, segment 240): “Die Ausgaben … sind monatsgenau” can be read as a statement only about dating precision. The English distinguishes exactly known monthly spending totals from holdings that can only be bounded.  
  Proposed fix: Für Coins, die bei ihrer Erzeugung mindestens 10.000 BTC umfassten, sind die monatlich ausgegebenen Beträge exakt bekannt; ihr Bestand lässt sich dagegen nur eingrenzen, weil die Aufzeichnungen über die gesamte Blockchain die Erzeugung einem Intervall von 1.000 Blöcken und die Ausgabe einem Monat zuordnen.
- **F12** (major, segment 243): “Konstruktionsprüfung” reads as a check of whether something was constructed correctly. The listed block range is for the check of transaction structure.  
  Proposed fix: Prüfung zum Transaktionsaufbau: Blöcke 276.000–931.000 (2014–2025)
- **F13** (major, segment 244): “Nur für Grenzen für den Bestand der größten Coins” narrows the use of the cohort records to stock bounds. The English refers more generally to bounds for the largest coins, which the study also uses to bound their effect on turnover.  
  Proposed fix: Die Studie verwendet die Tagestabelle für die Umschlagshäufigkeit und greift nur bei der Bestimmung von Grenzen für die größten Coins auf die Kohortenaufzeichnungen zurück.
- **F14** (critical, segment 250): “Der bis einschließlich Block 979.414 insgesamt ausgegebenen Menge” can mean the total amount spent, especially because “ausgegeben” is used throughout for spent coins. The T0 denominator is total issuance through that block, not cumulative spending.  
  Proposed fix: T0: Der rekonstruierte Bestand muss zwischen 99,9 % und 100 % der bis einschließlich Block 979.414 insgesamt neu geschaffenen Bitcoin-Menge liegen. Zudem darf kein Band an irgendeinem Tag einen negativen Bestand aufweisen. Andernfalls wird der Test abgebrochen. Bestanden (99,9996 %).
- **F15** (major, segment 282): “Konstruktionsprüfung” does not identify transaction structure as the subject of P009b and can be mistaken for a check of how the study or its tools were built.  
  Proposed fix: Prüfung zum Transaktionsaufbau (P009b)
- **F16** (major, segment 299): “Den Umschlag von Bitcoin” can mean the volume moved rather than the turnover rate. The rest of the page uses “Umschlagshäufigkeit” for the measure being compared with earlier work.  
  Proposed fix: <a href="https://arxiv.org/abs/1712.10287">Smith</a> maß die durchschnittliche Ruhezeit und die Umschlagshäufigkeit von Bitcoin ohne Aufteilung nach Größe
- **F17** (major, segment 308): “Konstruktionsprüfung P009b” obscures which check the audit entry documents: the check concerning transaction structure.  
  Proposed fix: Prüfung zum Transaktionsaufbau P009b
- **F18** (major, segment 323): “In den Ausgaben” reads as “in the editions” or generic outputs. The English points readers to the named `outputs` location for the tables and charts.  
  Proposed fix: <b>Code (MIT):</b> <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/materials/#code">die eingefrorenen Analyseskripte</a> und die Skripte zur Neuerstellung aller Tabellen und Diagramme unter <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/materials/#outputs">outputs</a>.

## Could not verify

- Whether the linked wording in segment 172 is the title of the methods note or descriptive link text. If it is the title, the glossary requires retaining the English and adding the German translation in square brackets.
- The rendered charts, linked files and archive contents were not supplied. The review covers the supplied wording and markup, not those external materials.
