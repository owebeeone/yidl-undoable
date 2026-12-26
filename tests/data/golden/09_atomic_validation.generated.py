# Generated model: Checked
from yidl_undoable.undoable_markers import _HAS_DEFAULT_FACTORY as _u_has_default_factory
_u_property = property

def build_undoable_class(_u_base_cls, _u_schema):

    class Checked(_u_base_cls):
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

        def __init__(self, *, transaction_manager, value=_u_has_default_factory, items=_u_has_default_factory, valid=_u_has_default_factory, attack=_u_has_default_factory):
            _u_node = self._u_start(transaction_manager)
            _u_node.inputs['value'] = value
            _u_node.inputs['items'] = items
            _u_node.inputs['valid'] = valid
            _u_node.inputs['attack'] = attack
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
        def items(self):
            self._u_state.manager._require_confirmed()
            state = self._u_state
            if self._u_pin is None and (state.constructing or state.manager._selection is None):
                if 'items' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'items' + ': unresolved constructor field')
                return state.values['items']
            return state.manager._read_managed(self, 'items')

        @items.setter
        def items(self, value):
            _u_capture_0.mutation_guard(self._u_state.manager)
            if self._u_state.constructing:
                raise _u_capture_0.transaction_error('items' + ': constructor baselines are read-only')
            self._u_state.manager._write_managed(self, 'items', value)

        @_u_property
        def valid(self):
            state = self._u_state
            if 'valid' not in state.values:
                raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'valid' + ': unresolved constructor field')
            return state.values['valid']

        @valid.setter
        def valid(self, value):
            self._u_state.values['valid'] = value

        @_u_property
        def seen(self):
            state = self._u_state
            if 'seen' not in state.values:
                raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'seen' + ': unresolved constructor field')
            return state.values['seen']

        @seen.setter
        def seen(self, value):
            self._u_state.values['seen'] = value

        @_u_property
        def attack(self):
            state = self._u_state
            if 'attack' not in state.values:
                raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'attack' + ': unresolved constructor field')
            return state.values['attack']

        @attack.setter
        def attack(self, value):
            self._u_state.values['attack'] = value

    class Checked_Current(Checked):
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
        def items(self):
            state = self._u_state
            state.manager._require_confirmed()
            if self._u_pin is None and (state.constructing or state.manager._selection is None):
                if 'items' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'items' + ': unresolved constructor field')
                return state.values['items']
            if self._u_pin is not None:
                return state.manager._read_managed(self, 'items')
            return state.manager._committed_value(self, 'items')

        @items.setter
        def items(self, value):
            _u_capture_0.mutation_guard(self._u_state.manager)
            raise _u_capture_0.transaction_error('items' + ': current managed facade is read-only')

    class Checked_Working(Checked):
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
        def items(self):
            state = self._u_state
            if self._u_pin is not None or state.constructing or state.manager._selection is None:
                state.manager._require_confirmed()
                if self._u_pin is None and (state.constructing or state.manager._selection is None):
                    if 'items' not in state.values:
                        raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'items' + ': unresolved constructor field')
                    return state.values['items']
                return state.manager._read_managed(self, 'items')
            return state.manager._read_managed(self, 'items', allow_thaw=True)

        @items.setter
        def items(self, value):
            _u_capture_0.mutation_guard(self._u_state.manager)
            if self._u_state.constructing:
                raise _u_capture_0.transaction_error('items' + ': constructor baselines are read-only')
            self._u_state.manager._write_managed(self, 'items', value)
    Checked.__undoable_views__ = {'default': Checked, 'current': Checked_Current, 'working': Checked_Working}
    return Checked

# Generated model: Frozen
from yidl_undoable.undoable_markers import _HAS_DEFAULT_FACTORY as _u_has_default_factory
_u_property = property

def build_undoable_class(_u_base_cls, _u_schema):

    class Frozen(_u_base_cls):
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

        def __init__(self, *, transaction_manager, data=_u_has_default_factory):
            _u_node = self._u_start(transaction_manager)
            _u_node.inputs['data'] = data
            self._u_finish(_u_node)
        __init__.__annotations__ = {_u_fact['field_name']: _u_fact['annotation'] for _u_fact in _u_schema.fields if _u_fact['init'] and _u_fact['field_kind'] not in {'classvar', 'local_store'}}

        @_u_property
        def data(self):
            self._u_state.manager._require_confirmed()
            state = self._u_state
            if self._u_pin is None and (state.constructing or state.manager._selection is None):
                if 'data' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'data' + ': unresolved constructor field')
                return state.values['data']
            return state.manager._read_managed(self, 'data')

        @data.setter
        def data(self, value):
            _u_capture_0.mutation_guard(self._u_state.manager)
            if self._u_state.constructing:
                raise _u_capture_0.transaction_error('data' + ': constructor baselines are read-only')
            self._u_state.manager._write_managed(self, 'data', value)

    class Frozen_Current(Frozen):
        __slots__ = ()
        pass
        pass
        pass
        pass
        pass
        pass

        @_u_property
        def data(self):
            state = self._u_state
            state.manager._require_confirmed()
            if self._u_pin is None and (state.constructing or state.manager._selection is None):
                if 'data' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'data' + ': unresolved constructor field')
                return state.values['data']
            if self._u_pin is not None:
                return state.manager._read_managed(self, 'data')
            return state.manager._committed_value(self, 'data')

        @data.setter
        def data(self, value):
            _u_capture_0.mutation_guard(self._u_state.manager)
            raise _u_capture_0.transaction_error('data' + ': current managed facade is read-only')

    class Frozen_Working(Frozen):
        __slots__ = ()
        pass
        pass
        pass
        pass
        pass
        pass

        @_u_property
        def data(self):
            self._u_state.manager._require_confirmed()
            state = self._u_state
            if self._u_pin is None and (state.constructing or state.manager._selection is None):
                if 'data' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'data' + ': unresolved constructor field')
                return state.values['data']
            return state.manager._read_managed(self, 'data')

        @data.setter
        def data(self, value):
            _u_capture_0.mutation_guard(self._u_state.manager)
            if self._u_state.constructing:
                raise _u_capture_0.transaction_error('data' + ': constructor baselines are read-only')
            self._u_state.manager._write_managed(self, 'data', value)
    Frozen.__undoable_views__ = {'default': Frozen, 'current': Frozen_Current, 'working': Frozen_Working}
    return Frozen

# Generated model: MappingNode
from yidl_undoable.undoable_markers import _HAS_DEFAULT_FACTORY as _u_has_default_factory
_u_property = property

def build_undoable_class(_u_base_cls, _u_schema):

    class MappingNode(_u_base_cls):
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

        def __init__(self, *, transaction_manager, mapping=_u_has_default_factory):
            _u_node = self._u_start(transaction_manager)
            _u_node.inputs['mapping'] = mapping
            self._u_finish(_u_node)
        __init__.__annotations__ = {_u_fact['field_name']: _u_fact['annotation'] for _u_fact in _u_schema.fields if _u_fact['init'] and _u_fact['field_kind'] not in {'classvar', 'local_store'}}

        @_u_property
        def mapping(self):
            self._u_state.manager._require_confirmed()
            state = self._u_state
            if self._u_pin is None and (state.constructing or state.manager._selection is None):
                if 'mapping' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'mapping' + ': unresolved constructor field')
                return state.values['mapping']
            return state.manager._read_managed(self, 'mapping')

        @mapping.setter
        def mapping(self, value):
            _u_capture_0.mutation_guard(self._u_state.manager)
            if self._u_state.constructing:
                raise _u_capture_0.transaction_error('mapping' + ': constructor baselines are read-only')
            self._u_state.manager._write_managed(self, 'mapping', value)

    class MappingNode_Current(MappingNode):
        __slots__ = ()
        pass
        pass
        pass
        pass
        pass
        pass

        @_u_property
        def mapping(self):
            state = self._u_state
            state.manager._require_confirmed()
            if self._u_pin is None and (state.constructing or state.manager._selection is None):
                if 'mapping' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'mapping' + ': unresolved constructor field')
                return state.values['mapping']
            if self._u_pin is not None:
                return state.manager._read_managed(self, 'mapping')
            return state.manager._committed_value(self, 'mapping')

        @mapping.setter
        def mapping(self, value):
            _u_capture_0.mutation_guard(self._u_state.manager)
            raise _u_capture_0.transaction_error('mapping' + ': current managed facade is read-only')

    class MappingNode_Working(MappingNode):
        __slots__ = ()
        pass
        pass
        pass
        pass
        pass
        pass

        @_u_property
        def mapping(self):
            self._u_state.manager._require_confirmed()
            state = self._u_state
            if self._u_pin is None and (state.constructing or state.manager._selection is None):
                if 'mapping' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'mapping' + ': unresolved constructor field')
                return state.values['mapping']
            return state.manager._read_managed(self, 'mapping')

        @mapping.setter
        def mapping(self, value):
            _u_capture_0.mutation_guard(self._u_state.manager)
            if self._u_state.constructing:
                raise _u_capture_0.transaction_error('mapping' + ': constructor baselines are read-only')
            self._u_state.manager._write_managed(self, 'mapping', value)
    MappingNode.__undoable_views__ = {'default': MappingNode, 'current': MappingNode_Current, 'working': MappingNode_Working}
    return MappingNode
