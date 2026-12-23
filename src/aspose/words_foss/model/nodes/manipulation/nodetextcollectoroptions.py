class NodeTextCollectorOptions:
    def __init__(self) -> None:
        self.__is_field_result_mode: bool = False
        self.__allow_hidden_text: bool = True
        self.__allow_deleted_text: bool = True
        self.__allow_inserted_text: bool = True
        self.__skip_comment_text: bool = True
        self.__skip_footnote_text: bool = True

    @property
    def allow_deleted_text(self) -> bool:
        return self.__allow_deleted_text

    @allow_deleted_text.setter
    def allow_deleted_text(self, value: bool) -> None:
        self.__allow_deleted_text = value

    @property
    def allow_hidden_text(self) -> bool:
        return self.__allow_hidden_text

    @allow_hidden_text.setter
    def allow_hidden_text(self, value: bool) -> None:
        self.__allow_hidden_text = value

    @property
    def allow_inserted_text(self) -> bool:
        return self.__allow_inserted_text

    @allow_inserted_text.setter
    def allow_inserted_text(self, value: bool) -> None:
        self.__allow_inserted_text = value

    @property
    def is_field_result_mode(self) -> bool:
        return self.__is_field_result_mode

    @is_field_result_mode.setter
    def is_field_result_mode(self, value: bool) -> None:
        self.__is_field_result_mode = value

    @property
    def skip_comment_text(self) -> bool:
        return self.__skip_comment_text

    @skip_comment_text.setter
    def skip_comment_text(self, value: bool) -> None:
        self.__skip_comment_text = value

    @property
    def skip_footnote_text(self) -> bool:
        return self.__skip_footnote_text

    @skip_footnote_text.setter
    def skip_footnote_text(self, value: bool) -> None:
        self.__skip_footnote_text = value