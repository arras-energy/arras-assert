[![Validation](https://github.com/arras-energy/arras-assert/actions/workflows/validate.yaml/badge.svg)](https://github.com/arras-energy/arras-assert/actions/workflows/validate.yaml)
[![Coverage](https://img.shields.io/endpoint?url=https%3A%2F%2Farras-energy.github.io%2Farras-assert%2Fcoverage%2Fbadge.json)](https://arras-energy.github.io/arras-assert/coverage/)
[![Documentation](https://github.com/arras-energy/arras-assert/actions/workflows/deploy-pages.yml/badge.svg)](https://github.com/arras-energy/arras-assert/actions/workflows/deploy-pages.yml)

# arras-assert

The gridlabd `assert` module for [Arras Energy](https://www.arras.energy/), implemented in Python for the [`arras`](https://github.com/arras-energy/arras) engine. Its objects check properties of other objects at each time step of an `arras` simulation and stop the simulation when a check fails, which is how gridlabd models test themselves. The package provides the classes `assert`, `double_assert`, `complex_assert`, `enum_assert`, and `int_assert`, and the `assert::message_flags` global, as gridlabd's `module/assert` publishes them.

## Documentation

See https://arras-energy.github.io/arras-assert for the classes, their properties and behavior, and the differences from gridlabd.

See https://arras-energy.github.io/arras for the `arras` engine, and https://docs.gridlabd.us/ for HiPAS GridLAB-D.

## Installation

`arras` installs this package itself the first time a model loads the module (`module assert;`) and no installed package provides it: it finds this repository, `arras-energy/arras-assert`, and installs it with `pip` into the running Python (see `arras.model.install_module()`). To install it ahead of time, for example on a computer without network access at run time:

```bash
pip install "arras-assert @ git+https://github.com/arras-energy/arras-assert"
```

The package needs Python 3.12 and `arras`, which `pip` installs from `arras-energy/arras` when it is not installed already. An installed `arras` is kept.

## Example

A model loads the module as gridlabd does, with `module assert;`. An `assert` object checks a property of its parent:

```python
>>> from arras import Model, Runner
>>> m = Model()
>>> m.read_glm("""
... clock { starttime "2020-01-01 00:00:00 UTC"; stoptime "2020-01-01 00:00:00 UTC"; }
... module assert;
... class meter { complex voltage_A[V]; }
... object meter {
...     name "m1";
...     voltage_A 120+1j;
...     object assert { target "voltage_A"; part "mag"; relation "inside"; lower 119; upper 121; };
...     object complex_assert { target "voltage_A"; value 120; operation REAL; within 0.1; };
... }
... """)
>>> Runner(model=m).returncode
0
```

`assert` is a Python keyword, so the package is imported with `importlib.import_module("assert")`:

```python
>>> import importlib
>>> [oclass.name for oclass in importlib.import_module("assert").classes()]
['assert', 'double_assert', 'complex_assert', 'enum_assert', 'int_assert']
```

## Maintenance

```bash
python3.12 -m venv .venv && . .venv/bin/activate
pip install -e . pytest pytest-cov
pytest --cov                                        # tests, with coverage
python3 src/assert/_validate/validate_classes.py    # classes against gridlabd's
python3 .github/check_manifest.py                   # MANIFEST.md covers every file
python3 .github/datamodel.py                        # DATAMODEL.json and DATAMODEL.md from the classes
make docs                                           # documentation in docs/
```

To test with an `arras` working copy rather than its `main`, install it first (`pip install -e ../arras`); `pip` keeps it. See `src/assert/_test/README.md` for what the tests check and `src/assert/_validate/README.md` for the validation. The coverage report for `main` is published at https://arras-energy.github.io/arras-assert/coverage/.

Contributors: see [CONTRIBUTING.md](CONTRIBUTING.md). The design and its decisions are in [DESIGN.md](DESIGN.md), a map of the files in [MANIFEST.md](MANIFEST.md), and the data dictionary of the classes in [DATAMODEL.json](DATAMODEL.json), with its Mermaid diagrams in [DATAMODEL.md](DATAMODEL.md).

## Source Code Repositories

See https://github.com/arras-energy for the project's repositories.
