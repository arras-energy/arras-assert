Validation
----------

## Classes

Are the classes that the package registers the classes that gridlabd's
`module/assert` publishes? The behavior is validated by the gridlabd
autotests ported to `../_test/data/` (decision 8.7); this compares the
class definitions themselves. Run it from the repository root, with the
package installed:

	python3 src/assert/_validate/validate_classes.py [GRIDLABD_JSON]

It prints one line per difference and the number of differences, which is
also its exit code. `../_test/test_validate_classes.py` runs it and checks
that it finds only the differences recorded below.

### Inputs

| Input | File | Basis |
| ----- | ---- | ----- |
| gridlabd classes and globals | `data/gridlabd.json` | JSON written by gridlabd `4.3.17-260816-assert_fixes` (the `assert-fixes` branch of [arras-energy/gridlabd](https://github.com/arras-energy/gridlabd) on `master` 076e78a, decision 8.4) while running the one-object model `/tmp/parity/noparent_err.glm` (its `command_line` global; `gridlabd.json` is gridlabd's default `dumpfile` name), time zone `PST8PDT`: the `types`, `header`, `classes` (the five assert classes), `globals`, and `objects` (one `double_assert`) sections. Committed to `arras` with #69 as `src/assert/gridlabd.json`, without a README; moved here on 2026-11-28. 1846 lines, 38 kB. |
| arras classes | the installed `assert` package | `load()` into an empty `arras.model.Model` |

### Procedure

1. Read the gridlabd JSON.
2. Reset `arras.oclass.Class.registry` and load the module into an empty
   model (`Model.load_module("assert")`).
3. Compare the order of the classes of module `assert`, and for each class
   its `trl` and its properties in order: type, access, unit, flags,
   keywords (names and values), default, and description. gridlabd leaves
   out a default equal to its type's default (the `types` section), so that
   default is used; numbers are compared as numbers (`0` equals `0.0`).
4. Compare the `assert::message_flags` global: type and keywords.

### Results

2026-11-28, `arras-assert` 0.0.0 with `arras` at the PR that moved the
package: **2 differences**, both by design.

| Class.property | gridlabd | arras | Reason |
| -------------- | -------- | ----- | ------ |
| `assert.within` | no default (`char1024`, empty) | `0` | `g_assert::create()` sets `within` to `0` for each object; the package makes `0` the class default (decision 8.1) |
| `assert.upper` | no default (`char1024`, empty) | `0` | as `within` |

Every other class attribute, property, and keyword compared matches.

### Known gaps

- The JSON does not give the pass configuration (`PC_AUTOLOCK|PC_OBSERVER`)
  or the class event handlers; `../_test/test_assert_module.py` tests
  those, and the `--modhelp` output, against gridlabd's source.
- The JSON comes from one gridlabd build; regenerate it from the gridlabd
  branch that the package follows when that changes, and update this
  README and the expected differences in the test.

## References

1. `arras-energy/gridlabd`: `module/assert/` (`init.cpp`, `assert.cpp`,
   `double_assert.cpp`, `complex_assert.cpp`, `enum_assert.cpp`,
   `int_assert.cpp`), `source/json.cpp` (`GldJsonWriter`).
