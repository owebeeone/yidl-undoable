# Generated model: Custom
from yidl_undoable.undoable_markers import _HAS_DEFAULT_FACTORY as _u_has_default_factory
_u_property = property

def build_undoable_class(_u_base_cls, _u_schema):

    class Custom(_u_base_cls):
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

        def __init__(self, *, transaction_manager, value=_u_has_default_factory):
            _u_node = self._u_start(transaction_manager)
            _u_node.inputs['value'] = value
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

    class Custom_Current(Custom):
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

    class Custom_Working(Custom):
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
    Custom.__undoable_views__ = {'default': Custom, 'current': Custom_Current, 'working': Custom_Working}
    return Custom

# Generated model: Fields
from yidl_undoable.undoable_markers import _HAS_DEFAULT_FACTORY as _u_has_default_factory
_u_property = property

def build_undoable_class(_u_base_cls, _u_schema):

    class Fields(_u_base_cls):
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
        class_value = _u_schema.by_name['class_value']['default_value']

        def __init__(self, *, transaction_manager, seed=_u_has_default_factory, constant=_u_has_default_factory, plain=_u_has_default_factory, resource=_u_has_default_factory, delayed=_u_has_default_factory, replaceable=_u_has_default_factory, temporary=_u_has_default_factory, value=_u_has_default_factory):
            _u_node = self._u_start(transaction_manager)
            _u_node.inputs['seed'] = seed
            _u_node.inputs['constant'] = constant
            _u_node.inputs['plain'] = plain
            _u_node.inputs['resource'] = resource
            _u_node.inputs['delayed'] = delayed
            _u_node.inputs['replaceable'] = replaceable
            _u_node.inputs['temporary'] = temporary
            _u_node.inputs['value'] = value
            self._u_finish(_u_node)
        __init__.__annotations__ = {_u_fact['field_name']: _u_fact['annotation'] for _u_fact in _u_schema.fields if _u_fact['init'] and _u_fact['field_kind'] not in {'classvar', 'local_store'}}

        @_u_property
        def seed(self):
            raise AttributeError('seed' + ': constructor-only input')

        @seed.setter
        def seed(self, value):
            raise AttributeError('seed' + ': constructor-only input')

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
        def plain(self):
            state = self._u_state
            if 'plain' not in state.values:
                raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'plain' + ': unresolved constructor field')
            return state.values['plain']

        @plain.setter
        def plain(self, value):
            self._u_state.values['plain'] = value

        @_u_property
        def resource(self):
            state = self._u_state
            if 'resource' not in state.values:
                raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'resource' + ': unresolved constructor field')
            return state.values['resource']

        @resource.setter
        def resource(self, value):
            state = self._u_state
            result = None
            validator = _u_capture_0.scalar_binding
            result = state.manager._call(f'{state.schema.name}.' + 'resource' + ': binding validation', lambda: validator('resource', value))
            state.values['resource'] = result

        @_u_property
        def cache(self):
            state = self._u_state
            if 'cache' not in state.values:
                raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'cache' + ': unresolved constructor field')
            return state.values['cache']

        @cache.setter
        def cache(self, value):
            self._u_state.values['cache'] = value

        @_u_property
        def delayed(self):
            state = self._u_state
            if 'delayed' not in state.values:
                raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'delayed' + ': unresolved constructor field')
            value = state.values['delayed']
            if value is _u_capture_0.missing:
                if 'delayed' in state.resolving:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'delayed' + ': recursive lazy provider')
                fact = state.schema.by_name['delayed']
                state.resolving.add('delayed')
                try:
                    value = self._u_factory(fact, 'default')
                finally:
                    state.resolving.remove('delayed')
                state.values['delayed'] = value
            return value

        @delayed.setter
        def delayed(self, value):
            state = self._u_state
            if state.values['delayed'] is not _u_capture_0.missing:
                raise AttributeError('delayed' + ': lazy reference is already initialized')
            state.values['delayed'] = value

        @_u_property
        def replaceable(self):
            state = self._u_state
            if 'replaceable' not in state.values:
                raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'replaceable' + ': unresolved constructor field')
            value = state.values['replaceable']
            if value is _u_capture_0.missing:
                if 'replaceable' in state.resolving:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'replaceable' + ': recursive lazy provider')
                fact = state.schema.by_name['replaceable']
                state.resolving.add('replaceable')
                try:
                    value = fact['default_value']
                finally:
                    state.resolving.remove('replaceable')
                state.values['replaceable'] = value
            return value

        @replaceable.setter
        def replaceable(self, value):
            self._u_state.values['replaceable'] = value

        @_u_property
        def temporary(self):
            state = self._u_state
            if state.constructing:
                if 'temporary' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'temporary' + ': unresolved constructor field')
                return state.values['temporary']
            edit = state.manager._edit
            historical_pin = self._u_pin is not None and (not isinstance(self._u_pin, _u_capture_0.candidate_type))
            if edit is None or self._u_view == 'current' or historical_pin:
                if 'temporary' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'temporary' + ': unresolved constructor field')
                return state.values['temporary']
            key = (state.node_id, 'temporary')
            if key not in edit.transient:
                if 'temporary' in state.resolving:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'temporary' + ': recursive transient provider')
                state.resolving.add('temporary')
                try:
                    value = None
                    fact = state.schema.by_name['temporary']
                    value = self._u_factory(fact, 'working_default')
                finally:
                    state.resolving.remove('temporary')
                edit.transient[key] = value
            return edit.transient[key]

        @temporary.setter
        def temporary(self, value):
            edit = self._u_state.manager._require_edit()
            if self._u_view == 'current' or self._u_pin is not None:
                raise _u_capture_0.transaction_error('current transient facade is read-only')
            edit.transient[self.node_id, 'temporary'] = value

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

    class Fields_Current(Fields):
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

    class Fields_Working(Fields):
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
    Fields.__undoable_views__ = {'default': Fields, 'current': Fields_Current, 'working': Fields_Working}
    return Fields

# Generated model: Sub
from yidl_undoable.undoable_markers import _HAS_DEFAULT_FACTORY as _u_has_default_factory
_u_property = property

def build_undoable_class(_u_base_cls, _u_schema):

    class Sub(_u_base_cls):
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
        class_value = _u_schema.by_name['class_value']['default_value']

        def __init__(self, *, transaction_manager, seed=_u_has_default_factory, constant=_u_has_default_factory, plain=_u_has_default_factory, resource=_u_has_default_factory, delayed=_u_has_default_factory, replaceable=_u_has_default_factory, temporary=_u_has_default_factory, value=_u_has_default_factory, extra=_u_has_default_factory):
            _u_node = self._u_start(transaction_manager)
            _u_node.inputs['seed'] = seed
            _u_node.inputs['constant'] = constant
            _u_node.inputs['plain'] = plain
            _u_node.inputs['resource'] = resource
            _u_node.inputs['delayed'] = delayed
            _u_node.inputs['replaceable'] = replaceable
            _u_node.inputs['temporary'] = temporary
            _u_node.inputs['value'] = value
            _u_node.inputs['extra'] = extra
            self._u_finish(_u_node)
        __init__.__annotations__ = {_u_fact['field_name']: _u_fact['annotation'] for _u_fact in _u_schema.fields if _u_fact['init'] and _u_fact['field_kind'] not in {'classvar', 'local_store'}}

        @_u_property
        def seed(self):
            raise AttributeError('seed' + ': constructor-only input')

        @seed.setter
        def seed(self, value):
            raise AttributeError('seed' + ': constructor-only input')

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
        def plain(self):
            state = self._u_state
            if 'plain' not in state.values:
                raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'plain' + ': unresolved constructor field')
            return state.values['plain']

        @plain.setter
        def plain(self, value):
            self._u_state.values['plain'] = value

        @_u_property
        def resource(self):
            state = self._u_state
            if 'resource' not in state.values:
                raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'resource' + ': unresolved constructor field')
            return state.values['resource']

        @resource.setter
        def resource(self, value):
            state = self._u_state
            result = None
            validator = _u_capture_0.scalar_binding
            result = state.manager._call(f'{state.schema.name}.' + 'resource' + ': binding validation', lambda: validator('resource', value))
            state.values['resource'] = result

        @_u_property
        def cache(self):
            state = self._u_state
            if 'cache' not in state.values:
                raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'cache' + ': unresolved constructor field')
            return state.values['cache']

        @cache.setter
        def cache(self, value):
            self._u_state.values['cache'] = value

        @_u_property
        def delayed(self):
            state = self._u_state
            if 'delayed' not in state.values:
                raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'delayed' + ': unresolved constructor field')
            value = state.values['delayed']
            if value is _u_capture_0.missing:
                if 'delayed' in state.resolving:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'delayed' + ': recursive lazy provider')
                fact = state.schema.by_name['delayed']
                state.resolving.add('delayed')
                try:
                    value = self._u_factory(fact, 'default')
                finally:
                    state.resolving.remove('delayed')
                state.values['delayed'] = value
            return value

        @delayed.setter
        def delayed(self, value):
            state = self._u_state
            if state.values['delayed'] is not _u_capture_0.missing:
                raise AttributeError('delayed' + ': lazy reference is already initialized')
            state.values['delayed'] = value

        @_u_property
        def replaceable(self):
            state = self._u_state
            if 'replaceable' not in state.values:
                raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'replaceable' + ': unresolved constructor field')
            value = state.values['replaceable']
            if value is _u_capture_0.missing:
                if 'replaceable' in state.resolving:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'replaceable' + ': recursive lazy provider')
                fact = state.schema.by_name['replaceable']
                state.resolving.add('replaceable')
                try:
                    value = fact['default_value']
                finally:
                    state.resolving.remove('replaceable')
                state.values['replaceable'] = value
            return value

        @replaceable.setter
        def replaceable(self, value):
            self._u_state.values['replaceable'] = value

        @_u_property
        def temporary(self):
            state = self._u_state
            if state.constructing:
                if 'temporary' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'temporary' + ': unresolved constructor field')
                return state.values['temporary']
            edit = state.manager._edit
            historical_pin = self._u_pin is not None and (not isinstance(self._u_pin, _u_capture_0.candidate_type))
            if edit is None or self._u_view == 'current' or historical_pin:
                if 'temporary' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'temporary' + ': unresolved constructor field')
                return state.values['temporary']
            key = (state.node_id, 'temporary')
            if key not in edit.transient:
                if 'temporary' in state.resolving:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'temporary' + ': recursive transient provider')
                state.resolving.add('temporary')
                try:
                    value = None
                    fact = state.schema.by_name['temporary']
                    value = self._u_factory(fact, 'working_default')
                finally:
                    state.resolving.remove('temporary')
                edit.transient[key] = value
            return edit.transient[key]

        @temporary.setter
        def temporary(self, value):
            edit = self._u_state.manager._require_edit()
            if self._u_view == 'current' or self._u_pin is not None:
                raise _u_capture_0.transaction_error('current transient facade is read-only')
            edit.transient[self.node_id, 'temporary'] = value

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
        def extra(self):
            self._u_state.manager._require_confirmed()
            state = self._u_state
            if self._u_pin is None and (state.constructing or state.manager._selection is None):
                if 'extra' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'extra' + ': unresolved constructor field')
                return state.values['extra']
            return state.manager._read_managed(self, 'extra')

        @extra.setter
        def extra(self, value):
            _u_capture_0.mutation_guard(self._u_state.manager)
            if self._u_state.constructing:
                raise _u_capture_0.transaction_error('extra' + ': constructor baselines are read-only')
            self._u_state.manager._write_managed(self, 'extra', value)

    class Sub_Current(Sub):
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
        def extra(self):
            state = self._u_state
            state.manager._require_confirmed()
            if self._u_pin is None and (state.constructing or state.manager._selection is None):
                if 'extra' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'extra' + ': unresolved constructor field')
                return state.values['extra']
            if self._u_pin is not None:
                return state.manager._read_managed(self, 'extra')
            return state.manager._committed_value(self, 'extra')

        @extra.setter
        def extra(self, value):
            _u_capture_0.mutation_guard(self._u_state.manager)
            raise _u_capture_0.transaction_error('extra' + ': current managed facade is read-only')

    class Sub_Working(Sub):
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
        def extra(self):
            self._u_state.manager._require_confirmed()
            state = self._u_state
            if self._u_pin is None and (state.constructing or state.manager._selection is None):
                if 'extra' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'extra' + ': unresolved constructor field')
                return state.values['extra']
            return state.manager._read_managed(self, 'extra')

        @extra.setter
        def extra(self, value):
            _u_capture_0.mutation_guard(self._u_state.manager)
            if self._u_state.constructing:
                raise _u_capture_0.transaction_error('extra' + ': constructor baselines are read-only')
            self._u_state.manager._write_managed(self, 'extra', value)
    Sub.__undoable_views__ = {'default': Sub, 'current': Sub_Current, 'working': Sub_Working}
    return Sub
