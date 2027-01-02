# River observations

Comparing what people observe in rivers with river gauges and hydrological models, and recording why they differ.

**Documentation:** <https://kitmacleod.github.io/river-observations/>

**Status:** draft version 0.1, at the design stage. The decisions are made and the first test of models is done. No observation data has been imported, and there is no web page for a river yet.

## What is here

- [The decisions behind the design](adr/), one file each
- [Model values for one gauge on the River Chess](data/), the first test
- The documentation pages (`*.qmd`), built with [Quarto](https://quarto.org) 1.11.10

## Documentation

A push to `main` publishes the site. Pull requests build it as a check. The list of decisions and the table of model results are made from the files in this repository on every build, so they can't go out of date.

To build it yourself, with Quarto and Python 3.11 or later:

```
python3 tools/build_docs.py
quarto preview
```

See [CONTRIBUTING.md](CONTRIBUTING.md) before changing anything.

## Licence

- **Code:** [MIT](LICENSE)
- **Documentation:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- **Data:** the licences of the sources, listed in [data/README.md](data/README.md)

Observations from citizen science groups will only be added here if the group agrees in writing, with the licence it chooses.
