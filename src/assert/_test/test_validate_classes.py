"""The class validation (`_validate/validate_classes.py`) against the
gridlabd JSON in `_validate/data/` finds only the differences recorded in
`_validate/README.md`"""

import os
import importlib.util

# _validate is not a package (it is not installed); load the script from the
# working copy
_SPEC = importlib.util.spec_from_file_location("validate_classes",
    os.path.join(os.path.dirname(__file__), "..", "_validate", "validate_classes.py"))
validate = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(validate)

EXPECTED = [
    # g_assert::create() sets these to "0" for each object; arras makes
    # "0" the class default (decision 8.1)
    "assert.within: default gridlabd '', arras '0'",
    "assert.upper: default gridlabd '', arras '0'",
]

def test_classes_match_gridlabd(capsys):
    """Only the recorded differences"""
    assert validate.main() == len(EXPECTED)
    lines = capsys.readouterr().out.splitlines()
    assert lines[:-1] == EXPECTED
    assert lines[-1] == "2 differences from gridlabd 4.3.17-260816-assert_fixes"

def test_differences_found():
    """A changed class definition is reported"""
    data = {"classes": {"assert": {"module": "assert", "trl": "1",
        "target": {"type": "double", "unit": "W"}}}, "globals": {}}
    diffs = validate.compare(data)
    assert diffs[0].startswith("classes: gridlabd ['assert'], arras ['assert', 'double_assert'")
    assert "assert: trl gridlabd 1, arras 9" in diffs
    assert "assert.target: type gridlabd 'double', arras 'char1024'" in diffs
    assert "assert.target: unit gridlabd 'W', arras None" in diffs
    assert diffs[-1] == "assert::message_flags: gridlabd False, arras True"
