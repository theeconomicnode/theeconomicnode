# Fonts

Self-hosted so that every visitor sees the same type and no third-party font service is contacted.

| File | Typeface | Use | Source | Licence |
|---|---|---|---|---|
| `source-serif-4-latin-wght-normal.woff2` | Source Serif 4 (variable weight, Latin subset) | Headings, lede, wordmark | Adobe, via Fontsource `@fontsource-variable/source-serif-4` 5.3.2 | SIL Open Font License 1.1 (`OFL-SourceSerif4.txt`) |
| `inter-latin-wght-normal.woff2` | Inter (variable weight, Latin subset) | Body, navigation, labels | The Inter Project Authors, via Fontsource `@fontsource-variable/inter` 5.3.1 | SIL Open Font License 1.1 (`OFL-Inter.txt`) |

Code and technical identifiers (hashes, block heights) use the reader's system monospace font; no download. Labels and metadata use Inter.

Loading: both files are Latin-subset variable woff2 (about 100 KB together), preloaded in each page head, with `font-display: swap` and system fallbacks (Iowan Old Style/Georgia; system-ui/Segoe UI/Roboto/Arial).
