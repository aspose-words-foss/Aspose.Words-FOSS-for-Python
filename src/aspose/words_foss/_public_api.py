"""Members of the public API (Aspose.Words for Python via .NET) the port does not have under that form.

Called by the members written into the port modules. The bundle's own code (OWN) keeps the port's form: a byte array
as a list, the C# name of an enum member, a static property as a method, the Encoding object.
"""
from __future__ import annotations

import functools
import importlib
import os
import sys
from typing import TYPE_CHECKING, Any, Callable, overload

# The packages of the bundle's own code.
OWN = [
    'aspose/foundation',
    'aspose/words_foss',
    'bitmiracle_libtiff',
    'dotnet/collections',
    'dotnet/cryptography',
    'dotnet/drawing',
    'dotnet/encoding',
    'dotnet/exceptions',
    'dotnet/globalization',
    'dotnet/xml',
    'org_bouncycastle',
    'skiasharp',
]

# why: module names, not file paths: frozen apps (PyInstaller, Nuitka) give co_filename other than __file__
OWN_MODULES = tuple(p.replace("/", ".") + "." for p in OWN if not p.startswith("../"))


def _outside_paths() -> tuple:
    root = os.path.abspath(__file__)
    for _ in range(__name__.count(".") + 1):
        root = os.path.dirname(root)
    return tuple(os.path.normpath(os.path.join(root, *p.split("/"))) + os.sep for p in OWN if p.startswith("../"))


# why: the port's tests outside the package have no package name; the export drops them
OWN_PATHS = _outside_paths()


def own(frame) -> bool:
    name = frame.f_globals.get("__name__", "")
    if name == __name__:
        return False
    return (name + ".").startswith(OWN_MODULES) or (
        bool(OWN_PATHS) and os.path.abspath(frame.f_code.co_filename).startswith(OWN_PATHS))


def _function(raw):
    return raw.__func__ if isinstance(raw, staticmethod) else raw


def _key(name: str) -> str:
    return name.rstrip("_").replace("_", "").lower()


def _bind(overloads: list, args: tuple, kwargs: dict, skip: int, name: str) -> tuple:
    given = {_key(k): v for k, v in kwargs.items()}
    taken = len(args) - skip
    chosen = None
    for params in overloads:
        rest = params[taken:]
        if taken <= len(params) and set(given) <= set(rest) and (chosen is None or len(params) < len(chosen[0])):
            chosen = params, rest[:max(rest.index(k) for k in given) + 1]
    if chosen is None:
        raise TypeError(f"{name}() got unexpected keyword arguments: {', '.join(sorted(kwargs))}")
    return args + tuple(given.get(k, ...) for k in chosen[1])


def keywords(raw, static: bool, overloads: list):
    """*raw* also taking its C# parameters as keywords."""
    func = _function(raw)
    keyed = [[_key(p) for p in params] for params in overloads]
    skip = 0 if static else 1

    @functools.wraps(func)
    def call(*args, **kwargs):
        if kwargs:
            return func(*_bind(keyed, args, kwargs, skip, func.__qualname__))
        return func(*args)

    return staticmethod(call) if static else call


def forward(path: list, default):
    """A read-only property that follows *path*, *default* where a step is None."""
    def get(self):
        value = self
        for step in path:
            value = getattr(value, step)
            if value is None:
                return default
        return value

    return property(get)


def indexer(previous):
    """``get(key)`` = ``self[key]``; other arities go to *previous*, if any."""
    def get(self, *args, **kwargs):
        if len(args) + len(kwargs) == 1:
            return self[args[0] if args else next(iter(kwargs.values()))]
        if previous is None:
            raise TypeError(f"{type(self).__name__} takes one key")
        return previous(self, *args, **kwargs)

    return get


def as_bytes(raw):
    """``bytes`` outside the bundle, the port's list inside."""
    if not isinstance(raw, property):
        func = _function(raw)

        @functools.wraps(func)
        def call(*args, **kwargs):
            value = func(*args, **kwargs)
            return value if value is None or own(sys._getframe(1)) else bytes(value)

        return staticmethod(call) if isinstance(raw, staticmethod) else call

    def get(self):
        value = raw.fget(self)
        return value if value is None or own(sys._getframe(1)) else bytes(value)

    return property(get, raw.fset, raw.fdel, raw.__doc__)


def _resolve(path: str):
    module, _, name = path.partition(":")
    value = importlib.import_module(module)
    for part in name.split("."):
        value = getattr(value, part)
    return value


class StrProperty(property):
    """A property a type checker sees as ``str`` (the C-level property at run time, the caller's frame stays next)."""

    if TYPE_CHECKING:
        @overload
        def __get__(self, obj: None, owner: type | None = None) -> StrProperty: ...
        @overload
        def __get__(self, obj: object, owner: type | None = None) -> str: ...
        def __get__(self, obj: Any, owner: Any = None) -> Any: ...
        def __set__(self, obj: Any, value: str) -> None: ...


def convert(outward: str, inward: str) -> Callable[[property], StrProperty]:
    """Decorator: outside the bundle the property reads as attribute *outward*, a str is set through *inward*."""
    def wrap(prop: property) -> StrProperty:
        def get(self):
            value = prop.fget(self)
            return value if value is None or own(sys._getframe(1)) else getattr(value, outward)

        def put(self, value):
            prop.fset(self, _resolve(inward)(value) if isinstance(value, str) else value)

        return StrProperty(get, put if prop.fset else None, prop.fdel, prop.__doc__)

    return wrap


def names(old: dict):
    """``.name``: the C# name inside the bundle, the Python name outside."""
    def get(self):
        name = self._name_
        if not isinstance(name, str) or not own(sys._getframe(1)):
            return name
        return "|".join(old.get(part, part) for part in name.split("|"))

    return property(get)


class StaticProperty:
    """A static property outside the bundle, the port's static method inside."""

    def __init__(self, func):
        self.func = func

    def __get__(self, obj, owner=None):
        return self.func if own(sys._getframe(1)) else self.func()


def static_property(raw):
    return StaticProperty(_function(raw))
