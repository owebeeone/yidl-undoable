"""Immutable completion facts and delivery for live manager subscriptions."""

import logging
from dataclasses import dataclass
from typing import Literal
from weakref import ref

from .facades import RuntimeFacade


@dataclass(frozen=True, slots=True)
class HistoryEvent:
    """A confirmed history operation, including a discard without navigation."""

    operation: Literal["commit", "rollback", "undo", "redo"]
    previous_frame_id: int
    current_frame_id: int


@dataclass(frozen=True, slots=True)
class ValueChangeEvent(HistoryEvent):
    """Direct managed fields whose committed values or availability changed."""

    node_id: int
    changed_fields: frozenset[str]
    previous_present: bool = True
    current_present: bool = True


def subscribe(instance, callback):
    """Observe one live undoable node across views. Return an unsubscribe function."""
    if not isinstance(instance, RuntimeFacade) or instance._u_pin is not None:
        raise TypeError("subscribe requires a live undoable instance")
    state = instance._u_state
    state.manager._available(state)
    return state.manager._subscribe(state.node_id, callback)


def _value_change(node_id, previous, current, history):
    was = node_id in previous.frame.present
    now = node_id in current.frame.present
    if not was and not now:
        return None
    if was != now:
        visible = current if now else previous
        changed = frozenset(visible.epoch.nodes[node_id].fields)
    else:
        before = previous.epoch.nodes[node_id].fields
        after = current.epoch.nodes[node_id].fields
        # Frozen edges are NodeRefs. Comparing these never walks child models.
        changed = set()
        for name, field in after.items():
            old = before[name].at(history.previous_frame_id)
            new = field.at(history.current_frame_id)
            if old is not new and old != new:
                changed.add(name)
        changed = frozenset(changed)
    if changed:
        return ValueChangeEvent(
            history.operation, history.previous_frame_id, history.current_frame_id,
            node_id, changed, was, now,
        )
    return None


def _batch(manager, operation, previous):
    history = HistoryEvent(operation, previous.frame.frame_id, manager.frame_id)
    events = {None: history}
    deliveries = []
    for key, (node_id, _) in manager._listeners.items():
        if node_id is not None and operation == "rollback":
            continue
        if node_id not in events:
            events[node_id] = _value_change(node_id, previous, manager._selection, history)
        event = events[node_id]
        if event is not None:
            deliveries.append((key, event))
    return tuple(deliveries)


def _report_failure(message):
    try:
        logging.getLogger(__name__).exception(message)
    except Exception:
        pass  # Logging failures must not replace the transaction outcome.


def _delivery(manager_ref, batch):
    # Pending work holds no callbacks, manager, selections or historical values.
    def drain():
        manager = manager_ref()
        if manager is None:
            return

        def deliver():
            for key, event in batch:
                registration = manager._listeners.get(key)
                if registration is not None:
                    try:
                        registration[1](event)
                    except Exception:
                        _report_failure("History listener failed")

        manager._call("history notification", deliver)

    return drain


def notify(manager, operation, previous):
    if not manager._listeners:
        return

    def dispatch():
        try:
            batch = _batch(manager, operation, previous)
            if batch:
                drain = _delivery(ref(manager), batch)
                if manager._notification_queue is None:
                    drain()
                else:
                    manager._notification_queue(drain)
        except Exception:
            _report_failure("History notification dispatch failed")

    manager._call("history notification dispatch", dispatch)
