# Generated model: Node
from yidl_undoable.undoable_markers import _HAS_DEFAULT_FACTORY as _u_has_default_factory
_u_property = property

def build_undoable_class(_u_base_cls, _u_schema):

    class Node(_u_base_cls):
        __slots__ = ()
        __undoable_schema__ = _u_schema
        pass
        pass
        pass
        pass
        pass
        pass
        pass
        pass
        pass

        def __init__(self, *, transaction_manager, label=_u_has_default_factory, children=_u_has_default_factory, identifier):
            _u_node = self._u_start(transaction_manager)
            _u_node.inputs['label'] = label
            _u_node.inputs['children'] = children
            _u_node.inputs['identifier'] = identifier
            self._u_finish(_u_node)
        __init__.__annotations__ = {_u_fact['field_name']: _u_fact['annotation'] for _u_fact in _u_schema.fields if _u_fact['init'] and _u_fact['field_kind'] not in {'classvar', 'local_store'}}

        @_u_property
        def label(self):
            self._u_state.manager._require_confirmed()
            state = self._u_state
            if self._u_pin is None and (state.constructing or state.manager._selection is None):
                if 'label' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'label' + ': unresolved constructor field')
                return state.values['label']
            return state.manager._read_managed(self, 'label')

        @label.setter
        def label(self, value):
            _u_capture_0.mutation_guard(self._u_state.manager)
            if self._u_state.constructing:
                raise _u_capture_0.transaction_error('label' + ': constructor baselines are read-only')
            self._u_state.manager._write_managed(self, 'label', value)

        @_u_property
        def children(self):
            self._u_state.manager._require_confirmed()
            state = self._u_state
            if self._u_pin is None and (state.constructing or state.manager._selection is None):
                if 'children' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'children' + ': unresolved constructor field')
                return state.values['children']
            return state.manager._read_managed(self, 'children')

        @children.setter
        def children(self, value):
            _u_capture_0.mutation_guard(self._u_state.manager)
            if self._u_state.constructing:
                raise _u_capture_0.transaction_error('children' + ': constructor baselines are read-only')
            self._u_state.manager._write_managed(self, 'children', value)

        @_u_property
        def identifier(self):
            state = self._u_state
            if 'identifier' not in state.values:
                raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'identifier' + ': unresolved constructor field')
            return state.values['identifier']

        @identifier.setter
        def identifier(self, value):
            raise AttributeError('identifier' + ': const reference is read-only')

        @_u_property
        def cache(self):
            state = self._u_state
            if 'cache' not in state.values:
                raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'cache' + ': unresolved constructor field')
            return state.values['cache']

        @cache.setter
        def cache(self, value):
            self._u_state.values['cache'] = value

    class Node_Current(Node):
        __slots__ = ()
        pass
        pass
        pass
        pass
        pass
        pass

        @_u_property
        def label(self):
            state = self._u_state
            state.manager._require_confirmed()
            if self._u_pin is None and (state.constructing or state.manager._selection is None):
                if 'label' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'label' + ': unresolved constructor field')
                return state.values['label']
            if self._u_pin is not None:
                return state.manager._read_managed(self, 'label')
            return state.manager._committed_value(self, 'label')

        @label.setter
        def label(self, value):
            _u_capture_0.mutation_guard(self._u_state.manager)
            raise _u_capture_0.transaction_error('label' + ': current managed facade is read-only')

        @_u_property
        def children(self):
            state = self._u_state
            state.manager._require_confirmed()
            if self._u_pin is None and (state.constructing or state.manager._selection is None):
                if 'children' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'children' + ': unresolved constructor field')
                return state.values['children']
            if self._u_pin is not None:
                return state.manager._read_managed(self, 'children')
            return state.manager._committed_value(self, 'children')

        @children.setter
        def children(self, value):
            _u_capture_0.mutation_guard(self._u_state.manager)
            raise _u_capture_0.transaction_error('children' + ': current managed facade is read-only')

    class Node_Working(Node):
        __slots__ = ()
        pass
        pass
        pass
        pass
        pass
        pass

        @_u_property
        def label(self):
            self._u_state.manager._require_confirmed()
            state = self._u_state
            if self._u_pin is None and (state.constructing or state.manager._selection is None):
                if 'label' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'label' + ': unresolved constructor field')
                return state.values['label']
            return state.manager._read_managed(self, 'label')

        @label.setter
        def label(self, value):
            _u_capture_0.mutation_guard(self._u_state.manager)
            if self._u_state.constructing:
                raise _u_capture_0.transaction_error('label' + ': constructor baselines are read-only')
            self._u_state.manager._write_managed(self, 'label', value)

        @_u_property
        def children(self):
            state = self._u_state
            if self._u_pin is not None or state.constructing or state.manager._selection is None:
                state.manager._require_confirmed()
                if self._u_pin is None and (state.constructing or state.manager._selection is None):
                    if 'children' not in state.values:
                        raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'children' + ': unresolved constructor field')
                    return state.values['children']
                return state.manager._read_managed(self, 'children')
            return state.manager._read_managed(self, 'children', allow_thaw=True)

        @children.setter
        def children(self, value):
            _u_capture_0.mutation_guard(self._u_state.manager)
            if self._u_state.constructing:
                raise _u_capture_0.transaction_error('children' + ': constructor baselines are read-only')
            self._u_state.manager._write_managed(self, 'children', value)
    Node.__undoable_views__ = {'default': Node, 'current': Node_Current, 'working': Node_Working}
    return Node
