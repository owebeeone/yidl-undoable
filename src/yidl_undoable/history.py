"""Immutable sparse storage. Epoch replacement is the only publication boundary."""

from bisect import bisect_right
from dataclasses import dataclass
from types import MappingProxyType
from .errors import UnavailableNodeError
from .values import refs


@dataclass(frozen=True, slots=True)
class FieldHistory:
    frame_ids: tuple = ()
    values: tuple = ()

    def at(self, frame_id):
        index = bisect_right(self.frame_ids, frame_id) - 1
        if index < 0:
            raise UnavailableNodeError(f"no field baseline at frame {frame_id}")
        return self.values[index]

    def trim(self, frame_id):
        stop = bisect_right(self.frame_ids, frame_id)
        return FieldHistory(self.frame_ids[:stop], self.values[:stop])

    def compact(self, baseline, pins):
        # Keep the predecessor at the window boundary and all later writes.
        start = max(0, bisect_right(self.frame_ids, baseline) - 1)
        if not start:
            return self
        older = sorted({
            bisect_right(self.frame_ids, pin) - 1
            for pin in pins if pin < self.frame_ids[start]
        })
        return FieldHistory(
            tuple(self.frame_ids[i] for i in older) + self.frame_ids[start:],
            tuple(self.values[i] for i in older) + self.values[start:],
        )


@dataclass(frozen=True, slots=True)
class FrameRecord:
    frame_id: int
    roots: tuple
    present: frozenset


@dataclass(frozen=True, slots=True)
class NodeHistory:
    schema: object
    fields: object
    presence: tuple


@dataclass(frozen=True, slots=True)
class HistoryEpoch:
    nodes: object
    frames: tuple


@dataclass(frozen=True, slots=True)
class PublishedSelection:
    epoch: HistoryEpoch
    cursor: int

    @property
    def frame(self):
        return self.epoch.frames[self.cursor]

    def limited(self, limit, read_last_visible):
        # Keep the nearest undo steps first, then fill remaining space with redo.
        start = max(0, self.cursor - limit)
        frames = self.epoch.frames[start : start + limit + 1]
        nodes = self.epoch.nodes
        if frames[-1] is not self.epoch.frames[-1]:
            nodes = nodes_through(nodes, frames[-1].frame_id)
        if start:
            nodes = compact_nodes(nodes, frames[0], read_last_visible)
        return PublishedSelection(HistoryEpoch(immutable(nodes), frames), self.cursor - start)


@dataclass(frozen=True, slots=True)
class PreparedCommit:
    selection: PublishedSelection


def immutable(mapping):
    return MappingProxyType(dict(mapping))


def nodes_through(nodes, cutoff):
    """Drop future-only nodes and versions on a branch or capacity reduction."""
    result = {}
    for node_id, node in nodes.items():
        stop = bisect_right(node.presence, cutoff)
        if stop:
            fields = {name: field.trim(cutoff) for name, field in node.fields.items()}
            result[node_id] = NodeHistory(node.schema, immutable(fields), node.presence[:stop])
    return result


def _historical_pins(nodes, baseline):
    """Find old revisions reachable through last-visible absent parents."""
    pending = []
    for node_id, node in nodes.items():
        if node_id not in baseline.present:
            stop = bisect_right(node.presence, baseline.frame_id)
            if stop:
                pending.append((node_id, node.presence[stop - 1]))
    pins = {}
    while pending:
        node_id, frame_id = pending.pop()
        seen = pins.setdefault(node_id, set())
        if frame_id in seen:
            continue
        seen.add(frame_id)
        for field in nodes[node_id].fields.values():
            pending.extend((child, frame_id) for child in refs(field.at(frame_id)))
    return pins


def compact_nodes(nodes, baseline, read_last_visible):
    """Compact only the new epoch. Absent nodes retain a reattachment baseline."""
    pins = _historical_pins(nodes, baseline) if read_last_visible else {}
    result = {}
    for node_id, node in nodes.items():
        start = max(0, bisect_right(node.presence, baseline.frame_id) - 1)
        fields = {
            name: field.compact(baseline.frame_id, pins.get(node_id, ()))
            for name, field in node.fields.items()
        }
        result[node_id] = NodeHistory(node.schema, immutable(fields), node.presence[start:])
    return result
