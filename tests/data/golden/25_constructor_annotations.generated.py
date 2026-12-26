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

        def __init__(self, *, transaction_manager, required, payload=_u_has_default_factory, seed=_u_has_default_factory, label=_u_has_default_factory, count=_u_has_default_factory):
            _u_node = self._u_start(transaction_manager)
            _u_node.inputs['required'] = required
            _u_node.inputs['payload'] = payload
            _u_node.inputs['seed'] = seed
            _u_node.inputs['label'] = label
            _u_node.inputs['count'] = count
            self._u_finish(_u_node)
        __init__.__annotations__ = {_u_fact['field_name']: _u_fact['annotation'] for _u_fact in _u_schema.fields if _u_fact['init'] and _u_fact['field_kind'] not in {'classvar', 'local_store'}}

        @_u_property
        def required(self):
            state = self._u_state
            if 'required' not in state.values:
                raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'required' + ': unresolved constructor field')
            return state.values['required']

        @required.setter
        def required(self, value):
            raise AttributeError('required' + ': const reference is read-only')

        @_u_property
        def payload(self):
            state = self._u_state
            if 'payload' not in state.values:
                raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'payload' + ': unresolved constructor field')
            return state.values['payload']

        @payload.setter
        def payload(self, value):
            raise AttributeError('payload' + ': const reference is read-only')

        @_u_property
        def seed(self):
            raise AttributeError('seed' + ': constructor-only input')

        @seed.setter
        def seed(self, value):
            raise AttributeError('seed' + ': constructor-only input')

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
        def count(self):
            self._u_state.manager._require_confirmed()
            state = self._u_state
            if self._u_pin is None and (state.constructing or state.manager._selection is None):
                if 'count' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'count' + ': unresolved constructor field')
                return state.values['count']
            return state.manager._read_managed(self, 'count')

        @count.setter
        def count(self, value):
            _u_capture_0.mutation_guard(self._u_state.manager)
            if self._u_state.constructing:
                raise _u_capture_0.transaction_error('count' + ': constructor baselines are read-only')
            self._u_state.manager._write_managed(self, 'count', value)

    class Model_Current(Model):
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
        def count(self):
            state = self._u_state
            state.manager._require_confirmed()
            if self._u_pin is None and (state.constructing or state.manager._selection is None):
                if 'count' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'count' + ': unresolved constructor field')
                return state.values['count']
            if self._u_pin is not None:
                return state.manager._read_managed(self, 'count')
            return state.manager._committed_value(self, 'count')

        @count.setter
        def count(self, value):
            _u_capture_0.mutation_guard(self._u_state.manager)
            raise _u_capture_0.transaction_error('count' + ': current managed facade is read-only')

    class Model_Working(Model):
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
        def count(self):
            self._u_state.manager._require_confirmed()
            state = self._u_state
            if self._u_pin is None and (state.constructing or state.manager._selection is None):
                if 'count' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'count' + ': unresolved constructor field')
                return state.values['count']
            return state.manager._read_managed(self, 'count')

        @count.setter
        def count(self, value):
            _u_capture_0.mutation_guard(self._u_state.manager)
            if self._u_state.constructing:
                raise _u_capture_0.transaction_error('count' + ': constructor baselines are read-only')
            self._u_state.manager._write_managed(self, 'count', value)
    Model.__undoable_views__ = {'default': Model, 'current': Model_Current, 'working': Model_Working}
    return Model
