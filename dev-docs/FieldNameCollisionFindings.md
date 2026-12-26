# Field-name collision findings

Date: 25 December 2026. Status: fixed on 26 December 2026; see
[What was changed](#what-was-changed). The rest of this document describes the
code before the fix. The user asked for the causes of three failing field names
to be traced and written up.

## Result

Seven field names make `@undoable` fail or return wrong data. None is refused
by the harvester. One, `schema`, is already documented as a known limitation.
The other six are not documented. Three of the seven return wrong data without
raising.

| Field name | Outcome | Silent | Cause |
| --- | --- | --- | --- |
| `state` | managed: `FrozenValueError: Model.state: unsupported stable value NodeState; declare freeze`. field, const, lazy, transient: the field holds the internal `NodeState` object | yes, except managed | [1](#1-a-constructor-argument-meets-the-constructors-own-local) |
| `self` | class build fails: `duplicate argument 'self' in function definition` | no | [1](#1-a-constructor-argument-meets-the-constructors-own-local) |
| `schema` (documented) | class build fails: `NameError: name 'schema' is not defined` | no | [2](#2-a-property-hides-a-name-the-class-body-reads) |
| `property` | class build fails: `TypeError: 'property' object is not callable`, when another field is declared after it | no | [2](#2-a-property-hides-a-name-the-class-body-reads) |
| `_HAS_DEFAULT_FACTORY` | as a classvar, every other field's default becomes this field's value | yes | [2](#2-a-property-hides-a-name-the-class-body-reads) |
| `fact` | the field holds its `UndoableMarker` declaration on the default view | yes | [3](#3-astichi-renames-the-property-not-the-loop-variable) |
| `field_name` | class build fails: `AttributeError: 'str' object has no attribute 'setter'` | no | [4](#4-a-value-slot-replaces-the-fields-identifier) |

The other 103 names tried behave exactly like a neutral name.

`harvest_undoable_definition` already refuses `default`, `current`, `working`,
`present`, `node_id`, `transaction_manager`, `__undoable_schema__`,
`__undoable_source__` and the `_u_`, `_y_` and `__undoable_` prefixes. The
end-user documentation does not list those.

`docs/API.md` ("Known field-name limitation") and `docs/Troubleshooting.md`
record the `schema` failure and state that arbitrary field-name support is not
claimed. This probe adds the cause, and shows the limitation is wider than that
one name. No test in `tests/` or example in `examples/` declares a field with
any of the seven names.

## Causes

Six of the seven trace to one template, `ClassBundle` in
`src/yidl_undoable/yidl/undoable_core.yidl`. The seventh, `field_name`, comes
from the value slot that the accessor and constructor templates share.

### 1. A constructor argument meets the constructor's own local

`ClassBundle` writes the constructor with a local called `state`, and each
field becomes a keyword argument through the parameter hole:

```python
def __init__(self, init_params__astichi_param_hole__, *, transaction_manager):
    state = self._u_start(transaction_manager)
```

`InitValue` then reads both through outward passes:

```python
astichi_pass(state, outer_bind=True).inputs[astichi_bind_external(field_name)] = astichi_pass(field_value__astichi_arg__, outer_bind=True)
```

For a field called `state` the generated constructor is:

```python
def __init__(self, *, transaction_manager, state=_HAS_DEFAULT_FACTORY, plain_name=_HAS_DEFAULT_FACTORY):
    state = self._u_start(transaction_manager)
    state.inputs['state'] = state
```

The argument is overwritten before it is stored. A managed field then fails
when the history tries to freeze a `NodeState`. The other kinds store it and
return it. `self` fails earlier, because Python refuses the duplicate argument.

### 2. A property hides a name the class body reads

`ClassBundle` reads three outside names directly in the class body: the
builder's `schema` argument (twice), the builtin `property` (as the decorator
on every accessor) and the module's `_HAS_DEFAULT_FACTORY` (as each argument's
default).

Python treats any name assigned in a class body as local to that body. A field
accessor is such an assignment. Once a field has one of those three names, the
class body stops looking outside for it:

- `schema`: `__undoable_schema__ = schema` runs before the property exists, so
  the lookup fails.
- `property`: the first `@property def property` succeeds and replaces the
  builtin. The next field's `@property` then calls a property object.
- `_HAS_DEFAULT_FACTORY`: a classvar of that name is assigned before
  `__init__` is defined, so every argument default becomes the classvar's
  value.

Astichi renames nothing here. The generated source is what the templates ask
for; the failure is Python's class-scope rule.

### 3. Astichi renames the property, not the loop variable

`ClassBundle` sets the constructor's annotations with a comprehension whose
loop variable is `fact`:

```python
__init__.__annotations__ = {
    fact["field_name"]: fact["annotation"]
    for fact in astichi_pass(schema, outer_bind=True).fields
    if fact["init"] and fact["field_kind"] not in {"classvar", "local_store"}
}
```

A field called `fact` puts a second `fact` in the same class body. Astichi
keeps the two apart by renaming one, and it renames the accessor:

```python
@property
def fact__astichi_scoped_1(self):
    ...

@fact__astichi_scoped_1.setter
def fact__astichi_scoped_1(self, value):
    ...
```

The default view then has no `fact` property. Reading `obj.fact` falls through
to the user's own class attribute, which is the `managed(...)` declaration. The
current and working views have no comprehension and keep a correct `fact`.

This affects managed, field, const, transient, initvar, classvar and
local-store fields. A lazy field was not affected.

### 4. A value slot replaces the field's identifier

The templates carry the field's name as a string through a value slot called
`field_name`:

```python
self._u_read_managed(astichi_bind_external(field_name))
```

The contributions supply the same field name as an identifier through `ident`
slots. When the field itself is called `field_name`, the value slot's
substitution also replaces those identifiers with the string:

```python
state.inputs['field_name'] = 'field_name'
...
@'field_name'.setter
def field_name(self, value):
```

The decorator line fails when the class body runs. Every field kind except
classvar is affected.

## Where each could be fixed

These are options, not decisions.

| Cause | In this package | Elsewhere |
| --- | --- | --- |
| 1 | Rename the constructor local into the reserved `_u_` namespace (the host line and six outward reads of `state`), or refuse `state` and `self` | None needed |
| 2 | Refuse `schema` and `property`, or stop reading them bare in the class body (rename the builder argument, alias the builtin under a `_u_` name) | None; this is Python's rule |
| 3 | Rename the loop variable into the `_u_` namespace | Astichi could refuse to rename a name supplied through an identifier slot, or rename the template's own name instead |
| 4 | Rename the value slot (34 `external field_name` lines, 98 uses), or refuse `field_name` | Astichi or YIDL could keep a value slot from matching an identifier supplied through a different slot |

Refusing names covers only the names found. Moving template-private names into
the `_u_` namespace removes causes 1, 3 and 4 for every field name, because the
harvester already refuses that prefix. Cause 2 needs the class body changed or
the names refused.

## Findings outside this package

Recorded here because this probe found them. None is authorised to change.

- **Astichi, cause 3.** Observation: hygiene renamed a public name supplied
  through an identifier slot and left the template's private loop variable.
  Impact: a silently missing accessor. Suggested improvement: treat a
  slot-supplied name as fixed. Confirmed on released Astichi 1.1.5 only.
- **Astichi or YIDL, cause 4.** Observation: a value slot's substitution
  reached identifiers that an identifier slot had supplied. Impact: any YIDL
  package that names a value slot with an ordinary word excludes that word as
  a user identifier. Not traced into the engine; which layer owns the fix is
  open.
- **YIDL Lifecycle.** `state`, `self`, `property` and `field_name` fail the
  same way there. `object` also fails, because its constructor calls
  `object.__new__` and the argument hides the builtin. Lifecycle was probed
  with a short list of names, not swept.

## Method

Each candidate name was declared as one of two fields on a fresh class. A fixed
script of operations ran against it: build, construct, read, edit inside a
transaction, undo, redo, read both views, compare, and construct with explicit
arguments. Each outcome was recorded with the field's name replaced by a
placeholder and compared with the outcomes for a neutral control name. Any
difference counted as a collision.

- Candidates: 110. Every identifier in the template bodies under
  `src/yidl_undoable/yidl/`, plus every attribute of `RuntimeFacade`, less
  Python keywords, Astichi marker names, double-underscore names and names the
  harvester already refuses.
- Field kinds: managed, field, const, lazy, binding, initvar, classvar,
  transient, local store.
- Both field orders, and both `@undoable()` and `@undoable(eq=True, order=True)`.
- Environment: CPython 3.12.12 on macOS arm64, this package from source at
  0.1.3, released Astichi 1.1.5 and YIDL 0.1.4, builder cache off.

## Limits

- A binding field could be checked only up to class build; the script does not
  supply a binding object, so construction fails for the control too.
- Names that appear neither in the templates nor on the facade were not tried.
  Double-underscore names were not tried.
- Inherited generated bases, `validate_commit` hooks and thaw options were not
  exercised.
- Only the Python lowering on 3.12 was run. The native engine and Python 3.13
  and 3.14 were not.
- Causes 3 and 4 were read from the generated source. Neither was traced into
  Astichi or YIDL.

## Reproduction

Run from the repository root with `src` on `PYTHONPATH`:

```python
import os

os.environ["YIDL_UNDOABLE_CACHE"] = "off"
from yidl_undoable import UndoRedoManager, classvar, managed, undoable


def outcome(names, make=managed):
    body = {"__annotations__": {name: int for name in names}}
    for position, name in enumerate(names, 1):
        body[name] = (make if name != "second" else managed)(default=position)
    try:
        cls = undoable(type("Model", (), body))
        history = UndoRedoManager()
        obj = cls(transaction_manager=history)
        history.initialize(obj)
        return repr([getattr(obj, name) for name in names])[:60]
    except Exception as error:
        return f"{type(error).__name__}: {error}"[:60]


for name in ("plain", "state", "schema", "fact", "property", "field_name", "self"):
    print(f"{name:11} first: {outcome([name, 'second']):62} last: {outcome(['second', name])}")
name = "_HAS_DEFAULT_FACTORY"
print(f"{name} as classvar, first: {outcome([name, 'second'], classvar)}  last: {outcome(['second', name], classvar)}")
```

Output on the environment above:

```text
plain       first: [1, 2]                                                         last: [1, 2]
state       first: FrozenValueError: Model.state: unsupported stable value Node   last: FrozenValueError: Model.state: unsupported stable value Node
schema      first: NameError: name 'schema' is not defined                        last: NameError: name 'schema' is not defined
fact        first: [UndoableMarker(marker=LifecycleMarker(kind='managed', defau   last: [1, UndoableMarker(marker=LifecycleMarker(kind='managed', de
property    first: TypeError: 'property' object is not callable                   last: [1, 2]
field_name  first: AttributeError: 'str' object has no attribute 'setter'         last: AttributeError: 'str' object has no attribute 'setter'
self        first: LifecycleDefinitionError: Model: Undoable AST generation/exe   last: LifecycleDefinitionError: Model: Undoable AST generation/exe
_HAS_DEFAULT_FACTORY as classvar, first: [1, 1]  last: [2, 2]
```

## What was changed

Six of the seven names now work: `state`, `schema`, `property`,
`_HAS_DEFAULT_FACTORY`, `fact` and `field_name`. The templates' own names, and
all their slots, now start with `_u_`, which the harvester already refuses for
fields. `self` is refused, as are eight double-underscore names. The
[reserved names](../docs/API.md#reserved-names) are listed in the API guide.

Class names had the same problem. `schema`, `property`, `base_cls` and
`_HAS_DEFAULT_FACTORY` now work. `AttributeError`, `NotImplemented` and
`isinstance` are refused.

`tests/test_template_names.py` and canonical story 26 cover both.

### Still open in Astichi

These need Astichi's Python engine on Python 3.13 or later. The native engine,
and the Python engine on 3.12, are not affected. Both were present before this
change, and the cause has not been traced.

| Field name | Outcome | Silent |
| --- | --- | --- |
| `_`, with `eq=True, order=True` | `__eq__` compares `self == other` instead of `self._ == other._`. The ordering tuples hold `self` instead of `self._` | yes |
| The name of a template hole, for example `properties`, `init_params` or `eq_steps` (21 names found) | `ValueError: incompatible demand-port declarations` while the class is built, when enough other fields are declared | no |

Some of those holes are in Dataclass's shared comparison templates, so renaming
holes in Undoable alone would not remove the second row.
