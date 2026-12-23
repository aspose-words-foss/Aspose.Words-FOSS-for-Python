"""Stub for a name a port module uses only inside its functions: imported on first use."""
import importlib

_get = object.__getattribute__


class _Lazy:
    """Imports on first use, then replaces itself in the module's globals with the real object."""

    __slots__ = ("_globals", "_name", "_module", "_attr")

    def __init__(self, globals_, name, module, attr):
        object.__setattr__(self, "_globals", globals_)
        object.__setattr__(self, "_name", name)
        object.__setattr__(self, "_module", module)
        object.__setattr__(self, "_attr", attr)

    def _resolve(self):
        module_name, attr = _get(self, "_module"), _get(self, "_attr")
        module = importlib.import_module(module_name)
        if attr is None:
            value = module
        else:
            # as `from module import attr`: an attribute, else a submodule
            try:
                value = getattr(module, attr)
            except AttributeError:
                try:
                    value = importlib.import_module(f"{module_name}.{attr}")
                except ModuleNotFoundError as e:
                    if e.name != f"{module_name}.{attr}":
                        raise
                    raise ImportError(f"cannot import name {attr!r} from {module_name!r}", name=module_name) from None
        g, name = _get(self, "_globals"), _get(self, "_name")
        if g.get(name) is self:
            g[name] = value
        return value

    def __getattribute__(self, attr):
        return getattr(_get(self, "_resolve")(), attr)

    def __setattr__(self, attr, value):
        setattr(_get(self, "_resolve")(), attr, value)

    def __delattr__(self, attr):
        delattr(_get(self, "_resolve")(), attr)

    def __call__(self, *args, **kwargs):
        return _get(self, "_resolve")()(*args, **kwargs)

    def __instancecheck__(self, instance):
        return isinstance(instance, _get(self, "_resolve")())

    def __subclasscheck__(self, subclass):
        return issubclass(subclass, _get(self, "_resolve")())

    def __repr__(self):
        attr = _get(self, "_attr")
        return f"<lazy import {_get(self, '_module')}{'.' + attr if attr else ''}>"


def lazy(globals_, name, module, attr):
    return _Lazy(globals_, name, module, attr)
