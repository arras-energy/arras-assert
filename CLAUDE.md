# CLAUDE.md

Guidance for Claude when working in the `arras-energy/arras-assert`
repository. General package conventions are in the `eudoxys-package` skill
([eudoxys/claude](https://github.com/eudoxys/claude)) and in `arras`'s
`DESIGN.md`; this file records only what is specific to this package.

## What this is

The gridlabd `assert` module for the `arras` engine, as its own
distribution (`arras-assert`, top-level package `assert`, `arras.modules`
entry point `assert`). Python 3.12 only, alpha. Input: models that load
`module assert;`; output: error, warning, and verbose lines and the run's
exit code in `arras.runner.Runner` simulations. `arras` installs this
package on demand when a model loads the module (`arras` decision 6.17).

- Docs site: https://arras-energy.github.io/arras-assert (pdoc from docstrings)
- Maintainer: David P. Chassin
- No CLI; the `arras` command runs models that use the module.

## Where things are

- `MANIFEST.md`: map of every file, a task index, and what not to read.
  Read it first instead of listing folders.
- `DESIGN.md`: numbered decisions. Group 8 keeps its `arras` numbers
  (8.1 to 8.8), so "decision 8.4" in code means the same here and in
  `arras`. Follow the decisions; ask before departing from one.

Depends only on `arras` (`arras-energy/arras`): `arras.model`,
`arras.module`, `arras.oclass`, `arras.runner`, and the private
`arras._find` (group expressions, `arras` decision 1.15).

## Core conventions

- `assert` is a Python keyword: import with
  `importlib.import_module("assert")`, never `import assert`.
- One module per class (`g_assert.py` for class `assert`, ...), each with
  one public class whose `NAME` is the gridlabd class name; shared code in
  `_base.py`, `_common.py`, `_compare.py`.
- Behavior comes from the class event handlers `python:assert.init` and
  `python:assert.commit` (decision 8.2); per-object state is kept per model
  and object name (`_common.get_state()`), not in the model.
- Messages reproduce gridlabd's text and routing (decision 8.3);
  comparisons reproduce the core with the fixes of decision 8.4. A change
  in a message or result is a difference from gridlabd: list it in the
  module docstring's numbered "Differences from gridlabd".
- Errors raise `AssertError` (an `arras.exceptions.ArrasException`).

## Build, test, docs

```bash
python3.12 -m venv .venv && . .venv/bin/activate
pip install --upgrade pip && pip install -e . pytest pytest-cov
pytest --cov
python3 src/assert/_validate/validate_classes.py
python3 .github/check_manifest.py
make docs
```

`pip install -e .` installs `arras` from its `main` unless one is installed;
install an `arras` working copy first (`pip install -e ../arras`) to test
against it. Tests take a few seconds, need no network, and turn `arras`
module installs off (`conftest.py`). CI installs non-editable and also runs
weekly, because `arras` `main` changes without a push here.

## Known rough edges (don't "fix" silently; mention or ask)

- The package imports the private `arras._find` (DESIGN open question 2).
- `src/assert/_validate/data/gridlabd.json` came from a gridlabd parity run
  of the `assert-fixes` branch, committed to `arras` without provenance;
  its README records what is known.
- The ported autotests declare stand-in classes for `climate`, `powerflow`,
  and `residential` in GLM (`_test/data/*.glm`) although `arras` now has
  those modules; using them would make these tests depend on those
  packages.
- Messages are not routed to `Runner.setexitcode()` (open question 1).

## Working rules

- Don't commit generated output (`docs/`, `htmlcov/`, `.coverage`).
- `src/assert/_test/data/` is curated: ported gridlabd autotests, with the
  changes listed in its README.
- When a class, property, message, or result changes: update the module
  docstring and its example output, the package docstring, the README,
  `DESIGN.md`, and, for class definitions, the expected differences in
  `_test/test_validate_classes.py` and `_validate/README.md`.
- Update `MANIFEST.md` when adding, moving, or deleting files.
- A change that needs a change in `arras` goes to `arras` first; this
  repository's CI uses `arras` `main`.
