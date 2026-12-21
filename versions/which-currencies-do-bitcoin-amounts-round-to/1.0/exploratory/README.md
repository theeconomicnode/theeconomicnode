# Exploratory checks added after the run

These checks were added on December 11, 2026, after the frozen confirmation run, in answer to the outside methods review (see `reviews/responses.md`). They cannot change the research outcome.

    python3 -I exploratory/sensitivities.py [--fx fx_daily.json]

Reads the published daily aggregates (`data/`) through `code/rebuild.py` and the frozen `code/study006.py`, and `exploratory/price_close.json`: daily US dollar close from [Bitview](https://bitview.space), redistributed under CC BY 4.0 with credit to Bitview (SHA-256 95c8d6aa…ca75, the price file named in the protocol). The `--fx` option (our ECB reference-rate file, not redistributed) only adds the published-rate-days variant of check 2.

| File | Check |
|---|---|
| results/1_tail_counts.json | bootstrap draws at or below zero for H1–H3 (0 of 10,000 each) |
| results/2_no_weekends.json | H1–H3 rerun on weekdays only, and on days with a newly published rate |
| results/3_month_block_bootstrap.json | 95% intervals with moving blocks of 3 and 6 consecutive months |
| results/4_usd_bins.csv | dollar near-minus-expected counts and eligible outputs per size bin |
| results/5_btc_round_days.csv, .json | daily bitcoin-round score G (rule in the script header) and the dollar excess with and without days G > 0 |
