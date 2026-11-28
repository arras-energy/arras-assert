# pylint: disable=line-too-long
"""Compare the classes that the `assert` package registers with the classes
that gridlabd publishes

Usage: python3 src/assert/_validate/validate_classes.py [GRIDLABD_JSON]

Reads the `classes` and `globals` sections of a JSON file written by
gridlabd (default `data/gridlabd.json`, see `README.md`), loads the
`assert` module into an empty `arras.model.Model`, and compares, for each
class of module `assert`: the class order, the technology readiness level,
and each property's name, order, type, access, unit, flags, keywords (names
and values), default (gridlabd leaves out a default equal to the type's
default, which the `types` section gives; numbers are compared as
numbers), and description; and the `assert::message_flags` global.
Prints one line per difference and a summary, and returns the number of
differences as the exit code (0 when the classes match).
"""

import os
import sys
import json
import importlib

from arras.oclass import Class, FLAGS
from arras.model import Model

DATA = os.path.join(os.path.dirname(__file__), "data", "gridlabd.json")
"""Default gridlabd JSON file"""

CLASS_ATTRIBUTES = ("object_size", "trl", "module", "parent", "profiler.numobjs",
    "profiler.clocks", "profiler.count")
"""Class entries of gridlabd's JSON that are not properties"""

def _keywords(keywords:dict|None) -> dict[str,int]:
    return {name: int(value, 0) if isinstance(value, str) else int(value)
        for name, value in (keywords or {}).items()}

def _same(theirs:object, ours:object) -> bool:
    """Values are equal as text, or as numbers ('0' and '0.0')"""
    if (theirs or None) == (ours or None):
        return True
    try:
        return complex(str(theirs).replace("i", "j")) == complex(str(ours).replace("i", "j"))
    except ValueError:
        return False

def compare(data:dict) -> list[str]:
    """Differences between the gridlabd JSON `data` and the registered
    classes of module `assert`, one line each"""
    # pylint: disable=too-many-locals,too-many-branches
    Class.reset()
    model = Model()
    model.load_module("assert")
    module = importlib.import_module("assert")
    diffs = []
    types = data.get("types", {})
    expected = [name for name, info in data["classes"].items() if info.get("module") == "assert"]
    actual = [oclass.name for oclass in module.classes()]
    if expected != actual:
        diffs.append(f"classes: gridlabd {expected}, arras {actual}")
    for name in expected:
        info = data["classes"][name]
        oclass = Class.find(name, module="assert")
        if oclass is None:
            continue
        if int(info.get("trl", 0)) != oclass.trl:
            diffs.append(f"{name}: trl gridlabd {info.get('trl')}, arras {oclass.trl}")
        props = {key: value for key, value in info.items() if key not in CLASS_ATTRIBUTES}
        mine = {prop.name: prop for prop in oclass.properties()}
        if list(props) != list(mine):
            diffs.append(f"{name}: properties gridlabd {list(props)}, arras {list(mine)}")
        for pname, pinfo in props.items():
            prop = mine.get(pname)
            if prop is None:
                continue
            checks = {
                "type": (pinfo.get("type"), prop.ptype),
                "access": (pinfo.get("access", "PUBLIC"), prop.access),
                "unit": (pinfo.get("unit"), prop.unit),
                "keywords": (_keywords(pinfo.get("keywords")), _keywords(prop.keywords)),
                "default": (pinfo.get("default", types.get(pinfo.get("type"), {}).get("default")), prop.default),
                "description": (pinfo.get("description"), prop.description),
                "flags": (sorted(x for x in (pinfo.get("flags") or "").split("|") if x),
                    sorted(key for key, bit in FLAGS.items() if bit and prop.flags & bit == bit)),
            }
            for key, (theirs, ours) in checks.items():
                if not _same(theirs, ours):
                    diffs.append(f"{name}.{pname}: {key} gridlabd {theirs!r}, arras {ours!r}")
    glob = data.get("globals", {}).get("assert::message_flags")
    item = model.globals.find("assert::message_flags")
    if glob is None or item is None:
        diffs.append(f"assert::message_flags: gridlabd {glob is not None}, arras {item is not None}")
    else:
        if glob.get("type") != item.ptype:
            diffs.append(f"assert::message_flags: type gridlabd {glob.get('type')}, arras {item.ptype}")
        if _keywords(glob.get("keywords")) and _keywords(glob.get("keywords")) != _keywords(item.keywords):
            diffs.append(f"assert::message_flags: keywords gridlabd {glob.get('keywords')}, arras {item.keywords}")
    Class.reset()
    return diffs

def main(path:str=DATA) -> int:
    """Run the comparison and print the differences"""
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    diffs = compare(data)
    for line in diffs:
        print(line)
    version = data.get("globals", {}).get("version", {}).get("value", data.get("version"))
    print(f"{len(diffs)} differences from gridlabd {version}")
    return len(diffs)

if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
