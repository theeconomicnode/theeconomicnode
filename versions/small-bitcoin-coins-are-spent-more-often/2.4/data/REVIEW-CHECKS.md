# Checks after the first outside review (December 13, 2026, before the rescan)

After the outside methods review of version 1 (reviews/openai-methods-v1-round1-2026-12-13.md), two of its findings were checked with the frozen test script, unchanged, on the first run's data (data/v1-proxy/). These checks did not replace the frozen output; they showed whether the findings mattered. Finding 11 did, so the founder chose an exact rescan (see CORRECTION.md).

| Check | Review finding | H1 share (primary), 95% | H2 fixed-mix ratio, 95% | Small-output count residual 2023–25 |
|---|---|---|---|---|
| Frozen P016c, first run (bin-start dating) | – | 0.744 (0.626–0.879) supported | 0.852 (0.787–0.924) supported | +0.23 |
| C1: bootstrap draws only the base, early and late windows | 3 | 0.744 (0.624–0.878) | 0.852 (0.785–0.925) | +0.23 |
| C2: the 1,000-block bin straddling each quarter start dropped from that quarter's starting stock (the opposite extreme to the first run) | 11 | 0.517 (0.347–1.07) | 0.822 (0.666–1.02) | +0.17 |
| C3: C1 and C2 together | 3, 11 | 0.517 (0.349–1.14) | 0.822 (0.664–1.02) | +0.17 |

Reading: C1 changed nothing material. C2 was material: the first run dated each 1,000-block bin at its start, so the bin straddling each quarter start entered the starting stock together with outputs created after the quarter start and their same-quarter spends. The exact answer lay between the first run and C2, which needed bins split exactly at each quarter start: the rescan in CORRECTION.md (H1 0.539, H2 0.818, both unresolved; H3 supported).
