import pytest
from yidl_undoable import *


@undoable
class Pair:
    a: int = managed(default=0)
    b: int = managed(default=0)
    items: tuple = managed(default=(), thaw=list, freeze=tuple)


h = UndoRedoManager()
x = Pair(transaction_manager=h)
h.initialize(x)
assert not h.can_undo() and not h.undo() and not h.redo()
with h.begin() as t:
    x.a = 1
    assert not h.can_undo() and not h.can_redo()
    with pytest.raises(RuntimeError):
        h.undo()
with h.begin():
    x.b = 2
assert h.frame_count == 3
assert h.undo() and x.a == 1 and x.b == 0
assert h.redo() and x.b == 2
assert h.undo()
h.begin()
x.a = 99
h.rollback()
assert h.can_redo() and x.a == 1
with h.begin() as branch_token:
    x.a = 3
assert x.b == 0 and h.frame_count == 3 and h.frame_id == 3
assert h.cursor == 2 and branch_token.tx_id != h.frame_id
assert not h.can_redo()
assert h.undo() and x.a == 1 and x.b == 0
assert h.redo() and x.a == 3 and x.b == 0
with h.begin():
    assert x.working.items == []
assert h.frame_count == 4
versions = h._selection.epoch.nodes[x.node_id].fields["items"].frame_ids
assert versions == (0, 4)
with h.begin():
    pass
assert h.frame_count == 5


# One queued batch per operation, with facts fixed before later navigation.
pending = []
events = []
manager = UndoRedoManager(notification_queue=pending.append)
left = Pair(transaction_manager=manager)
right = Pair(transaction_manager=manager)
manager.initialize(left, right)
subscribe(left.current, events.append)
subscribe(right, events.append)
with manager.begin():
    left.a = 10
    left.a = 0
    left.working.items.append(1)
    left.working.items.clear()
assert not pending
manager.subscribe(events.append)
with manager.begin():
    left.b = 1
    with manager.begin():
        left.b = 2
        left.working.items.append(3)
    assert not pending
assert manager.undo() and manager.redo()
manager.begin()
left.b = 4
manager.rollback()
assert not manager.redo() and len(pending) == 4 and not events
for drain in pending:
    drain()
fields = frozenset({"b", "items"})
assert events == [
    ValueChangeEvent("commit", 1, 2, left.node_id, fields),
    HistoryEvent("commit", 1, 2),
    ValueChangeEvent("undo", 2, 1, left.node_id, fields),
    HistoryEvent("undo", 2, 1),
    ValueChangeEvent("redo", 1, 2, left.node_id, fields),
    HistoryEvent("redo", 1, 2),
    HistoryEvent("rollback", 2, 2),
]


# The window counts outer edits, independent of how many fields were written.
bounded = UndoRedoManager()
pair = Pair(transaction_manager=bounded)
bounded.initialize(pair)
original = bounded.snapshot()
for number in range(1, 504):
    with bounded.begin():
        pair.a = number
        if number == 1:
            pair.b = 42
assert bounded.max_undo_steps == bounded.undo_count == 500
assert bounded.frame_count == 501 and bounded.frame_id == 503
versions = bounded._selection.epoch.nodes[pair.node_id]
assert versions.presence == versions.fields["a"].frame_ids == tuple(range(3, 504))
assert versions.fields["b"].frame_ids == (1,)
assert original.roots[0].get("a") == 0
while bounded.undo():
    assert pair.a == bounded.frame_id and pair.b == 42
assert bounded.frame_id == 3 and bounded.redo_count == 500
assert bounded.redo() and bounded.redo()
bounded.max_undo_steps = 3
assert (bounded.undo_count, bounded.redo_count, bounded.frame_id) == (2, 1, 5)
assert bounded.redo() and pair.a == 6 and not bounded.redo()
bounded.max_undo_steps = 2
assert bounded.undo() and pair.a == 5
bounded.max_undo_steps = 8
assert (bounded.undo_count, bounded.redo_count) == (1, 1)
with bounded.begin():
    pair.a = 700
assert bounded.frame_id == 504 and not bounded.can_redo()
assert bounded.undo() and pair.a == 5
assert bounded.undo() and pair.a == 4 and pair.b == 42 and not bounded.undo()

pending.clear()
events.clear()
manager.max_undo_steps = 1
assert not pending and manager.frame_id == 2
with manager.begin():
    with manager.begin():
        left.b = 10
        right.a = 12
assert manager.undo_count == 1
manager.begin()
left.b = 11
manager.rollback()
assert manager.undo() and left.b == 2 and right.a == 0
assert manager.redo() and left.b == 10 and right.a == 12
manager.max_undo_steps = 0
assert manager.frame_count == 1 and not manager.can_undo()
assert len(pending) == 4
for drain in pending:
    drain()
assert [e.operation for e in events if type(e) is HistoryEvent] == [
    "commit", "rollback", "undo", "redo"
]
assert [(e.node_id, e.changed_fields) for e in events if isinstance(e, ValueChangeEvent)] == [
    (left.node_id, {"b"}), (right.node_id, {"a"})
] * 3
with manager.begin():
    left.b = 20
assert left.b == 20 and manager.frame_id == 4 and manager.undo_count == 0
manager.max_undo_steps = None
with manager.begin():
    left.b = 30
assert manager.undo() and left.b == 20 and not manager.undo()
