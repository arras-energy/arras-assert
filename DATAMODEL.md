# `assert` data model

Classes of the `assert` module and their published properties, generated from `DATAMODEL.json` by `.github/datamodel.py`; don't edit this file, run `python3 .github/datamodel.py` instead.

Members are `type name [unit]`; an `object` property shows the class it refers to as `object~class~` when it refers to one class. Solid arrows are published inheritance (gridlabd `PT_INHERIT`): the class has its parent's properties. Dotted arrows are `object` properties that refer to another class of the module shown in the same diagram, labeled with the names of those properties. A parent class shown without members is drawn in full in another diagram. `DATAMODEL.json` has the keywords, flags, defaults, and descriptions.

## Overview

All the classes, with inheritance and references, without their members.

```mermaid
classDiagram
    direction LR
    class assert
    class double_assert
    class complex_assert
    class enum_assert
    class int_assert
```

## Classes

The classes with their published properties.

```mermaid
classDiagram
    direction LR
    class assert {
        enumeration status
        char1024 target
        char32 part
        enumeration relation
        char1024 value
        char1024 within
        char1024 lower
        char1024 upper
        char1024 group
        timestamp start
        timestamp stop
        double hold [s]
    }
    class double_assert {
        enumeration status
        enumeration once
        enumeration within_mode
        double value
        double within
        char1024 target
    }
    class complex_assert {
        enumeration status
        enumeration once
        enumeration operation
        complex value
        double within
        char1024 target
    }
    class enum_assert {
        enumeration status
        int32 value
        char1024 target
    }
    class int_assert {
        enumeration status
        enumeration once
        enumeration within_mode
        int32 value
        int32 within
        char1024 target
    }
```
