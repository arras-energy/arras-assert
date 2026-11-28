# MANIFEST

Map of the `arras-energy/arras-assert` repository. Every tracked file is
covered by one row or glob below; check with
`python3 .github/check_manifest.py`. Update this file in the same PR that
adds, moves, or deletes a file.

## Start here

1. `CLAUDE.md` — conventions and working rules
2. `DESIGN.md` — decisions (group 8 keeps its `arras` numbers)
3. `src/assert/__init__.py` — package docs, `load()`, the event handlers
4. `src/assert/g_assert.py` — the `assert` class, the most general check

## Task index

- Change a class's properties: the class module (`src/assert/<class>.py`, `PROPERTIES`/`register()`), its docstring, `src/assert/_test/test_assert_module.py` (modhelp), then run `src/assert/_validate/validate_classes.py` and update `_validate/README.md` and `_test/test_validate_classes.py`
- Change a comparison or a message: `src/assert/_compare.py` or `_common.py`, the class module's Differences from gridlabd, `DESIGN.md` 8.3/8.4, tests in `src/assert/_test/test_g_assert.py` or `test_typed_asserts.py`
- Change group expressions: `arras._find` in `arras-energy/arras` (decision 8.6)
- Port or change an autotest: `src/assert/_test/data/` and its `README.md`; `src/assert/_test/test_autotest.py`
- Update docs: the docstrings (pdoc), `README.md` (its examples are doctests)
- Release: `pyproject.toml` version; see the eudoxys-package checklist

## Package

| Path | Purpose | Notes |
|---|---|---|
| `src/assert/__init__.py` | package docs, `load()`, `classes()`, `init()`, `commit()` | pdoc landing page; entry point `assert:load`; tested by `_test/test_assert_module.py` |
| `src/assert/g_assert.py` | `Assert`: class `assert` | tested by `_test/test_g_assert.py` |
| `src/assert/double_assert.py` | `DoubleAssert`: class `double_assert` | tested by `_test/test_typed_asserts.py` |
| `src/assert/complex_assert.py` | `ComplexAssert`: class `complex_assert` | tested by `_test/test_typed_asserts.py` |
| `src/assert/enum_assert.py` | `EnumAssert`: class `enum_assert` | tested by `_test/test_typed_asserts.py` |
| `src/assert/int_assert.py` | `IntAssert`: class `int_assert` | tested by `_test/test_typed_asserts.py` |
| `src/assert/_base.py` | `AssertClass`: registration shared by the classes | private |
| `src/assert/_common.py` | targets, conversions, messages, per-object state | private; tested by `_test/test_helpers.py` |
| `src/assert/_compare.py` | core property comparisons and parts | private; tested by `_test/test_g_assert.py`, `test_helpers.py` |

## Tests and validation

| Path | Purpose | Notes |
|---|---|---|
| `src/assert/_test/README.md` | how to run the tests, what each checks | |
| `src/assert/_test/conftest.py` | registry reset, `run()` helper | |
| `src/assert/_test/test_*.py` | tests | fast, no network |
| `src/assert/_test/assert_test_random.py` | event handlers of the ported autotests | not a test |
| `src/assert/_test/data/README.md` | provenance of the ported autotests | |
| `src/assert/_test/data/test_*.glm` | gridlabd autotests ported to `arras` | curated; `*_err.glm` must fail |
| `src/assert/_test/data/climate.glm` | GLM stand-in for the `climate` class | included by autotests |
| `src/assert/_test/data/house.glm` | GLM stand-in for the `house` class | included by autotests |
| `src/assert/_test/data/meter.glm` | GLM stand-in for powerflow classes | included by autotests |
| `src/assert/_validate/README.md` | class validation: inputs, procedure, results | |
| `src/assert/_validate/validate_classes.py` | compares the classes with gridlabd's JSON | run by hand and by `_test/test_validate_classes.py` |
| `src/assert/_validate/data/gridlabd.json` | JSON written by gridlabd (assert-fixes branch) | curated; 38 kB; use `head` |

## Repository

| Path | Purpose | Notes |
|---|---|---|
| `README.md` | user overview, installation, example | examples are doctests |
| `CLAUDE.md` | assistant guidance | |
| `DESIGN.md` | package design and decisions | |
| `MANIFEST.md` | this file | |
| `CONTRIBUTING.md` | contributor guide | approved-issue rule |
| `TODO.md` | roadmap | |
| `pyproject.toml` | packaging, entry point, pytest and coverage settings | version here |
| `requirements.txt` | dependencies (`arras` from GitHub) | |
| `Makefile` | `make docs`, `make test`, `make manifest` | |
| `conftest.py` | turns `arras` module installs off in tests | |
| `LICENSE` | MIT | |
| `.gitignore` | | |
| `.gitattributes` | | |
| `.github/workflows/validate.yaml` | CI: manifest, pylint, tests, coverage | also weekly |
| `.github/workflows/deploy-pages.yml` | docs and coverage report to GitHub Pages | after Validation on `main` |
| `.github/workflows/approved-issue.yaml` | closes new contributors' PRs without an approved issue | |
| `.github/workflows/assign-issues.yaml` | assigns unassigned issues | |
| `.github/check_manifest.py` | checks this file | |

## Don't read

`docs/` (generated), `htmlcov/`, `.venv/`, `*.egg-info/`, `src/assert/_validate/data/gridlabd.json` in full.
