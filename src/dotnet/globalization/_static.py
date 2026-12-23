from abc import ABCMeta


class StaticProperty:

    def __init__(self, fget, fset=None):
        self.fget = fget
        self.fset = fset

    def __get__(self, obj, cls=None):
        return self.fget()


class StaticMeta(ABCMeta):

    def __setattr__(cls, name, value):
        for klass in cls.__mro__:
            attr = klass.__dict__.get(name)
            if isinstance(attr, StaticProperty):
                if attr.fset is None:
                    raise AttributeError(f"{cls.__name__}.{name} cannot be set")
                attr.fset(value)
                return
            if attr is not None:
                break
        super().__setattr__(name, value)
