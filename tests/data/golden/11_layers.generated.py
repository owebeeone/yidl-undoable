# Generated model: base
from yidl_undoable.undoable_markers import _HAS_DEFAULT_FACTORY as _u_has_default_factory
_u_property = property

def build_undoable_class(_u_base_cls, _u_schema):

    class LayerNode(_u_base_cls):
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

        def __init__(self, *, transaction_manager, plain=_u_has_default_factory, constant=_u_has_default_factory, delayed=_u_has_default_factory, value=_u_has_default_factory, items=_u_has_default_factory, scratch=_u_has_default_factory, resource=_u_has_default_factory):
            _u_node = self._u_start(transaction_manager)
            _u_node.inputs['plain'] = plain
            _u_node.inputs['constant'] = constant
            _u_node.inputs['delayed'] = delayed
            _u_node.inputs['value'] = value
            _u_node.inputs['items'] = items
            _u_node.inputs['scratch'] = scratch
            _u_node.inputs['resource'] = resource
            self._u_finish(_u_node)
        __init__.__annotations__ = {_u_fact['field_name']: _u_fact['annotation'] for _u_fact in _u_schema.fields if _u_fact['init'] and _u_fact['field_kind'] not in {'classvar', 'local_store'}}

        @_u_property
        def plain(self):
            return self._u_read_plain('plain')

        @plain.setter
        def plain(self, value):
            self._u_write_plain('plain', value)

        @_u_property
        def constant(self):
            return self._u_read_const('constant')

        @constant.setter
        def constant(self, value):
            self._u_write_const('constant', value)

        @_u_property
        def delayed(self):
            return self._u_read_default_static('delayed')

        @delayed.setter
        def delayed(self, value):
            self._u_write_once_static('delayed', value)

        @_u_property
        def value(self):
            return self._u_read_managed('value')

        @value.setter
        def value(self, value):
            self._u_write_managed('value', value)

        @_u_property
        def items(self):
            return self._u_read_managed('items')

        @items.setter
        def items(self, value):
            self._u_write_managed('items', value)

        @_u_property
        def scratch(self):
            return self._u_read_factory_transient('scratch')

        @scratch.setter
        def scratch(self, value):
            self._u_write_transient('scratch', value)

        @_u_property
        def resource(self):
            return self._u_read_binding('resource')

        @resource.setter
        def resource(self, value):
            self._u_write_scalar_binding('resource', value)

        @_u_property
        def cache(self):
            return self._u_read_plain('cache')

        @cache.setter
        def cache(self, value):
            self._u_write_plain('cache', value)

    class LayerNode_Current(LayerNode):
        __slots__ = ()
        pass
        pass
        pass
        pass
        pass
        pass

        @_u_property
        def value(self):
            return self._u_read_current_managed('value')

        @value.setter
        def value(self, value):
            self._u_write_current_managed('value', value)

        @_u_property
        def items(self):
            return self._u_read_current_managed('items')

        @items.setter
        def items(self, value):
            self._u_write_current_managed('items', value)

    class LayerNode_Working(LayerNode):
        __slots__ = ()
        pass
        pass
        pass
        pass
        pass
        pass

        @_u_property
        def value(self):
            return self._u_read_working_managed('value')

        @value.setter
        def value(self, value):
            self._u_write_managed('value', value)

        @_u_property
        def items(self):
            return self._u_read_working_managed('items')

        @items.setter
        def items(self, value):
            self._u_write_managed('items', value)
    LayerNode.__undoable_views__ = {'default': LayerNode, 'current': LayerNode_Current, 'working': LayerNode_Working}
    return LayerNode

# Generated model: binding
from yidl_undoable.undoable_markers import _HAS_DEFAULT_FACTORY as _u_has_default_factory
_u_property = property

def build_undoable_class(_u_base_cls, _u_schema):

    class LayerNode(_u_base_cls):
        __slots__ = ()
        __undoable_schema__ = _u_schema
        pass
        pass
        pass
        pass

        def __init__(self, *, transaction_manager, plain=_u_has_default_factory, constant=_u_has_default_factory, delayed=_u_has_default_factory, value=_u_has_default_factory, items=_u_has_default_factory, scratch=_u_has_default_factory, resource=_u_has_default_factory):
            _u_node = self._u_start(transaction_manager)
            _u_node.inputs['plain'] = plain
            _u_node.inputs['constant'] = constant
            _u_node.inputs['delayed'] = delayed
            _u_node.inputs['value'] = value
            _u_node.inputs['items'] = items
            _u_node.inputs['scratch'] = scratch
            _u_node.inputs['resource'] = resource
            self._u_finish(_u_node)
        __init__.__annotations__ = {_u_fact['field_name']: _u_fact['annotation'] for _u_fact in _u_schema.fields if _u_fact['init'] and _u_fact['field_kind'] not in {'classvar', 'local_store'}}

        @_u_property
        def plain(self):
            return self._u_read_plain('plain')

        @plain.setter
        def plain(self, value):
            self._u_write_plain('plain', value)

        @_u_property
        def constant(self):
            return self._u_read_const('constant')

        @constant.setter
        def constant(self, value):
            self._u_write_const('constant', value)

        @_u_property
        def delayed(self):
            return self._u_read_default_static('delayed')

        @delayed.setter
        def delayed(self, value):
            self._u_write_once_static('delayed', value)

        @_u_property
        def value(self):
            return self._u_read_managed('value')

        @value.setter
        def value(self, value):
            self._u_write_managed('value', value)

        @_u_property
        def items(self):
            return self._u_read_managed('items')

        @items.setter
        def items(self, value):
            self._u_write_managed('items', value)

        @_u_property
        def scratch(self):
            return self._u_read_factory_transient('scratch')

        @scratch.setter
        def scratch(self, value):
            self._u_write_transient('scratch', value)

        @_u_property
        def resource(self):
            return self._u_read_binding('resource')

        @resource.setter
        def resource(self, value):
            self._u_write_scalar_binding('resource', value)

    class LayerNode_Current(LayerNode):
        __slots__ = ()
        pass
        pass

    class LayerNode_Working(LayerNode):
        __slots__ = ()
        pass
        pass
    LayerNode.__undoable_views__ = {'default': LayerNode, 'current': LayerNode_Current, 'working': LayerNode_Working}
    return LayerNode

# Generated model: const_static
from yidl_undoable.undoable_markers import _HAS_DEFAULT_FACTORY as _u_has_default_factory
_u_property = property

def build_undoable_class(_u_base_cls, _u_schema):

    class LayerNode(_u_base_cls):
        __slots__ = ()
        __undoable_schema__ = _u_schema
        pass
        pass
        pass
        pass

        def __init__(self, *, transaction_manager, plain=_u_has_default_factory, constant=_u_has_default_factory, delayed=_u_has_default_factory):
            _u_node = self._u_start(transaction_manager)
            _u_node.inputs['plain'] = plain
            _u_node.inputs['constant'] = constant
            _u_node.inputs['delayed'] = delayed
            self._u_finish(_u_node)
        __init__.__annotations__ = {_u_fact['field_name']: _u_fact['annotation'] for _u_fact in _u_schema.fields if _u_fact['init'] and _u_fact['field_kind'] not in {'classvar', 'local_store'}}

        @_u_property
        def plain(self):
            return self._u_read_plain('plain')

        @plain.setter
        def plain(self, value):
            self._u_write_plain('plain', value)

        @_u_property
        def constant(self):
            return self._u_read_const('constant')

        @constant.setter
        def constant(self, value):
            self._u_write_const('constant', value)

        @_u_property
        def delayed(self):
            return self._u_read_default_static('delayed')

        @delayed.setter
        def delayed(self, value):
            self._u_write_once_static('delayed', value)

    class LayerNode_Current(LayerNode):
        __slots__ = ()
        pass
        pass

    class LayerNode_Working(LayerNode):
        __slots__ = ()
        pass
        pass
    LayerNode.__undoable_views__ = {'default': LayerNode, 'current': LayerNode_Current, 'working': LayerNode_Working}
    return LayerNode

# Generated model: core
from yidl_undoable.undoable_markers import _HAS_DEFAULT_FACTORY as _u_has_default_factory
_u_property = property

def build_undoable_class(_u_base_cls, _u_schema):

    class LayerNode(_u_base_cls):
        __slots__ = ()
        __undoable_schema__ = _u_schema
        pass
        pass
        pass
        pass

        def __init__(self, *, transaction_manager, plain=_u_has_default_factory):
            _u_node = self._u_start(transaction_manager)
            _u_node.inputs['plain'] = plain
            self._u_finish(_u_node)
        __init__.__annotations__ = {_u_fact['field_name']: _u_fact['annotation'] for _u_fact in _u_schema.fields if _u_fact['init'] and _u_fact['field_kind'] not in {'classvar', 'local_store'}}

        @_u_property
        def plain(self):
            return self._u_read_plain('plain')

        @plain.setter
        def plain(self, value):
            self._u_write_plain('plain', value)

    class LayerNode_Current(LayerNode):
        __slots__ = ()
        pass
        pass

    class LayerNode_Working(LayerNode):
        __slots__ = ()
        pass
        pass
    LayerNode.__undoable_views__ = {'default': LayerNode, 'current': LayerNode_Current, 'working': LayerNode_Working}
    return LayerNode

# Generated model: default_factories
from yidl_undoable.undoable_markers import _HAS_DEFAULT_FACTORY as _u_has_default_factory
_u_property = property

def build_undoable_class(_u_base_cls, _u_schema):

    class LayerNode(_u_base_cls):
        __slots__ = ()
        __undoable_schema__ = _u_schema
        pass
        pass
        pass
        pass

        def __init__(self, *, transaction_manager, plain=_u_has_default_factory, constant=_u_has_default_factory, delayed=_u_has_default_factory, value=_u_has_default_factory, items=_u_has_default_factory):
            _u_node = self._u_start(transaction_manager)
            _u_node.inputs['plain'] = plain
            _u_node.inputs['constant'] = constant
            _u_node.inputs['delayed'] = delayed
            _u_node.inputs['value'] = value
            _u_node.inputs['items'] = items
            self._u_finish(_u_node)
        __init__.__annotations__ = {_u_fact['field_name']: _u_fact['annotation'] for _u_fact in _u_schema.fields if _u_fact['init'] and _u_fact['field_kind'] not in {'classvar', 'local_store'}}

        @_u_property
        def plain(self):
            return self._u_read_plain('plain')

        @plain.setter
        def plain(self, value):
            self._u_write_plain('plain', value)

        @_u_property
        def constant(self):
            return self._u_read_const('constant')

        @constant.setter
        def constant(self, value):
            self._u_write_const('constant', value)

        @_u_property
        def delayed(self):
            return self._u_read_default_static('delayed')

        @delayed.setter
        def delayed(self, value):
            self._u_write_once_static('delayed', value)

        @_u_property
        def value(self):
            return self._u_read_managed('value')

        @value.setter
        def value(self, value):
            self._u_write_managed('value', value)

        @_u_property
        def items(self):
            return self._u_read_managed('items')

        @items.setter
        def items(self, value):
            self._u_write_managed('items', value)

    class LayerNode_Current(LayerNode):
        __slots__ = ()
        pass
        pass

    class LayerNode_Working(LayerNode):
        __slots__ = ()
        pass
        pass
    LayerNode.__undoable_views__ = {'default': LayerNode, 'current': LayerNode_Current, 'working': LayerNode_Working}
    return LayerNode

# Generated model: local_store
from yidl_undoable.undoable_markers import _HAS_DEFAULT_FACTORY as _u_has_default_factory
_u_property = property

def build_undoable_class(_u_base_cls, _u_schema):

    class LayerNode(_u_base_cls):
        __slots__ = ()
        __undoable_schema__ = _u_schema
        pass
        pass
        pass
        pass

        def __init__(self, *, transaction_manager, plain=_u_has_default_factory, constant=_u_has_default_factory, delayed=_u_has_default_factory, value=_u_has_default_factory, items=_u_has_default_factory, scratch=_u_has_default_factory, resource=_u_has_default_factory):
            _u_node = self._u_start(transaction_manager)
            _u_node.inputs['plain'] = plain
            _u_node.inputs['constant'] = constant
            _u_node.inputs['delayed'] = delayed
            _u_node.inputs['value'] = value
            _u_node.inputs['items'] = items
            _u_node.inputs['scratch'] = scratch
            _u_node.inputs['resource'] = resource
            self._u_finish(_u_node)
        __init__.__annotations__ = {_u_fact['field_name']: _u_fact['annotation'] for _u_fact in _u_schema.fields if _u_fact['init'] and _u_fact['field_kind'] not in {'classvar', 'local_store'}}

        @_u_property
        def plain(self):
            return self._u_read_plain('plain')

        @plain.setter
        def plain(self, value):
            self._u_write_plain('plain', value)

        @_u_property
        def constant(self):
            return self._u_read_const('constant')

        @constant.setter
        def constant(self, value):
            self._u_write_const('constant', value)

        @_u_property
        def delayed(self):
            return self._u_read_default_static('delayed')

        @delayed.setter
        def delayed(self, value):
            self._u_write_once_static('delayed', value)

        @_u_property
        def value(self):
            return self._u_read_managed('value')

        @value.setter
        def value(self, value):
            self._u_write_managed('value', value)

        @_u_property
        def items(self):
            return self._u_read_managed('items')

        @items.setter
        def items(self, value):
            self._u_write_managed('items', value)

        @_u_property
        def scratch(self):
            return self._u_read_factory_transient('scratch')

        @scratch.setter
        def scratch(self, value):
            self._u_write_transient('scratch', value)

        @_u_property
        def resource(self):
            return self._u_read_binding('resource')

        @resource.setter
        def resource(self, value):
            self._u_write_scalar_binding('resource', value)

        @_u_property
        def cache(self):
            return self._u_read_plain('cache')

        @cache.setter
        def cache(self, value):
            self._u_write_plain('cache', value)

    class LayerNode_Current(LayerNode):
        __slots__ = ()
        pass
        pass

    class LayerNode_Working(LayerNode):
        __slots__ = ()
        pass
        pass
    LayerNode.__undoable_views__ = {'default': LayerNode, 'current': LayerNode_Current, 'working': LayerNode_Working}
    return LayerNode

# Generated model: managed
from yidl_undoable.undoable_markers import _HAS_DEFAULT_FACTORY as _u_has_default_factory
_u_property = property

def build_undoable_class(_u_base_cls, _u_schema):

    class LayerNode(_u_base_cls):
        __slots__ = ()
        __undoable_schema__ = _u_schema
        pass
        pass
        pass
        pass

        def __init__(self, *, transaction_manager, plain=_u_has_default_factory, constant=_u_has_default_factory, delayed=_u_has_default_factory, value=_u_has_default_factory):
            _u_node = self._u_start(transaction_manager)
            _u_node.inputs['plain'] = plain
            _u_node.inputs['constant'] = constant
            _u_node.inputs['delayed'] = delayed
            _u_node.inputs['value'] = value
            self._u_finish(_u_node)
        __init__.__annotations__ = {_u_fact['field_name']: _u_fact['annotation'] for _u_fact in _u_schema.fields if _u_fact['init'] and _u_fact['field_kind'] not in {'classvar', 'local_store'}}

        @_u_property
        def plain(self):
            return self._u_read_plain('plain')

        @plain.setter
        def plain(self, value):
            self._u_write_plain('plain', value)

        @_u_property
        def constant(self):
            return self._u_read_const('constant')

        @constant.setter
        def constant(self, value):
            self._u_write_const('constant', value)

        @_u_property
        def delayed(self):
            return self._u_read_default_static('delayed')

        @delayed.setter
        def delayed(self, value):
            self._u_write_once_static('delayed', value)

        @_u_property
        def value(self):
            return self._u_read_managed('value')

        @value.setter
        def value(self, value):
            self._u_write_managed('value', value)

    class LayerNode_Current(LayerNode):
        __slots__ = ()
        pass
        pass

    class LayerNode_Working(LayerNode):
        __slots__ = ()
        pass
        pass
    LayerNode.__undoable_views__ = {'default': LayerNode, 'current': LayerNode_Current, 'working': LayerNode_Working}
    return LayerNode

# Generated model: transient
from yidl_undoable.undoable_markers import _HAS_DEFAULT_FACTORY as _u_has_default_factory
_u_property = property

def build_undoable_class(_u_base_cls, _u_schema):

    class LayerNode(_u_base_cls):
        __slots__ = ()
        __undoable_schema__ = _u_schema
        pass
        pass
        pass
        pass

        def __init__(self, *, transaction_manager, plain=_u_has_default_factory, constant=_u_has_default_factory, delayed=_u_has_default_factory, value=_u_has_default_factory, items=_u_has_default_factory, scratch=_u_has_default_factory):
            _u_node = self._u_start(transaction_manager)
            _u_node.inputs['plain'] = plain
            _u_node.inputs['constant'] = constant
            _u_node.inputs['delayed'] = delayed
            _u_node.inputs['value'] = value
            _u_node.inputs['items'] = items
            _u_node.inputs['scratch'] = scratch
            self._u_finish(_u_node)
        __init__.__annotations__ = {_u_fact['field_name']: _u_fact['annotation'] for _u_fact in _u_schema.fields if _u_fact['init'] and _u_fact['field_kind'] not in {'classvar', 'local_store'}}

        @_u_property
        def plain(self):
            return self._u_read_plain('plain')

        @plain.setter
        def plain(self, value):
            self._u_write_plain('plain', value)

        @_u_property
        def constant(self):
            return self._u_read_const('constant')

        @constant.setter
        def constant(self, value):
            self._u_write_const('constant', value)

        @_u_property
        def delayed(self):
            return self._u_read_default_static('delayed')

        @delayed.setter
        def delayed(self, value):
            self._u_write_once_static('delayed', value)

        @_u_property
        def value(self):
            return self._u_read_managed('value')

        @value.setter
        def value(self, value):
            self._u_write_managed('value', value)

        @_u_property
        def items(self):
            return self._u_read_managed('items')

        @items.setter
        def items(self, value):
            self._u_write_managed('items', value)

        @_u_property
        def scratch(self):
            return self._u_read_factory_transient('scratch')

        @scratch.setter
        def scratch(self, value):
            self._u_write_transient('scratch', value)

    class LayerNode_Current(LayerNode):
        __slots__ = ()
        pass
        pass

    class LayerNode_Working(LayerNode):
        __slots__ = ()
        pass
        pass
    LayerNode.__undoable_views__ = {'default': LayerNode, 'current': LayerNode_Current, 'working': LayerNode_Working}
    return LayerNode

# Generated model: views
from yidl_undoable.undoable_markers import _HAS_DEFAULT_FACTORY as _u_has_default_factory
_u_property = property

def build_undoable_class(_u_base_cls, _u_schema):

    class LayerNode(_u_base_cls):
        __slots__ = ()
        __undoable_schema__ = _u_schema
        pass
        pass
        pass
        pass

        def __init__(self, *, transaction_manager, plain=_u_has_default_factory, constant=_u_has_default_factory, delayed=_u_has_default_factory, value=_u_has_default_factory, items=_u_has_default_factory, scratch=_u_has_default_factory, resource=_u_has_default_factory):
            _u_node = self._u_start(transaction_manager)
            _u_node.inputs['plain'] = plain
            _u_node.inputs['constant'] = constant
            _u_node.inputs['delayed'] = delayed
            _u_node.inputs['value'] = value
            _u_node.inputs['items'] = items
            _u_node.inputs['scratch'] = scratch
            _u_node.inputs['resource'] = resource
            self._u_finish(_u_node)
        __init__.__annotations__ = {_u_fact['field_name']: _u_fact['annotation'] for _u_fact in _u_schema.fields if _u_fact['init'] and _u_fact['field_kind'] not in {'classvar', 'local_store'}}

        @_u_property
        def plain(self):
            return self._u_read_plain('plain')

        @plain.setter
        def plain(self, value):
            self._u_write_plain('plain', value)

        @_u_property
        def constant(self):
            return self._u_read_const('constant')

        @constant.setter
        def constant(self, value):
            self._u_write_const('constant', value)

        @_u_property
        def delayed(self):
            return self._u_read_default_static('delayed')

        @delayed.setter
        def delayed(self, value):
            self._u_write_once_static('delayed', value)

        @_u_property
        def value(self):
            return self._u_read_managed('value')

        @value.setter
        def value(self, value):
            self._u_write_managed('value', value)

        @_u_property
        def items(self):
            return self._u_read_managed('items')

        @items.setter
        def items(self, value):
            self._u_write_managed('items', value)

        @_u_property
        def scratch(self):
            return self._u_read_factory_transient('scratch')

        @scratch.setter
        def scratch(self, value):
            self._u_write_transient('scratch', value)

        @_u_property
        def resource(self):
            return self._u_read_binding('resource')

        @resource.setter
        def resource(self, value):
            self._u_write_scalar_binding('resource', value)

        @_u_property
        def cache(self):
            return self._u_read_plain('cache')

        @cache.setter
        def cache(self, value):
            self._u_write_plain('cache', value)

    class LayerNode_Current(LayerNode):
        __slots__ = ()
        pass

        @_u_property
        def value(self):
            return self._u_read_current_managed('value')

        @value.setter
        def value(self, value):
            self._u_write_current_managed('value', value)

        @_u_property
        def items(self):
            return self._u_read_current_managed('items')

        @items.setter
        def items(self, value):
            self._u_write_current_managed('items', value)

    class LayerNode_Working(LayerNode):
        __slots__ = ()
        pass

        @_u_property
        def value(self):
            return self._u_read_working_managed('value')

        @value.setter
        def value(self, value):
            self._u_write_managed('value', value)

        @_u_property
        def items(self):
            return self._u_read_working_managed('items')

        @items.setter
        def items(self, value):
            self._u_write_managed('items', value)
    LayerNode.__undoable_views__ = {'default': LayerNode, 'current': LayerNode_Current, 'working': LayerNode_Working}
    return LayerNode
