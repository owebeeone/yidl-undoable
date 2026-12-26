# Generated model: Item
from yidl_undoable.undoable_markers import _HAS_DEFAULT_FACTORY as _u_has_default_factory
_u_property = property

def build_undoable_class(_u_base_cls, _u_schema):

    class Item(_u_base_cls):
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

        def __init__(self, *, transaction_manager, value=_u_has_default_factory, sequence=_u_has_default_factory, plain=_u_has_default_factory):
            _u_node = self._u_start(transaction_manager)
            _u_node.inputs['value'] = value
            _u_node.inputs['sequence'] = sequence
            _u_node.inputs['plain'] = plain
            self._u_finish(_u_node)
        __init__.__annotations__ = {_u_fact['field_name']: _u_fact['annotation'] for _u_fact in _u_schema.fields if _u_fact['init'] and _u_fact['field_kind'] not in {'classvar', 'local_store'}}

        @_u_property
        def value(self):
            self._u_state.manager._require_confirmed()
            state = self._u_state
            if self._u_pin is None and (state.constructing or state.manager._selection is None):
                if 'value' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'value' + ': unresolved constructor field')
                return state.values['value']
            return state.manager._read_managed(self, 'value')

        @value.setter
        def value(self, value):
            _u_capture_0.mutation_guard(self._u_state.manager)
            if self._u_state.constructing:
                raise _u_capture_0.transaction_error('value' + ': constructor baselines are read-only')
            self._u_state.manager._write_managed(self, 'value', value)

        @_u_property
        def sequence(self):
            self._u_state.manager._require_confirmed()
            state = self._u_state
            if self._u_pin is None and (state.constructing or state.manager._selection is None):
                if 'sequence' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'sequence' + ': unresolved constructor field')
                return state.values['sequence']
            return state.manager._read_managed(self, 'sequence')

        @sequence.setter
        def sequence(self, value):
            _u_capture_0.mutation_guard(self._u_state.manager)
            if self._u_state.constructing:
                raise _u_capture_0.transaction_error('sequence' + ': constructor baselines are read-only')
            self._u_state.manager._write_managed(self, 'sequence', value)

        @_u_property
        def plain(self):
            state = self._u_state
            if 'plain' not in state.values:
                raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'plain' + ': unresolved constructor field')
            return state.values['plain']

        @plain.setter
        def plain(self, value):
            self._u_state.values['plain'] = value

    class Item_Current(Item):
        __slots__ = ()
        pass
        pass
        pass
        pass
        pass
        pass

        @_u_property
        def value(self):
            state = self._u_state
            state.manager._require_confirmed()
            if self._u_pin is None and (state.constructing or state.manager._selection is None):
                if 'value' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'value' + ': unresolved constructor field')
                return state.values['value']
            if self._u_pin is not None:
                return state.manager._read_managed(self, 'value')
            return state.manager._committed_value(self, 'value')

        @value.setter
        def value(self, value):
            _u_capture_0.mutation_guard(self._u_state.manager)
            raise _u_capture_0.transaction_error('value' + ': current managed facade is read-only')

        @_u_property
        def sequence(self):
            state = self._u_state
            state.manager._require_confirmed()
            if self._u_pin is None and (state.constructing or state.manager._selection is None):
                if 'sequence' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'sequence' + ': unresolved constructor field')
                return state.values['sequence']
            if self._u_pin is not None:
                return state.manager._read_managed(self, 'sequence')
            return state.manager._committed_value(self, 'sequence')

        @sequence.setter
        def sequence(self, value):
            _u_capture_0.mutation_guard(self._u_state.manager)
            raise _u_capture_0.transaction_error('sequence' + ': current managed facade is read-only')

    class Item_Working(Item):
        __slots__ = ()
        pass
        pass
        pass
        pass
        pass
        pass

        @_u_property
        def value(self):
            self._u_state.manager._require_confirmed()
            state = self._u_state
            if self._u_pin is None and (state.constructing or state.manager._selection is None):
                if 'value' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'value' + ': unresolved constructor field')
                return state.values['value']
            return state.manager._read_managed(self, 'value')

        @value.setter
        def value(self, value):
            _u_capture_0.mutation_guard(self._u_state.manager)
            if self._u_state.constructing:
                raise _u_capture_0.transaction_error('value' + ': constructor baselines are read-only')
            self._u_state.manager._write_managed(self, 'value', value)

        @_u_property
        def sequence(self):
            state = self._u_state
            if self._u_pin is not None or state.constructing or state.manager._selection is None:
                state.manager._require_confirmed()
                if self._u_pin is None and (state.constructing or state.manager._selection is None):
                    if 'sequence' not in state.values:
                        raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'sequence' + ': unresolved constructor field')
                    return state.values['sequence']
                return state.manager._read_managed(self, 'sequence')
            return state.manager._read_managed(self, 'sequence', allow_thaw=True)

        @sequence.setter
        def sequence(self, value):
            _u_capture_0.mutation_guard(self._u_state.manager)
            if self._u_state.constructing:
                raise _u_capture_0.transaction_error('sequence' + ': constructor baselines are read-only')
            self._u_state.manager._write_managed(self, 'sequence', value)
    Item.__undoable_views__ = {'default': Item, 'current': Item_Current, 'working': Item_Working}
    return Item
