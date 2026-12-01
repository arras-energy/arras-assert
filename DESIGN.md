# arras-energy/arras-assert — package design (draft 1)

Status: decisions 8.1 to 8.8 agreed for the `assert` package in
`arras-energy/arras` (#49), 2026-11-24, and moved here with the package;
package decisions (group 1) recorded 2026-11-28.

## Purpose

`arras-assert` is the gridlabd `assert` module for the `arras` engine of
Arras Energy (HiPAS GridLAB-D), as a distribution of its own. It provides
the top-level package `assert`, which registers the classes `assert`,
`double_assert`, `complex_assert`, `enum_assert`, and `int_assert` and the
`assert::message_flags` global when a model loads the module
(`module assert;`), and gives their objects the behavior of gridlabd's
`module/assert` in `arras.runner.Runner` simulations: each object checks a
property of its parent, of a group of objects, or a global at each
committed time, and fails the run when the check fails.

Excluded: the `arras` engine itself (models, classes, the runner, the
find-expression subset), which is in
[arras-energy/arras](https://github.com/arras-energy/arras); deltamode and
property notifications, which `arras` does not run (8.8).

Reference version: gridlabd `master` at 076e78a (2026-08-16) with the
gridlabd branch `assert-fixes` (8.4). Every "Differences from gridlabd"
section in the module docstrings is stated against that version.

## Decisions settled

Decisions are numbered `MAJOR.MINOR`, as in `arras`. Group 8 keeps the
numbers it had in `arras/DESIGN.md`, so citations of "decision 8.4" in the
code and documentation of both repositories name the same decision; group
1 holds the decisions about this distribution. Numbers are permanent: a new
decision takes the next minor number in its group, and a reversed decision
is edited in place with the date noted rather than deleted.

### 1. Package

| # | Decision |
|---|---|
| 1.1 | The distribution `arras-assert`, in the repository `arras-energy/arras-assert`, holds the top-level package `assert` in `src/assert/` and registers it as the `arras.modules` entry point `assert = "assert:load"` (`arras` decisions 1.13, 1.14). It depends on `arras` only (`arras @ git+https://github.com/arras-energy/arras`, in `requirements.txt`) and otherwise on the standard library. |
| 1.2 | `arras` installs the distribution when a model loads `assert` and no installed package provides it (`arras.model.install_module()`, `arras` decision 6.17); users may install it ahead of time with `pip`. Nothing in this package installs other packages. |
| 1.3 | Tests are fast and self-contained: no network, no credentials, no gridlabd install; the suite finishes in seconds. The repository `conftest.py` turns `arras` module installs off. Coverage is reported but has no threshold. The README examples and the module docstring examples run as doctests. |
| 1.4 | Python 3.12 only (`requires-python = "== 3.12.*"`), as `arras`. CI pins `ubuntu-24.04` and Python 3.12, installs the package non-editable (with `arras` from its `main`), checks `MANIFEST.md`, runs pylint (informational) and the tests with coverage, and runs weekly as well, because `arras` changes without a push here. |
| 1.5 | Documentation is pdoc from the docstrings, published with the coverage report at https://arras-energy.github.io/arras-assert after Validation passes on `main`. The docstring style is `arras`'s (decision 1.7 there): Syntax, a spec-style Description, Examples with real output, Caveats, Differences from gridlabd, References. |
| 1.6 | Validation compares the classes the package registers with the classes gridlabd publishes, from JSON that gridlabd wrote (`src/assert/_validate/`); the differences found are recorded in `src/assert/_validate/README.md` and checked by a test, so a change in the class definitions shows up as a test failure. Behavior is validated by the ported gridlabd autotests (8.7). |
| 1.7 | The package moved from `arras` (`src/assert/` at `arras` commit 0dd1164, 2026-11-28, arras-energy/arras#89) without its git history, which stays in `arras`. The find-expression subset (`_find.py`) stayed in `arras` as `arras._find` (8.6). |
| 1.8 | The data dictionary of the module's classes is generated, not written: `.github/datamodel.py` loads the module named by the `arras.modules` entry point into an empty `arras.model.Model` and writes `DATAMODEL.json` (the module globals and, for each class in registration order, its parent, Python class, summary from its module docstring, pass configuration, TRL, event handlers, and published properties with type, unit, keywords, access, flags, default, description, and, for `object` properties, the classes referred to) and `DATAMODEL.md` (Mermaid class diagrams: an overview of inheritance and references, then the classes with their properties, split by `GROUPS` when a diagram would exceed Mermaid's default 50,000-character limit). gridlabd does not publish the class an `object` property refers to, so `REFERENCES` in the script lists it for every `object` property (`module:class` for another module's class, an empty list for any object); the script fails when an `object` property has no entry, an entry names no `object` property, or a diagram is too large. A default under the user's home folder is written with `~`, so that the files do not depend on the machine that writes them. CI runs it with `--check`, which fails when either file differs from what the script writes, so a class change is merged with its data dictionary. Only `REFERENCES` and `GROUPS` are specific to a module; the rest of the script is the same in every module repository (arras-energy/arras-assert#1, from arras-energy/arras-module-template#1). |

### 8. The `assert` module

| # | Decision |
|---|---|
| 8.1 | The package reproduces gridlabd's `module/assert` (`init.cpp`, `assert.cpp`, `double_assert.cpp`, `complex_assert.cpp`, `enum_assert.cpp`, `int_assert.cpp`): the classes `assert`, `double_assert`, `complex_assert`, `enum_assert`, and `int_assert` in registration order, with the published property names, types, keywords (listed in reverse publication order, as gridlabd lists them), defaults (including `within` and `upper` defaulting to `0`, set by `g_assert::create()`), flags, descriptions, `PC_AUTOLOCK|PC_OBSERVER`, and `TRL_PROVEN`; and the `assert::message_flags` global (`INIT_MMF()`). One module per class (`g_assert.py`, `double_assert.py`, ...), each with one public class and the class's documentation; private helpers in `_common.py`, `_compare.py`, `_base.py` (`_find.py` moved to `arras._find`, 8.6, 2026-11-28). |
| 8.2 | Each class has `on_init "python:assert.init"` and `on_commit "python:assert.commit"`, which dispatch on the object's class to the `init()` and `commit()` of the class's Python class. The state that the C++ objects keep in members that are not published (targets, the hold start time, `once_value`) is kept per model and object name, and dropped with the model. |
| 8.3 | Messages reproduce the C++ text and routing: `gld_object::error()`, `warning()`, and `verbose()` prefix the object name and follow the object flags (`QUIET`, `WARNING`, `VERBOSE`), taken from the `flags` header and `assert::message_flags`; `gl_error()`, `gl_warning()`, and `gl_verbose()` do not. `init()` failures are written as `INIT_CATCHALL()` writes them. |
| 8.4 | The `assert` class compares as the core does (`property_compare_basic_str()`, `property_compare_basic()`, `source/compare.cpp`, the `convert_to_*()` functions, and the `get_part` functions), with these core and module defects fixed in both code bases (2026-11-24; gridlabd branch `assert-fixes`): integers, enumerations, sets, and timestamps compare their full signed values (the core cast them to a 32-bit `int`, read `int16` as unsigned, and read `enumeration` as 64 bits); a `complex` without a part supports only `==` and `!=`, comparing both parts with `|x-value| <= |within|` (the core compared the real part only, also in `property_is_default()`); a conversion that returns 0 or less is an error (the core compared an uninitialized value when a conversion returned 0, e.g. an object name not found; `convert_to_timestamp_stub()` now reports `TS_INVALID`); `object` parts read the object referred to (`object_get_part()` read the reference's own address); `convert_to_complex()` applies a unit to a value without an imaginary part; `int_assert` stores `value` and `within` in `int32` members, reads targets by their type, refuses a negative `within`, computes in 64 bits, and prints `%lld`; `enum_assert` prints `%d`; the typed asserts name a missing parent `global` (they dereferenced it); `assert` messages no longer repeat the object name. `within` stays the tolerance of `==` and `!=` on real numbers, as documented. |
| 8.5 | Where the C++ code and the documentation disagree, the documentation is corrected to the code (`assert.status` is `{ERROR=3, FALSE=2, TRUE=1, INIT=0, NONE=0}` with default `TRUE`; `int_assert.value` and `within` are `int32`), in the same gridlabd branch, so 1.3 has nothing to follow here. What `arras` cannot reproduce is listed under each module's Differences from gridlabd (1.4): message flags read at initialization, the `group` subset (8.6), and the separate `value`/`lower` and `within`/`upper` properties. |
| 8.6 | `group` supports the header terms of gridlabd's find language (`class`, `isa`, `groupid`, `module`, `id`, `name`, `parent`, `rank` with `=`, `!=`, `<`, `>`, `<=`, `>=`, joined by `;`, `AND`, `and`); other terms make the group not valid. The subset is implemented in `arras._find` (`arras` decision 1.15), which `tape` also uses; this package calls it. (Edited 2026-11-28.) |
| 8.7 | The tests port every gridlabd autotest in `module/assert/autotest/` to `src/assert/_test/data/`, with the changes listed in `src/assert/_test/README.md` (classes of the `powerflow`, `climate`, and `residential` modules declared in GLM, IANA time zones, `randomvar` refreshes replaced by a seeded Python handler). Files named `*_err.glm` must fail with `RUNERR`; the others must succeed. |
| 8.8 | Deltamode update functions (`update_double_assert()`, `update_complex_assert()`, `update_enum_assert()`) and property notifications (`postnotify()`) are not modeled, because `arras` runs no deltamode and has no property notifications; the `once` logic runs the test again when `value` changes. |

## Conventions inherited

From `arras` ([DESIGN.md](https://github.com/arras-energy/arras/blob/main/DESIGN.md),
"Conventions inherited"), and through it the Eudoxys package guidelines
([eudoxys/claude](https://github.com/eudoxys/claude), `skills/eudoxys-package`):

- `src/` layout with the tests in `src/assert/_test/` and their data in
  `src/assert/_test/data/`, each with a README (`arras` decision 1.11);
- one module per class with one public class; private helpers start
  with `_`;
- behavior from class event handlers `python:assert.FUNCTION` (`arras`
  decisions 1.13, 2.6); messages through `Runner.current()`;
- exceptions derived from `arras.exceptions.ArrasException`
  (`AssertError`), arguments checked early;
- "Differences from gridlabd" numbered in each module docstring with the
  reference commit (`arras` decision 1.4);
- pinned runner and Python in CI; pylint informational; coverage
  informational;
- one concern per PR, each PR referencing an approved issue
  (`CONTRIBUTING.md`); every issue assigned (`assign-issues.yaml`).

Departures from the Eudoxys guidelines, as in `arras`: the `src/` layout,
the documentation at `arras-energy.github.io` rather than `eudoxys.com`,
and no `"eudoxys"` keyword (not a Eudoxys package; not installed with
`epm`).

## Module layout

```
src/assert/        gridlabd assert module (group 8), entry point assert:load
  __init__.py      package docs; load(model), classes(), init(name,t), commit(name,t)
  g_assert.py      Assert: class assert
  double_assert.py DoubleAssert: class double_assert
  complex_assert.py ComplexAssert: class complex_assert
  enum_assert.py   EnumAssert: class enum_assert
  int_assert.py    IntAssert: class int_assert
  _base.py         AssertClass: registration and helpers shared by the classes
  _common.py       targets, value conversion, messages, per-object state
  _compare.py      core property comparisons and parts
  _test/           pytest tests
    data/          gridlabd assert autotests ported to arras
  _validate/       class definitions compared with gridlabd's (1.6)
    data/          JSON written by gridlabd
```

Dependencies on `arras`:

```mermaid
graph LR
  assert --> arras.model
  assert --> arras.module
  assert --> arras.oclass
  assert --> arras.runner
  assert --> arras._find
```

## Contracts

| function | called by | does |
|---|---|---|
| `load(model)` | `arras.model.Model.load_module("assert")` (entry point) | loads the module in `Module.registry`; registers the five classes (once per process); creates `assert::message_flags` in the model |
| `init(name, t)` | the class event handler `on_init` | the `init()` of the object's class; raises `AssertError` outside a run or for an object of another class |
| `commit(name, t)` | the class event handler `on_commit` | the `commit()` of the object's class: the check at time `t`; returns the next time, or fails the run |
| `classes()` | users | the registered classes of module `assert`, in registration order |

## Dependencies

| need | status |
|---|---|
| `arras` | ✔ `arras-energy/arras` `main`, with `arras._find` (`arras` decision 1.15) and `Model.module_installer` (6.17) |
| third-party packages | none |
| `gridlabd` install | not needed; only the gridlabd-written JSON of the validation |

## Known issues to handle

- `arras` writes object `clock` values with time zone abbreviations that
  `Globals.timestamp_from_string()` does not read back (`arras` #41); the
  package resolves the abbreviation against the model's time zone.
- The package fails runs only by its handler results; it does not call
  `Runner.setexitcode()` where gridlabd writes an error and goes on
  (`arras` decision 2.14, open question 10 there).
- `arras-assert`'s CI tests against `arras` `main`; `arras`'s CI tests the
  other module packages with this package's `main`. A change to `arras`
  that breaks this package fails `arras`'s own CI only where the other
  module packages' tests use the broken part.

## Open questions

1. Should the package call `Runner.setexitcode()` where gridlabd writes an
   error and goes on (`arras` open question 10)?
2. Should `arras._find` become public (`arras` open question 6), so that
   this package does not import a private module of `arras`?
