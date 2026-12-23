class CssMediaQueryList:
    def __init__(self, isSupported: bool) -> None:
        self.__is_supported: bool = isSupported

    @property
    def is_supported(self) -> bool:
        return self.__is_supported

    def to_string(self) -> str:
        return "screen" if self.is_supported else "unsupported"

    def __str__(self) -> str:
        return self.to_string()