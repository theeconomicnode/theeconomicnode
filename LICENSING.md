# Licensing

Decided by the founder on December 9, 2026 (decision log, Record tab). Applies to everything in this repository and on theeconomicnode.com unless a file says otherwise.

| Material | Licence | Where |
|---|---|---|
| Research text and charts (study pages, `outputs/`, site content) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode) | `content/`, `studies/*/index.html`, `studies/*/outputs/` |
| Code (site build, tools, study `code/`) | MIT, see [`LICENSE`](LICENSE) | `build.py`, `tools/`, `studies/*/code/` |
| Datasets (aggregate CSVs) | [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/legalcode) | `studies/*/data/` |

Not covered: third-party material (named, with its own terms, in the study's `data/README.md`), and the name "The Economic Node" as branding.

Credit for text and charts: "Study title", version, The Economic Node, theeconomicnode.com, licensed under CC BY 4.0.

## Every study's LICENSE.md

Copy this into `studies/<slug>/LICENSE.md`, fill in the title and add any third-party sources. The release check requires it to name CC BY 4.0, MIT and CC0.

```markdown
# Licence: <study title>

- Text and charts (index.html, outputs/): CC BY 4.0, https://creativecommons.org/licenses/by/4.0/
- Code (code/): MIT License. Copyright (c) 2026 The Economic Node. Full text: https://opensource.org/license/mit
- Data (data/): CC0 1.0, https://creativecommons.org/publicdomain/zero/1.0/
- Third-party material: none. (Or list each source and its terms.)

Credit: "<study title>", version <x.y>, The Economic Node, theeconomicnode.com, CC BY 4.0.
```
