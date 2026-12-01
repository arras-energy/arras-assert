# Package

- [x] Move the `assert` package from `arras` to its own distribution (see `DESIGN.md` group 1)
- [x] Class validation against gridlabd's JSON (see `src/assert/_validate/`)
- [x] Data dictionary `DATAMODEL.json` and its Mermaid diagrams `DATAMODEL.md`, maintained by `.github/datamodel.py` (decision 1.8, #1)
- [ ] First release (`YEAR.MONTH.0`), after the `arras` change that installs modules on demand is on its `main`
- [ ] Create the `approved` label and enable GitHub Pages (source: GitHub Actions)

# Module

- [x] Classes `assert`, `double_assert`, `complex_assert`, `enum_assert`, `int_assert` and `assert::message_flags` (decision 8.1)
- [x] Every gridlabd autotest ported (decision 8.7)
- [ ] Decide whether messages call `Runner.setexitcode()` (`DESIGN.md` open question 1)
- [ ] Use a public `arras` find API when there is one (`DESIGN.md` open question 2)
- [ ] Deltamode updates, if `arras` runs deltamode (decision 8.8)
