class CssNamespace:
    Any: "CssNamespace"
    Empty: "CssNamespace"

    def __init__(self, prefix: str, namespaceName: str) -> None:
        self.__prefix = prefix
        self.__name = namespaceName

    def get_prefixed_name(self, localName: str, defaultNamespaceName: str) -> str:
        if self.__name == defaultNamespaceName:
            return localName
        if self.__name is None:
            return "*|" + ("" if localName is None else localName)
        if len(self.__name) == 0:
            return "|" + ("" if localName is None else localName)
        return ("" if self.__prefix is None else self.__prefix) + "|" + ("" if localName is None else localName)

    @property
    def is_empty(self) -> bool:
        return self.__name == ""

    @property
    def is_specific(self) -> bool:
        # Note that the empty namespace, whose name is an empty string, is considered specific too.
        return self.__name is not None

    def matches(self, namespaceName: str) -> bool:
        # Any namespace.
        if self.__name is None:
            return True
        # Use ordinal comparison (case-sensitive). This also covers the empty namespace case.
        return self.__name == namespaceName

    @property
    def name(self) -> str:
        return self.__name

    @property
    def prefix(self) -> str:
        return self.__prefix


CssNamespace.Any = CssNamespace(None, None)
CssNamespace.Empty = CssNamespace(None, "")