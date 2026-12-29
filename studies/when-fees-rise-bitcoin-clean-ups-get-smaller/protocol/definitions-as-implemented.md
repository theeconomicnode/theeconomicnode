# Study 154: definitions as implemented

This note records how the frozen analysis code (`code/study154.py`) defines the measures where the protocol text is open to more than one reading. The protocol, the code and the findings are unchanged. It was written before publication, after the outside checks of this package, to help anyone recomputing the numbers (December 29, 2026).

## Calendar-month fixed effects
- The protocol says "calendar-month fixed effects". The code uses one indicator for each year-month (for example March 2021 and March 2022 are separate effects), built from `(year, month)` in `design`. It does not use twelve month-of-year effects.
- This is the reading the protocol's own sentence supports: for the pooled 2020-to-end regression it says the era intercepts are nested in the calendar-month effects, which year-month indicators can do and month-of-year indicators cannot. An outside methods review on December 29, 2026 reached the same conclusion and found the year-month reading strongly supported. A second implementation written blind from the protocol text also used year-month and agreed with the code on every decision.
- For transparency: with twelve month-of-year effects instead, the pooled H3 estimate would be reported as supported (about -2.16). That alternative was found in the second implementation's check, is not the reading the protocol text supports, and was not adopted.

## Fee measure and intervals
- Fee measure: the day's median fee rate over non-inscription transactions, entered as its natural logarithm.
- Within-month fee percentile (a reported robustness check only, never a decision): the mid-rank of the day's median among the month's days, scaled 0 to 1, with ties at the average rank (`est`, `xkind != 'lf'`).
- Intervals: percentile intervals (2.5th and 97.5th) from a bootstrap that resamples whole calendar quarters with replacement, `numpy.random.default_rng(154)`, 1,000 draws per estimate (`est`). The three era estimates for H3 use seeds 154, 155 and 156 so their resamples are independent; the pooled H3 estimate uses seed 154.

## Decision rules
- Decisions are made on the quantities and thresholds written in the protocol. The estimate for H3 that clears its bar of -0.7 does so by a small margin and its interval's upper end is above 0, so H3 is not supported; the protocol states no separate rule for results close to a bar.

## Differences between protocol text and code
- "Calendar-month fixed effects": text does not say year-month; code uses year-month (above).
- Bootstrap generator, seed use and percentile rule: not named in the text; the code's choices are above.
- Within-month fee percentile: rank convention not in the text; code uses the mid-rank (above).
