class CtfEncodedData:
    def __init__(self) -> None:
        self.__font_table: list[int] = None
        self.__push_data: list[int] = None
        self.__instructions: list[int] = None

    @property
    def font_table(self) -> list[int]:
        return self.__font_table

    @font_table.setter
    def font_table(self, value: list[int]) -> None:
        self.__font_table = value

    @property
    def instructions(self) -> list[int]:
        return self.__instructions

    @instructions.setter
    def instructions(self, value: list[int]) -> None:
        self.__instructions = value

    @property
    def push_data(self) -> list[int]:
        return self.__push_data

    @push_data.setter
    def push_data(self, value: list[int]) -> None:
        self.__push_data = value