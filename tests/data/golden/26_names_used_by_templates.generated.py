# Generated model: Record
from yidl_undoable.undoable_markers import _HAS_DEFAULT_FACTORY as _u_has_default_factory
_u_property = property

def build_undoable_class(_u_base_cls, _u_schema):

    class Record(_u_base_cls):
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
        _HAS_DEFAULT_FACTORY = _u_schema.by_name['_HAS_DEFAULT_FACTORY']['default_value']

        def __init__(self, *, transaction_manager, schema=_u_has_default_factory, state=_u_has_default_factory, property=_u_has_default_factory, fact=_u_has_default_factory, field_name=_u_has_default_factory, plain=_u_has_default_factory):
            _u_node = self._u_start(transaction_manager)
            _u_node.inputs['schema'] = schema
            _u_node.inputs['state'] = state
            _u_node.inputs['property'] = property
            _u_node.inputs['fact'] = fact
            _u_node.inputs['field_name'] = field_name
            _u_node.inputs['plain'] = plain
            self._u_finish(_u_node)
        __init__.__annotations__ = {_u_fact['field_name']: _u_fact['annotation'] for _u_fact in _u_schema.fields if _u_fact['init'] and _u_fact['field_kind'] not in {'classvar', 'local_store'}}

        @_u_property
        def schema(self):
            self._u_state.manager._require_confirmed()
            state = self._u_state
            if self._u_pin is None and (state.constructing or state.manager._selection is None):
                if 'schema' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'schema' + ': unresolved constructor field')
                return state.values['schema']
            return state.manager._read_managed(self, 'schema')

        @schema.setter
        def schema(self, value):
            _u_capture_0.mutation_guard(self._u_state.manager)
            if self._u_state.constructing:
                raise _u_capture_0.transaction_error('schema' + ': constructor baselines are read-only')
            self._u_state.manager._write_managed(self, 'schema', value)

        @_u_property
        def state(self):
            self._u_state.manager._require_confirmed()
            state = self._u_state
            if self._u_pin is None and (state.constructing or state.manager._selection is None):
                if 'state' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'state' + ': unresolved constructor field')
                return state.values['state']
            return state.manager._read_managed(self, 'state')

        @state.setter
        def state(self, value):
            _u_capture_0.mutation_guard(self._u_state.manager)
            if self._u_state.constructing:
                raise _u_capture_0.transaction_error('state' + ': constructor baselines are read-only')
            self._u_state.manager._write_managed(self, 'state', value)

        @_u_property
        def property(self):
            self._u_state.manager._require_confirmed()
            state = self._u_state
            if self._u_pin is None and (state.constructing or state.manager._selection is None):
                if 'property' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'property' + ': unresolved constructor field')
                return state.values['property']
            return state.manager._read_managed(self, 'property')

        @property.setter
        def property(self, value):
            _u_capture_0.mutation_guard(self._u_state.manager)
            if self._u_state.constructing:
                raise _u_capture_0.transaction_error('property' + ': constructor baselines are read-only')
            self._u_state.manager._write_managed(self, 'property', value)

        @_u_property
        def fact(self):
            self._u_state.manager._require_confirmed()
            state = self._u_state
            if self._u_pin is None and (state.constructing or state.manager._selection is None):
                if 'fact' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'fact' + ': unresolved constructor field')
                return state.values['fact']
            return state.manager._read_managed(self, 'fact')

        @fact.setter
        def fact(self, value):
            _u_capture_0.mutation_guard(self._u_state.manager)
            if self._u_state.constructing:
                raise _u_capture_0.transaction_error('fact' + ': constructor baselines are read-only')
            self._u_state.manager._write_managed(self, 'fact', value)

        @_u_property
        def field_name(self):
            self._u_state.manager._require_confirmed()
            state = self._u_state
            if self._u_pin is None and (state.constructing or state.manager._selection is None):
                if 'field_name' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'field_name' + ': unresolved constructor field')
                return state.values['field_name']
            return state.manager._read_managed(self, 'field_name')

        @field_name.setter
        def field_name(self, value):
            _u_capture_0.mutation_guard(self._u_state.manager)
            if self._u_state.constructing:
                raise _u_capture_0.transaction_error('field_name' + ': constructor baselines are read-only')
            self._u_state.manager._write_managed(self, 'field_name', value)

        @_u_property
        def plain(self):
            state = self._u_state
            if 'plain' not in state.values:
                raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'plain' + ': unresolved constructor field')
            return state.values['plain']

        @plain.setter
        def plain(self, value):
            self._u_state.values['plain'] = value

    class Record_Current(Record):
        __slots__ = ()
        pass
        pass
        pass
        pass
        pass
        pass

        @_u_property
        def schema(self):
            state = self._u_state
            state.manager._require_confirmed()
            if self._u_pin is None and (state.constructing or state.manager._selection is None):
                if 'schema' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'schema' + ': unresolved constructor field')
                return state.values['schema']
            if self._u_pin is not None:
                return state.manager._read_managed(self, 'schema')
            return state.manager._committed_value(self, 'schema')

        @schema.setter
        def schema(self, value):
            _u_capture_0.mutation_guard(self._u_state.manager)
            raise _u_capture_0.transaction_error('schema' + ': current managed facade is read-only')

        @_u_property
        def state(self):
            state = self._u_state
            state.manager._require_confirmed()
            if self._u_pin is None and (state.constructing or state.manager._selection is None):
                if 'state' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'state' + ': unresolved constructor field')
                return state.values['state']
            if self._u_pin is not None:
                return state.manager._read_managed(self, 'state')
            return state.manager._committed_value(self, 'state')

        @state.setter
        def state(self, value):
            _u_capture_0.mutation_guard(self._u_state.manager)
            raise _u_capture_0.transaction_error('state' + ': current managed facade is read-only')

        @_u_property
        def property(self):
            state = self._u_state
            state.manager._require_confirmed()
            if self._u_pin is None and (state.constructing or state.manager._selection is None):
                if 'property' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'property' + ': unresolved constructor field')
                return state.values['property']
            if self._u_pin is not None:
                return state.manager._read_managed(self, 'property')
            return state.manager._committed_value(self, 'property')

        @property.setter
        def property(self, value):
            _u_capture_0.mutation_guard(self._u_state.manager)
            raise _u_capture_0.transaction_error('property' + ': current managed facade is read-only')

        @_u_property
        def fact(self):
            state = self._u_state
            state.manager._require_confirmed()
            if self._u_pin is None and (state.constructing or state.manager._selection is None):
                if 'fact' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'fact' + ': unresolved constructor field')
                return state.values['fact']
            if self._u_pin is not None:
                return state.manager._read_managed(self, 'fact')
            return state.manager._committed_value(self, 'fact')

        @fact.setter
        def fact(self, value):
            _u_capture_0.mutation_guard(self._u_state.manager)
            raise _u_capture_0.transaction_error('fact' + ': current managed facade is read-only')

        @_u_property
        def field_name(self):
            state = self._u_state
            state.manager._require_confirmed()
            if self._u_pin is None and (state.constructing or state.manager._selection is None):
                if 'field_name' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'field_name' + ': unresolved constructor field')
                return state.values['field_name']
            if self._u_pin is not None:
                return state.manager._read_managed(self, 'field_name')
            return state.manager._committed_value(self, 'field_name')

        @field_name.setter
        def field_name(self, value):
            _u_capture_0.mutation_guard(self._u_state.manager)
            raise _u_capture_0.transaction_error('field_name' + ': current managed facade is read-only')

    class Record_Working(Record):
        __slots__ = ()
        pass
        pass
        pass
        pass
        pass
        pass

        @_u_property
        def schema(self):
            self._u_state.manager._require_confirmed()
            state = self._u_state
            if self._u_pin is None and (state.constructing or state.manager._selection is None):
                if 'schema' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'schema' + ': unresolved constructor field')
                return state.values['schema']
            return state.manager._read_managed(self, 'schema')

        @schema.setter
        def schema(self, value):
            _u_capture_0.mutation_guard(self._u_state.manager)
            if self._u_state.constructing:
                raise _u_capture_0.transaction_error('schema' + ': constructor baselines are read-only')
            self._u_state.manager._write_managed(self, 'schema', value)

        @_u_property
        def state(self):
            self._u_state.manager._require_confirmed()
            state = self._u_state
            if self._u_pin is None and (state.constructing or state.manager._selection is None):
                if 'state' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'state' + ': unresolved constructor field')
                return state.values['state']
            return state.manager._read_managed(self, 'state')

        @state.setter
        def state(self, value):
            _u_capture_0.mutation_guard(self._u_state.manager)
            if self._u_state.constructing:
                raise _u_capture_0.transaction_error('state' + ': constructor baselines are read-only')
            self._u_state.manager._write_managed(self, 'state', value)

        @_u_property
        def property(self):
            self._u_state.manager._require_confirmed()
            state = self._u_state
            if self._u_pin is None and (state.constructing or state.manager._selection is None):
                if 'property' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'property' + ': unresolved constructor field')
                return state.values['property']
            return state.manager._read_managed(self, 'property')

        @property.setter
        def property(self, value):
            _u_capture_0.mutation_guard(self._u_state.manager)
            if self._u_state.constructing:
                raise _u_capture_0.transaction_error('property' + ': constructor baselines are read-only')
            self._u_state.manager._write_managed(self, 'property', value)

        @_u_property
        def fact(self):
            self._u_state.manager._require_confirmed()
            state = self._u_state
            if self._u_pin is None and (state.constructing or state.manager._selection is None):
                if 'fact' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'fact' + ': unresolved constructor field')
                return state.values['fact']
            return state.manager._read_managed(self, 'fact')

        @fact.setter
        def fact(self, value):
            _u_capture_0.mutation_guard(self._u_state.manager)
            if self._u_state.constructing:
                raise _u_capture_0.transaction_error('fact' + ': constructor baselines are read-only')
            self._u_state.manager._write_managed(self, 'fact', value)

        @_u_property
        def field_name(self):
            self._u_state.manager._require_confirmed()
            state = self._u_state
            if self._u_pin is None and (state.constructing or state.manager._selection is None):
                if 'field_name' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'field_name' + ': unresolved constructor field')
                return state.values['field_name']
            return state.manager._read_managed(self, 'field_name')

        @field_name.setter
        def field_name(self, value):
            _u_capture_0.mutation_guard(self._u_state.manager)
            if self._u_state.constructing:
                raise _u_capture_0.transaction_error('field_name' + ': constructor baselines are read-only')
            self._u_state.manager._write_managed(self, 'field_name', value)
    Record.__undoable_views__ = {'default': Record, 'current': Record_Current, 'working': Record_Working}
    return Record

# Generated model: property
from yidl_undoable.undoable_markers import _HAS_DEFAULT_FACTORY as _u_has_default_factory
_u_property = property

def build_undoable_class(_u_base_cls, _u_schema):

    class property(_u_base_cls):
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

    class property_Current(property):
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

    class property_Working(property):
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
    property.__undoable_views__ = {'default': property, 'current': property_Current, 'working': property_Working}
    return property

# Generated model: schema
from yidl_undoable.undoable_markers import _HAS_DEFAULT_FACTORY as _u_has_default_factory
_u_property = property

def build_undoable_class(_u_base_cls, _u_schema):

    class schema(_u_base_cls):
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

        def __init__(self, *, transaction_manager, state=_u_has_default_factory, schema=_u_has_default_factory, fact=_u_has_default_factory, property=_u_has_default_factory):
            _u_node = self._u_start(transaction_manager)
            _u_node.inputs['state'] = state
            _u_node.inputs['schema'] = schema
            _u_node.inputs['fact'] = fact
            _u_node.inputs['property'] = property
            self._u_finish(_u_node)
        __init__.__annotations__ = {_u_fact['field_name']: _u_fact['annotation'] for _u_fact in _u_schema.fields if _u_fact['init'] and _u_fact['field_kind'] not in {'classvar', 'local_store'}}

        @_u_property
        def state(self):
            raise AttributeError('state' + ': constructor-only input')

        @state.setter
        def state(self, value):
            raise AttributeError('state' + ': constructor-only input')

        @_u_property
        def schema(self):
            state = self._u_state
            if 'schema' not in state.values:
                raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'schema' + ': unresolved constructor field')
            return state.values['schema']

        @schema.setter
        def schema(self, value):
            raise AttributeError('schema' + ': const reference is read-only')

        @_u_property
        def fact(self):
            state = self._u_state
            if 'fact' not in state.values:
                raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'fact' + ': unresolved constructor field')
            value = state.values['fact']
            if value is _u_capture_0.missing:
                if 'fact' in state.resolving:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'fact' + ': recursive lazy provider')
                fact = state.schema.by_name['fact']
                state.resolving.add('fact')
                try:
                    value = self._u_factory(fact, 'default')
                finally:
                    state.resolving.remove('fact')
                state.values['fact'] = value
            return value

        @fact.setter
        def fact(self, value):
            state = self._u_state
            if state.values['fact'] is not _u_capture_0.missing:
                raise AttributeError('fact' + ': lazy reference is already initialized')
            state.values['fact'] = value

        @_u_property
        def property(self):
            state = self._u_state
            if state.constructing:
                if 'property' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'property' + ': unresolved constructor field')
                return state.values['property']
            edit = state.manager._edit
            historical_pin = self._u_pin is not None and (not isinstance(self._u_pin, _u_capture_0.candidate_type))
            if edit is None or self._u_view == 'current' or historical_pin:
                if 'property' not in state.values:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'property' + ': unresolved constructor field')
                return state.values['property']
            key = (state.node_id, 'property')
            if key not in edit.transient:
                if 'property' in state.resolving:
                    raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'property' + ': recursive transient provider')
                state.resolving.add('property')
                try:
                    value = None
                    if 'property' not in state.values:
                        raise _u_capture_0__astichi_scoped_1.definition_error(f'{state.schema.name}.' + 'property' + ': unresolved constructor field')
                    value = state.values['property']
                finally:
                    state.resolving.remove('property')
                edit.transient[key] = value
            return edit.transient[key]

        @property.setter
        def property(self, value):
            edit = self._u_state.manager._require_edit()
            if self._u_view == 'current' or self._u_pin is not None:
                raise _u_capture_0.transaction_error('current transient facade is read-only')
            edit.transient[self.node_id, 'property'] = value

        @_u_property
        def field_name(self):
            state = self._u_state
            if 'field_name' not in state.values:
                raise _u_capture_0.definition_error(f'{state.schema.name}.' + 'field_name' + ': unresolved constructor field')
            return state.values['field_name']

        @field_name.setter
        def field_name(self, value):
            self._u_state.values['field_name'] = value

    class schema_Current(schema):
        __slots__ = ()
        pass
        pass
        pass
        pass
        pass
        pass
        pass

    class schema_Working(schema):
        __slots__ = ()
        pass
        pass
        pass
        pass
        pass
        pass
        pass
    schema.__undoable_views__ = {'default': schema, 'current': schema_Current, 'working': schema_Working}
    return schema
