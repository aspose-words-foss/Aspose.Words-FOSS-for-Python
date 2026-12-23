_MAKERS = {}


def provide(name, maker):
    _MAKERS[name] = maker


class Shared:

    def __init__(self, name):
        self._name = name
        self._value = None

    def __get__(self, obj, owner):
        if self._value is None:
            self._value = _MAKERS[self._name]()
        return self._value
