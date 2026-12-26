# Generated model: Model
from yidl_undoable.undoable_markers import _HAS_DEFAULT_FACTORY as _u_has_default_factory
_u_property = property

def build_undoable_class(_u_base_cls, _u_schema):

    class Model(_u_base_cls):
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

        def __init__(self, *, transaction_manager, value=_u_has_default_factory, scratch=_u_has_default_factory, sourced=_u_has_default_factory):
            _u_node = self._u_start(transaction_manager)
            _u_node.inputs['value'] = value
            _u_node.inputs['scratch'] = scratch
            _u_node.inputs['sourced'] = sourced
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
        def scratch(self):
            state = self._u_state
            if state.constructing:
                if 'scratch' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'scratch' + ': unresolved constructor field')
                return state.values['scratch']
            edit = state.manager._edit
            historical_pin = self._u_pin is not None and (not isinstance(self._u_pin, _u_capture_0.candidate_type))
            if edit is None or self._u_view == 'current' or historical_pin:
                if 'scratch' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'scratch' + ': unresolved constructor field')
                return state.values['scratch']
            key = (state.node_id, 'scratch')
            if key not in edit.transient:
                if 'scratch' in state.resolving:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'scratch' + ': recursive transient provider')
                state.resolving.add('scratch')
                try:
                    value = None
                    if 'scratch' not in state.values:
                        raise _u_capture_0__astichi_scoped_1.definition_error(f'{state.schema.name}.' + 'scratch' + ': unresolved constructor field')
                    value = state.values['scratch']
                finally:
                    state.resolving.remove('scratch')
                edit.transient[key] = value
            return edit.transient[key]

        @scratch.setter
        def scratch(self, value):
            edit = self._u_state.manager._require_edit()
            if self._u_view == 'current' or self._u_pin is not None:
                raise _u_capture_0.transaction_error('current transient facade is read-only')
            edit.transient[self.node_id, 'scratch'] = value

        @_u_property
        def sourced(self):
            state = self._u_state
            if state.constructing:
                if 'sourced' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'sourced' + ': unresolved constructor field')
                return state.values['sourced']
            edit = state.manager._edit
            historical_pin = self._u_pin is not None and (not isinstance(self._u_pin, _u_capture_0.candidate_type))
            if edit is None or self._u_view == 'current' or historical_pin:
                if 'sourced' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'sourced' + ': unresolved constructor field')
                return state.values['sourced']
            key = (state.node_id, 'sourced')
            if key not in edit.transient:
                if 'sourced' in state.resolving:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'sourced' + ': recursive transient provider')
                state.resolving.add('sourced')
                try:
                    value = None
                    fact = state.schema.by_name['sourced']
                    value = self._u_factory(fact, 'working_default')
                finally:
                    state.resolving.remove('sourced')
                edit.transient[key] = value
            return edit.transient[key]

        @sourced.setter
        def sourced(self, value):
            edit = self._u_state.manager._require_edit()
            if self._u_view == 'current' or self._u_pin is not None:
                raise _u_capture_0.transaction_error('current transient facade is read-only')
            edit.transient[self.node_id, 'sourced'] = value

        @_u_property
        def seen(self):
            state = self._u_state
            if 'seen' not in state.values:
                raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'seen' + ': unresolved constructor field')
            return state.values['seen']

        @seen.setter
        def seen(self, value):
            self._u_state.values['seen'] = value

    class Model_Current(Model):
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

    class Model_Working(Model):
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
    Model.__undoable_views__ = {'default': Model, 'current': Model_Current, 'working': Model_Working}
    return Model
