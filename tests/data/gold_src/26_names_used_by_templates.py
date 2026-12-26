"""Field and class names that generated code once used for itself."""

from yidl_undoable import *


def total(schema, state):
    return schema + state


@undoable
class Record:
    schema: int = managed(default=1)
    state: int = managed(default=2)
    property: int = managed(default=3)
    fact: int = managed(default=4)
    field_name: int = managed(default=5)
    _HAS_DEFAULT_FACTORY: int = classvar(default=6)
    plain: int = field(default=7)


@undoable
class schema:
    state: int = initvar(default=1)
    schema: int = const(default=2)
    fact: int = lazy(default_factory=total)
    property: list = transient(default_factory=list)
    field_name: dict = local_store(default_factory=dict)


@undoable
class property:
    value: int = managed(default=8)


NAMES = ("schema", "state", "property", "fact", "field_name")
h = UndoRedoManager()
a = Record(transaction_manager=h)
b = Record(schema=10, state=20, property=30, fact=40, field_name=50, transaction_manager=h)
kinds = schema(state=3, transaction_manager=h)
other = property(transaction_manager=h)
h.initialize(a, b, kinds, other)

assert [getattr(a, name) for name in NAMES] == [1, 2, 3, 4, 5]
assert [getattr(b, name) for name in NAMES] == [10, 20, 30, 40, 50]
assert a._HAS_DEFAULT_FACTORY == 6 and a.plain == b.plain == 7
assert list(Record.__init__.__annotations__) == [*NAMES, "plain"]

with h.begin():
    for name in NAMES:
        setattr(a, name, getattr(a, name) + 100)
    assert [getattr(a.current, name) for name in NAMES] == [1, 2, 3, 4, 5]
    assert [getattr(a.working, name) for name in NAMES] == [101, 102, 103, 104, 105]
    other.value = 9
assert [getattr(a, name) for name in NAMES] == [101, 102, 103, 104, 105]
assert h.undo()
assert [getattr(a, name) for name in NAMES] == [1, 2, 3, 4, 5] and other.value == 8
assert h.redo() and a.state == 102 and other.value == 9

assert kinds.schema == 2 and kinds.fact == 5
assert kinds.property == [] and kinds.field_name == {}
kinds.field_name["x"] = 1
assert kinds.field_name == {"x": 1}
