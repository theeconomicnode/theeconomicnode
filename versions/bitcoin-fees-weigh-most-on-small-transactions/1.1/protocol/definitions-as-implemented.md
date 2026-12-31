# Definitions as implemented (Part 2, P022)

Added in version 1.1 (December 29, 2026). The frozen plan and the frozen code are unchanged. This note records choices the code makes where the plan's wording is silent. Nothing here changes a number, label or finding.

## 1. Resampling blocks wrap around the end of the data

The plan says "moving-block bootstrap, 8-week residual blocks" and uses 4-week blocks for the comparison with $1,000+ payments. It does not say whether a block that starts near the end of the series continues from the start of the series (wraps) or must stay inside it.

The code wraps (`mbb` in `code/study022.py`). Both the 8-week and the 4-week blocks wrap.

Effect: for 2020-07, the comparison with $1,000+ payments gives an upper end of about -8.1% to -8.6% with wrapping blocks, which is the published label SHORTFALL. With non-wrapping 4-week blocks the upper end is about -12% and the label is MATERIAL SHORTFALL (30 of 30 seeds). This is the conventional default for a plain moving-block bootstrap. For 2023-24 the label is MATERIAL SHORTFALL under every convention tried (at least 28 of 30 seeds each). An outside methods review (December 29, 2026) agreed the plan never says which to use and that the label should be reported as depending on it. We kept the frozen classification and disclosed the dependence on the page.

## 2. Noise after the window is redrawn

The 8-week residual blocks give both the trend uncertainty and a separate redrawn average of residual noise over the post-window weeks (`episode`). The plan does not say the post-window noise is redrawn; the code does.

## 3. One random stream

All resampling uses one `numpy.random.default_rng(22)` stream, shared in the order the code calls it (1,000 draws per interval). Changing the order of calls changes the draws.

## 4. Break test limits

The structural-break check on $1,000+ payments searches break weeks between the 15th and 85th percentile of the weeks in its window and flags a break when the F statistic exceeds 8.85 and the break falls in the reference or post window. The plan names the check but not the trimming span or the 8.85 critical value; both come from the code.

## What did not change

The 2020-07 label stays SHORTFALL as frozen. Every number and interval on the page is unchanged.
