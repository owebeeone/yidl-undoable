import pytest
from yidl_undoable.history import FieldHistory
from yidl_undoable import UnavailableNodeError


def test_predecessor_and_trim_boundary():
    h = FieldHistory((3, 8), ("a", "b"))
    with pytest.raises(UnavailableNodeError):
        h.at(2)
    assert h.at(3) == h.at(6) == "a"
    assert h.trim(6) == FieldHistory((3,), ("a",))
    assert h.trim(2) == FieldHistory()


@pytest.mark.parametrize("limit, error", [(-1, ValueError), (True, TypeError), (1.0, TypeError), ("5", TypeError)])
def test_invalid_capacity(limit, error):
    from yidl_undoable import UndoRedoManager

    with pytest.raises(error):
        UndoRedoManager(max_undo_steps=limit)
    manager = UndoRedoManager(max_undo_steps=2)
    with pytest.raises(error):
        manager.max_undo_steps = limit
    assert manager.max_undo_steps == 2
