class EnumExtensionsAttribute:
    def __init__(self) -> None:
        self.__is_public: bool = False

    @property
    def is_public(self) -> bool:
        return self.__is_public

    @is_public.setter
    def is_public(self, value: bool) -> None:
        self.__is_public = value