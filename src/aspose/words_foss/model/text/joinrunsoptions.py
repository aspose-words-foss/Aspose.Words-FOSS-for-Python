class JoinRunsOptions:
    def __init__(self) -> None:
        self.__ignore_spacing: bool = False
        self.__ignore_redundant: bool = False
        self.__ignore_insignificant: bool = False

    @property
    def ignore_insignificant(self) -> bool:
        return self.__ignore_insignificant

    @ignore_insignificant.setter
    def ignore_insignificant(self, value: bool) -> None:
        self.__ignore_insignificant = value

    @property
    def ignore_redundant(self) -> bool:
        return self.__ignore_redundant

    @ignore_redundant.setter
    def ignore_redundant(self, value: bool) -> None:
        self.__ignore_redundant = value

    @property
    def ignore_spacing(self) -> bool:
        return self.__ignore_spacing

    @ignore_spacing.setter
    def ignore_spacing(self, value: bool) -> None:
        self.__ignore_spacing = value