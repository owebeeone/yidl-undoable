import pytest
from yidl_undoable import *


@undoable
class Node:
    number: int = managed(default=0)
    children: tuple = managed(default=())
    resource: object = field(default="resource")


h = UndoRedoManager(absent_policy=ReadLastVisible())
c = Node(number=1, transaction_manager=h)
a = Node(children=(c,), transaction_manager=h)
b = Node(children=(c,), transaction_manager=h)
h.initialize(a, b)
old = h.snapshot()
changes = []
subscribe(c, changes.append)
subscribe(b, changes.append)
with pytest.raises(TypeError):
    subscribe(old.roots[0], changes.append)
assert old.roots[0].get("children")[0] is old.roots[1].get("children")[0]
with pytest.raises(AttributeError):
    old.node(c.node_id).get("resource")
with pytest.raises(AttributeError):
    old.node(c.node_id).get("unknown")
with h.begin():
    c.number = 99
    h.remove_root(a)
    b.children = ()
assert not a.present and not c.present
assert a.children[0].number == 1
assert c.number == 1
with h.begin():
    h.add_root(c)
    c.number = 2
assert c.number == 2 and a.children[0].number == 1
all_fields = frozenset({"number", "children"})
assert changes == [
    ValueChangeEvent("commit", 0, 1, c.node_id, all_fields, True, False),
    ValueChangeEvent("commit", 0, 1, b.node_id, frozenset({"children"})),
    ValueChangeEvent("commit", 1, 2, c.node_id, all_fields, False, True),
]
with pytest.raises(TypeError):
    subscribe(a.children[0], changes.append)
assert a.children[0]._u_pin is not None
with h.begin():
    with pytest.raises(TransactionRequiredError):
        a.children[0].number = 4
    new = Node(number=3, transaction_manager=h)
    h.add_root(new)
future = h.snapshot()
assert future.node(new.node_id).get("number") == 3
assert h.undo()
with h.begin():
    c.number = 5
assert c.number == 5 and future.node(new.node_id).get("number") == 3
with h.begin():
    with pytest.raises(UnavailableNodeError):
        h.add_root(new)
with pytest.raises(ObjectAbsentError):
    h.snapshot().node(new.node_id)
assert old.node(c.node_id).get("number") == 1
strict = UndoRedoManager()
s = Node(transaction_manager=strict)
strict.initialize(s)
with strict.begin():
    strict.remove_root(s)
with pytest.raises(ObjectAbsentError):
    _ = s.number
assert s.resource == "resource" and not s.present
with strict.begin():
    strict.add_root(s)
assert s.number == 0
# Snapshot during edit selects committed roots and values.
with h.begin():
    c.number = 8
    during = h.snapshot()
    assert during.node(c.node_id).get("number") == 5


parent_changes = []
subscribe(b, parent_changes.append)
with h.begin():
    b.children = (c,)
with h.begin():
    c.number = 11
assert len(parent_changes) == 1
assert parent_changes[0].changed_fields == frozenset({"children"})


# A removed parent pins its original descendant values through repeated eviction.
limited = UndoRedoManager(max_undo_steps=1, absent_policy=ReadLastVisible())
leaf = Node(number=1, transaction_manager=limited)
middle = Node(children=(leaf,), transaction_manager=limited)
parent = Node(children=(middle,), transaction_manager=limited)
limited.initialize(parent, middle)
saved = limited.snapshot()
with limited.begin():
    limited.remove_root(parent)
    leaf.number = 2
for n in range(3, 8):
    with limited.begin():
        leaf.number = n
pinned_leaf = parent.children[0].children[0]
assert pinned_leaf.present and pinned_leaf.number == 1 and leaf.number == 7
assert limited._selection.epoch.nodes[leaf.node_id].fields["number"].values == (1, 6, 7)
assert limited.undo() and leaf.number == 6
with limited.begin():
    limited.add_root(parent)
assert parent.children[0].children[0].number == 6
limited.max_undo_steps = 0
assert limited._selection.epoch.nodes[leaf.node_id].fields["number"].values == (6,)
assert pinned_leaf.number == saved.roots[0].get("children")[0].get("children")[0].get("number") == 1
