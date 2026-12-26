# Generated model: Forward
from yidl_undoable.undoable_markers import _HAS_DEFAULT_FACTORY as _u_has_default_factory
_u_property = property

def build_undoable_class(_u_base_cls, _u_schema):

    class Forward(_u_base_cls):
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

        def __init__(self, *, transaction_manager, source=_u_has_default_factory, constant=_u_has_default_factory, value=_u_has_default_factory):
            _u_node = self._u_start(transaction_manager)
            _u_node.inputs['source'] = source
            _u_node.inputs['constant'] = constant
            _u_node.inputs['value'] = value
            self._u_finish(_u_node)
        __init__.__annotations__ = {_u_fact['field_name']: _u_fact['annotation'] for _u_fact in _u_schema.fields if _u_fact['init'] and _u_fact['field_kind'] not in {'classvar', 'local_store'}}

        @_u_property
        def source(self):
            state = self._u_state
            if 'source' not in state.values:
                raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'source' + ': unresolved constructor field')
            value = state.values['source']
            if value is _u_capture_0.missing:
                if 'source' in state.resolving:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'source' + ': recursive lazy provider')
                fact = state.schema.by_name['source']
                state.resolving.add('source')
                try:
                    value = self._u_factory(fact, 'default')
                finally:
                    state.resolving.remove('source')
                state.values['source'] = value
            return value

        @source.setter
        def source(self, value):
            state = self._u_state
            if state.values['source'] is not _u_capture_0.missing:
                raise AttributeError('source' + ': lazy reference is already initialized')
            state.values['source'] = value

        @_u_property
        def constant(self):
            state = self._u_state
            if 'constant' not in state.values:
                raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'constant' + ': unresolved constructor field')
            return state.values['constant']

        @constant.setter
        def constant(self, value):
            raise AttributeError('constant' + ': const reference is read-only')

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

    class Forward_Current(Forward):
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

    class Forward_Working(Forward):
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
    Forward.__undoable_views__ = {'default': Forward, 'current': Forward_Current, 'working': Forward_Working}
    return Forward

# Generated model: Reverse
from yidl_undoable.undoable_markers import _HAS_DEFAULT_FACTORY as _u_has_default_factory
_u_property = property

def build_undoable_class(_u_base_cls, _u_schema):

    class Reverse(_u_base_cls):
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

        def __init__(self, *, transaction_manager, value=_u_has_default_factory, constant=_u_has_default_factory, source=_u_has_default_factory):
            _u_node = self._u_start(transaction_manager)
            _u_node.inputs['value'] = value
            _u_node.inputs['constant'] = constant
            _u_node.inputs['source'] = source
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
        def constant(self):
            state = self._u_state
            if 'constant' not in state.values:
                raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'constant' + ': unresolved constructor field')
            return state.values['constant']

        @constant.setter
        def constant(self, value):
            raise AttributeError('constant' + ': const reference is read-only')

        @_u_property
        def source(self):
            state = self._u_state
            if 'source' not in state.values:
                raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'source' + ': unresolved constructor field')
            value = state.values['source']
            if value is _u_capture_0.missing:
                if 'source' in state.resolving:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'source' + ': recursive lazy provider')
                fact = state.schema.by_name['source']
                state.resolving.add('source')
                try:
                    value = self._u_factory(fact, 'default')
                finally:
                    state.resolving.remove('source')
                state.values['source'] = value
            return value

        @source.setter
        def source(self, value):
            state = self._u_state
            if state.values['source'] is not _u_capture_0.missing:
                raise AttributeError('source' + ': lazy reference is already initialized')
            state.values['source'] = value

    class Reverse_Current(Reverse):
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

    class Reverse_Working(Reverse):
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
    Reverse.__undoable_views__ = {'default': Reverse, 'current': Reverse_Current, 'working': Reverse_Working}
    return Reverse
