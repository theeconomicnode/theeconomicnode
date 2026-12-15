# theeconomicnode

Load the open data behind [The Economic Node](https://theeconomicnode.com)'s studies, an independent research project into Bitcoin as an economic system.

Every published study comes with its aggregate data (CC0 1.0), served as plain files from the site's [data API](https://theeconomicnode.com/data/index.json). This package reads those files: no key, no sign-up, standard library only (pandas is used when it is installed).

```bash
pip install theeconomicnode            # or: pip install "theeconomicnode[pandas]"
```

```python
import theeconomicnode as ten

ten.studies()                                    # every published study with data
df = ten.load("does-anyone-price-in-bitcoin")    # its main table, as a pandas DataFrame
ten.files("does-anyone-price-in-bitcoin")        # the tables a study publishes
ten.datapackage("does-anyone-price-in-bitcoin")  # every column with its type and meaning
ten.cite("does-anyone-price-in-bitcoin")         # how to cite the study and its data
ten.page("does-anyone-price-in-bitcoin")         # the study page
```

The study page is the authoritative version of every finding. Read its methods and limitations before reusing a number.

<!-- studies -->

## Licence and citation

Code: MIT. Data: CC0 1.0. Research text and charts: CC BY 4.0. Please cite the study you use (`ten.cite(slug)`); every study page has BibTeX and RIS.

More: [all research](https://theeconomicnode.com/research/), [how to use our data](https://theeconomicnode.com/methods/notes/how-to-use-our-data/), [source](https://github.com/theeconomicnode/theeconomicnode/tree/main/python).
