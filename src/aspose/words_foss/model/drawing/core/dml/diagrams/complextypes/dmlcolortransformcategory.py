class DmlColorTransformCategory:
    def __init__(self) -> None:
        self.__category_type: str = None  # type: ignore[assignment]
        self.__priority: int = 0

    @property
    def category_type(self) -> str:
        return self.__category_type

    @category_type.setter
    def category_type(self, value: str) -> None:
        self.__category_type = value

    @property
    def priority(self) -> int:
        return self.__priority

    @priority.setter
    def priority(self, value: int) -> None:
        self.__priority = value