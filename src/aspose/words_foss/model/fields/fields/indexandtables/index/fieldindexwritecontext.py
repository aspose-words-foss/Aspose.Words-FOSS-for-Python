class FieldIndexWriteContext:
    def __init__(self, fieldCode: "FieldCodeIndex", documentBuilder: "DocumentBuilder") -> None:
        self.__field_code = fieldCode
        self.__document_builder = documentBuilder
        self.__current_single_page_number_info = None
        self.__use_page_number_list_separator = False

    @property
    def current_single_page_number_info(self) -> "IndexEntryPageNumberInfo":
        return self.__current_single_page_number_info

    @current_single_page_number_info.setter
    def current_single_page_number_info(self, value: "IndexEntryPageNumberInfo") -> None:
        self.__current_single_page_number_info = value

    @property
    def document_builder(self) -> "DocumentBuilder":
        return self.__document_builder

    def end_write_page_number(self) -> None:
        self.__current_single_page_number_info = None
        self.__use_page_number_list_separator = True

    @property
    def field_code(self) -> "FieldCodeIndex":
        return self.__field_code

    @property
    def has_current_single_page_number_info(self) -> bool:
        return self.__current_single_page_number_info is not None

    def start_write_page_numbers(self) -> None:
        self.__current_single_page_number_info = None
        self.__use_page_number_list_separator = False

    @property
    def use_page_number_list_separator(self) -> bool:
        return self.__use_page_number_list_separator

    @use_page_number_list_separator.setter
    def use_page_number_list_separator(self, value: bool) -> None:
        self.__use_page_number_list_separator = value