"""A user's name must not change what generated code does with its own names."""

from pathlib import Path
import re

import pytest
import yidl_undoable
from yidl_undoable import (
    UndoableDefinitionError,
    UndoRedoManager,
    binding,
    classvar,
    const,
    field,
    initvar,
    lazy,
    local_store,
    managed,
    transient,
    undoable,
)

ORDINARY = (
    "state",
    "schema",
    "property",
    "fact",
    "field_name",
    "_HAS_DEFAULT_FACTORY",
    "base_cls",
    "value",
    "class_name_0",
    "field_value",
    "getter",
    "getter_capture",
)
READABLE = (managed, field, const, lazy, transient, classvar)


def declare(name, annotations, body=None):
    return type(name, (), {"__annotations__": annotations, **(body or {})})


@pytest.mark.parametrize("subject_first", (True, False))
@pytest.mark.parametrize("options", ({}, {"eq": True, "order": True}), ids=("plain", "ordered"))
@pytest.mark.parametrize("make", READABLE, ids=lambda make: make.__name__)
@pytest.mark.parametrize("name", ORDINARY)
def test_field_keeps_its_own_value_beside_another(name, make, options, subject_first):
    order = (name, "other") if subject_first else ("other", name)
    body = {name: make(default=5), "other": managed(default=6)}
    model = undoable(**options)(
        declare("Model", dict.fromkeys(order, int), {key: body[key] for key in order})
    )
    history = UndoRedoManager()
    given = {"other": 8} if make is classvar else {name: 7, "other": 8}
    instance = model(transaction_manager=history)
    second = model(transaction_manager=history, **given)
    history.initialize(instance, second)
    assert (getattr(instance, name), instance.other) == (5, 6)
    assert (getattr(second, name), second.other) == (given.get(name, 5), 8)


@pytest.mark.parametrize("name", ORDINARY)
def test_each_of_several_fields_keeps_its_own_argument(name):
    # One Astichi engine confused an identifier slot with a field of that name
    # only when enough other fields were declared.
    order = ("one", "two", "three", "four", name, "six")
    model = undoable(eq=True, order=True)(
        declare("Model", dict.fromkeys(order, int), {key: managed() for key in order})
    )
    history = UndoRedoManager()
    values = {key: position for position, key in enumerate(order)}
    instance = model(transaction_manager=history, **values)
    history.initialize(instance)
    assert {key: getattr(instance, key) for key in order} == values


def test_template_slots_use_the_reserved_prefix():
    root = Path(yidl_undoable.__file__).parent / "yidl"
    for path in root.rglob("*.yidl"):
        source = path.read_text(encoding="utf-8")
        slots = {
            *re.findall(r"(\w+)__astichi_arg__", source),
            *re.findall(r"\b(?:ident|external) (\w+) =", source),
        }
        assert all(slot.startswith("_u_") for slot in slots), path.name


@pytest.mark.parametrize("name", ORDINARY)
@pytest.mark.parametrize(
    "marker",
    (
        lambda: initvar(default=5),
        lambda: local_store(default_factory=dict),
        lambda: binding(default=None),
        lambda: lazy(mutable=True),
    ),
    ids=("initvar", "local_store", "binding", "unset_lazy"),
)
def test_field_of_a_special_kind_leaves_its_neighbour_alone(name, marker):
    model = undoable(
        declare(
            "Model",
            {name: object, "other": int},
            {name: marker(), "other": managed(default=6)},
        )
    )
    history = UndoRedoManager()
    instance = model(transaction_manager=history)
    history.initialize(instance)
    assert instance.other == 6
    assert name in vars(model)


@pytest.mark.parametrize(
    "name", ("schema", "property", "base_cls", "_HAS_DEFAULT_FACTORY", "hash", "Model", "class_working")
)
def test_class_name_does_not_replace_a_generated_dependency(name):
    model = undoable(eq=True, order=True)(
        declare(name, {"value": int, "fixed": int}, {"value": managed(default=5), "fixed": const(default=6)})
    )
    history = UndoRedoManager()
    first = model(transaction_manager=history)
    second = model(value=7, transaction_manager=history)
    history.initialize(first, second)
    assert first < second and first != second
    assert (first.value, second.value, first.fixed) == (5, 7, 6)
    assert model.__name__ == name


@pytest.mark.parametrize(
    "name",
    (
        "self",
        "__init__",
        "__slots__",
        "__eq__",
        "__hash__",
        "__lt__",
        "__le__",
        "__gt__",
        "__ge__",
    ),
)
def test_field_name_with_a_fixed_meaning_is_refused(name):
    with pytest.raises(UndoableDefinitionError, match=f"{name}: reserved field name"):
        undoable(declare("Model", {name: int}))


def test_user_method_named_like_a_refused_field_is_still_allowed():
    class Model:
        value: int = managed(default=1)

        def __eq__(self, other):
            return True

    assert undoable(Model).__name__ == "Model"


@pytest.mark.parametrize(
    "name",
    (
        "AttributeError",
        "NotImplemented",
        "isinstance",
        "_u_base_cls",
        "_u_schema",
        "_u_property",
        "_u_has_default_factory",
        "_u_class_working",
    ),
)
def test_class_name_that_generated_code_must_read_is_refused(name):
    with pytest.raises(UndoableDefinitionError, match=f"{name}: reserved class name"):
        undoable(declare(name, {"value": int}, {"value": managed(default=1)}))
