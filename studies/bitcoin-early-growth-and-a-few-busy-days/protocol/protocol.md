# F72 frozen protocol: recorded bitcoin transactions, January 2009 to December 2010 (Dec 30, 2026)

Approved for freeze by the founder on December 30, 2026, 15:23 UTC (record: explore/pF72/22-founder-freeze-approval-2026-12-30.md). Definitions only, no results. It is draft 3 (explore/pF72/19) with his two requirements applied. The file counts as frozen once the Bitcoin timestamp of protocols/MANIFEST-PF72.txt is in a block. Never edited after that: an amendment is a new, dated file.

**Question.** How did recorded bitcoin transaction activity develop between January 2009 and December 2010, and how much of it fell on burst days? **Status.** Class D: a retrospective description of a period already read in full. No hypothesis test, no held-out part, no cause, and no statement about people, purposes, purchases or circulation. The burst rule was written after the monthly counts were seen and before the daily ones; the bars, labels, S4, S6 and Table 4 were chosen after the daily counts were seen. The page says so next to its headline.

## 1. Data
- **Block table:** `blocks.csv.gz`, columns `height, time, ntx` (others ignored). Use heights 1 to 100,409 only. Block 0 is not in the table; it holds only a coinbase transaction. (The node read includes it, so its block counts for January 2009 and W1 are one higher.)
- **Transaction** in this protocol always means a non-coinbase transaction: any transaction other than the first (new-coin) one in its block. Transactions in a block = `ntx - 1`. A recorded transaction is not evidence that anyone paid anyone, so the word "payment" is not used here or in any public text of the study.
- **Output** = one amount sent to one script by a transaction. One transaction can have many outputs, so shares of transactions and shares of outputs are different measures and are never compared as if they were one.
- **Day and hour** = UTC date and clock hour of the block's own header `time` (seconds since 1970). This is when a miner's clock said the block was made, not when a transaction was sent. Header times are not strictly in order; nothing is re-sorted or corrected.
- **Late blocks:** a block at height 100,409 or below whose time is 2011-01-01 00:00 UTC or later counts at 2010-12-31 23:59:59 (so in hour 23). The number of such blocks and of their transactions is reported.
- **Calendar:** every date from 2009-01-03 to 2010-12-31, both included. A date with no block has 0 blocks and 0 transactions and is a day like any other in every count, median and mean.
- **Node read:** `counts.csv` and `moved_on.csv` of `data/pF72/node-2009-2010-2026-12-27/` (Table 4 only).

## 2. Windows
By day: **W1** 2009-01-03 to 2009-10-04; **W2** 2009-10-05 to 2010-05-21; **W3** 2010-05-22 to 2010-12-31. 5 October 2009 is the first date in the New Liberty Standard published rate table; 22 May 2010 is the date of a forum post reporting a purchase of pizza. They are dated reference points that cut the calendar. Nothing is claimed about either being the first of its kind or having an effect.

## 3. The burst rule
For day D let p(D) be its transactions and M(D) the median of p over the 28 calendar days before D, D not included. If fewer than 28 calendar days come before D, use all of them; for the first day M = 0, in every row of section 5 too. The median of an even number of values is the mean of the two middle ones and is not rounded.
- **Burst day (headline, 3x):** p(D) >= 3 x M(D) **and** p(D) >= 100. Both comparisons include equality. If M(D) = 0, only the floor of 100 decides.
- **Episode:** a longest run of consecutive burst days. One non-burst day between two runs makes them two episodes. Episodes run over the whole calendar and are not cut at a month or window edge.
- **Narrow day** (a label only): the three UTC clock hours with the most transactions (they need not be next to each other) hold at least half of that day's transactions. Undefined when p(D) = 0. It describes when blocks were made.
- **Other days** = days that are not burst days.

## 4. Primary measures (3x rule, W2 and W3)
- **C** = transactions on burst days in W3 / all transactions in W3.
- **R** = (transactions on other days of W3 / number of other days of W3) / (transactions on other days of W2 / number of other days of W2).
- Shown with both numerators, both denominators and the day counts, so that a reader can see what each rests on.
- An undefined ratio (denominator 0, or no other days in a window) is recorded as an error with its reason.

**Labels.** Two yes-or-no statements, compared unrounded: *most of W3's transactions fell on burst days* (C > 0.50) and *transactions a day on other days at least doubled from W2 to W3* (R >= 2.00). Exactly one outcome:

| | At least doubled | Less than doubled |
|---|---|---|
| **More than half on burst days** | O1 | O2 |
| **Half or less on burst days** | O3 | O4 |

If C or R is undefined, or W2 or W3 has fewer than 100 transactions in total: O5, counts only. The bars and the 100-transaction gate are reporting conventions. They are not a smallest meaningful effect, a significance test or proof that a ratio is stable. O2 and O4 do not mean "no rise": R between 1 and 2 is a rise, and R itself is always given.

## 5. Sensitivity rows
S1 to S5 each recompute C, R, the number of burst days in W3 and the outcome; S6 computes only its own numbers. Each row is run alone: if one fails, its error is recorded and every other row is unchanged. No row replaces the headline.

| Row | What it changes | What it leaves as it was |
|---|---|---|
| **S1** | 2x in place of 3x | floor of 100, 28 days before |
| **S2** | 5x in place of 3x | floor of 100, 28 days before |
| **S3, clean median** | going forward in time, M(D) is the median over those of the 28 calendar days before D that S3 itself has not flagged (the window does not reach further back to refill). If all are flagged, D is undefined: recorded, counted as not flagged | 3x, floor of 100 |
| **S4, two-sided median** | M(D) is the median over the 28 days before and the 28 days after D together, D left out, using only days inside the calendar | 3x, floor of 100 |
| **S5, second date** | W1 ends 2009-10-11 and W2 starts 2009-10-12 (the first recorded sale) | the burst days, and where W3 starts |
| **S6, no rule at all** | (a) median p(D) over all days of W3, the same for W2, and their ratio (undefined if the W2 median is 0); (b) the smallest number of days of W3 that together hold at least half of W3's transactions, taking days from the largest down | no label |

The rows share the same data and, apart from S6, most of the same rule. Agreement among them shows that the outcome does not hang on that one choice. It is not confirmation. S4 asks a different question, whether a day stands out from the weeks on both sides; a day that loses its flag there has not been shown to belong to a new level.

## 6. Tables, in the order they are shown
All four are published in full, with every row, including errors.
1. **Windows:** days, blocks, transactions, burst days, transactions on burst days, transactions on other days, for W1, W2, W3.
2. **Months:** the same columns by calendar month.
3. **Burst days:** date, transactions, M(D), top-three-hour share, narrow or not; and the list of episodes (first day, last day, days, transactions).
4. **Transactions and outputs by month, from the node read.** All twelve months of 2010, all days of each month. April has a second row without 18 April (scope `excl_burst_2010-04-18`, which leaves out every block timed that UTC day; its burst share is 0). Three denominators are used, and each is printed as its own column:

   | Column | Counts | Denominator |
   |---|---|---|
   | Share of transactions on burst days | transactions on the month's burst days (daily table, Table 2) | the month's transactions |
   | Share of transactions with a new receiving script | transactions with at least one output to a script not seen in any earlier output since block 0 (`noncoinbase_tx_with_new_script_output`) | the month's transactions (`noncoinbase_tx`) |
   | Share of outputs of 0.01 to under 0.1 BTC | `out_0.01_to_lt_0.1` | the month's outputs of non-coinbase transactions (`noncoinbase_outputs`) |
   | Share of outputs of 50 BTC or more | `out_ge_50` | the same outputs |
   | Share of outputs spent within 1 day | `moved_on_1d`, `output_kind` = `noncoinbase_all` | only those outputs that could be watched for a full day before 2011 (`observable_1d`); smaller than the month's outputs in December 2010 only |

   The last column says whether the month's figures exist without its burst days: *no burst day in the month* (they are the same), *next row* and *this row* (April), or ***not available*** (July, September and November). The page prints "not available" in words for these three months.

   **Exception authorised by the founder** (December 30, 2026, 15:23 UTC). The rule for this study is that every table is shown with and without burst days. The founder authorised a narrow exception for this table only, because the retained data cannot separate burst from other activity in July, September and November 2010, and no further node read is to be done. The exception covers no other table, chart or number. So Table 4 describes whole months. It is not a comparison of burst days with other days; a month's figures are not put down to its burst transactions; and no difference between months is put down to bursts. No label, no trend test.

   A blank input gives a blank share.

## 7. Blanks and rounding
Every published or committed count of 1 to 9 is blank, and so is a share whose numerator or denominator is 1 to 9; counts of days, episodes and blocks, medians, C and R are not blanked. A true 0 is shown as 0. The other side of a share (denominator minus numerator) is not checked. The aim is that nobody reads meaning into a handful of transactions; it is not secrecy, since anyone can recount them from the public chain. Labels use unrounded values. Shares are shown to a tenth of a percent, R to one decimal.

## 8. What the page may not say
- No cause for any day, and no "users", "payments", "purchases", "circulation" or "economy".
- Not that bursts made up most of the *rise*: C is a share of W3's transactions, not of the change.
- Not that activity on other days was "sustained", "steady" or "persistent": R compares two averages. The monthly table shows how the months went.
- Not that a second burst rule, or a second program giving the same numbers, confirms anything.
- No "first", no forecast, no price model.
- Any total given for 2010, April, July, September or November says how much of it fell on burst days.
- Anything added after the freeze is marked exploratory.

## 9. Changes
From draft 3 to this text, both at the founder's instruction and neither able to move a number: "transactions" in place of "payments" throughout, with outputs defined separately; and Table 4 carries the authorised exception, its denominators, and "not available" for July, September and November. Earlier changes are listed in explore/pF72/16 and 19. No window, burst threshold or part of the burst rule has changed since draft 1.
