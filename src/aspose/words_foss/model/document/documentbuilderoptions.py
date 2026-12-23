class DocumentBuilderOptions:
    def __init__(self) -> None:
        self.__context_table_formatting: bool = True
        self.__design_mode: bool = False

    @property
    def context_table_formatting(self) -> bool:
        return self.__context_table_formatting

    @context_table_formatting.setter
    def context_table_formatting(self, value: bool) -> None:
        self.__context_table_formatting = value

    @property
    def design_mode(self) -> bool:
        return self.__design_mode

    @design_mode.setter
    def design_mode(self, value: bool) -> None:
        self.__design_mode = value