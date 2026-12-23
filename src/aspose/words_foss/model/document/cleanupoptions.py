class CleanupOptions:
    def __init__(self) -> None:
        self.__unused_lists: bool = True
        self.__unused_styles: bool = True
        self.__duplicate_style: bool = False
        self.__unused_builtin_styles: bool = False

    @property
    def duplicate_style(self) -> bool:
        return self.__duplicate_style

    @duplicate_style.setter
    def duplicate_style(self, value: bool) -> None:
        self.__duplicate_style = value

    @property
    def unused_builtin_styles(self) -> bool:
        return self.__unused_builtin_styles

    @unused_builtin_styles.setter
    def unused_builtin_styles(self, value: bool) -> None:
        self.__unused_builtin_styles = value

    @property
    def unused_lists(self) -> bool:
        return self.__unused_lists

    @unused_lists.setter
    def unused_lists(self, value: bool) -> None:
        self.__unused_lists = value

    @property
    def unused_styles(self) -> bool:
        return self.__unused_styles

    @unused_styles.setter
    def unused_styles(self, value: bool) -> None:
        self.__unused_styles = value