class ImportFormatOptions:
    def __init__(self) -> None:
        self.__ignore_text_boxes: bool = True
        self.__ignore_header_footer: bool = True
        self.__append_document_with_new_page: bool = True
        self.__adjust_sentence_and_word_spacing: bool = False
        self.__force_copy_styles: bool = False
        self.__inline_mode: bool = False
        self.__is_merger: bool = False
        self.__keep_source_numbering: bool = False
        self.__merge_pasted_lists: bool = False
        self.__rename_duplicate_bookmarks: bool = True
        self.__smart_style_behavior: bool = False
        self.__use_existing_lists: bool = False

    @property
    def adjust_sentence_and_word_spacing(self) -> bool:
        return self.__adjust_sentence_and_word_spacing

    @adjust_sentence_and_word_spacing.setter
    def adjust_sentence_and_word_spacing(self, value: bool) -> None:
        self.__adjust_sentence_and_word_spacing = value

    @property
    def append_document_with_new_page(self) -> bool:
        return self.__append_document_with_new_page

    @append_document_with_new_page.setter
    def append_document_with_new_page(self, value: bool) -> None:
        self.__append_document_with_new_page = value

    @property
    def force_copy_styles(self) -> bool:
        return self.__force_copy_styles

    @force_copy_styles.setter
    def force_copy_styles(self, value: bool) -> None:
        self.__force_copy_styles = value

    @property
    def ignore_header_footer(self) -> bool:
        return self.__ignore_header_footer

    @ignore_header_footer.setter
    def ignore_header_footer(self, value: bool) -> None:
        self.__ignore_header_footer = value

    @property
    def ignore_text_boxes(self) -> bool:
        return self.__ignore_text_boxes

    @ignore_text_boxes.setter
    def ignore_text_boxes(self, value: bool) -> None:
        self.__ignore_text_boxes = value

    @property
    def inline_mode(self) -> bool:
        return self.__inline_mode

    @inline_mode.setter
    def inline_mode(self, value: bool) -> None:
        self.__inline_mode = value

    @property
    def is_merger(self) -> bool:
        return self.__is_merger

    @is_merger.setter
    def is_merger(self, value: bool) -> None:
        self.__is_merger = value

    @property
    def keep_source_numbering(self) -> bool:
        return self.__keep_source_numbering

    @keep_source_numbering.setter
    def keep_source_numbering(self, value: bool) -> None:
        self.__keep_source_numbering = value

    @property
    def merge_pasted_lists(self) -> bool:
        return self.__merge_pasted_lists

    @merge_pasted_lists.setter
    def merge_pasted_lists(self, value: bool) -> None:
        self.__merge_pasted_lists = value

    @property
    def rename_duplicate_bookmarks(self) -> bool:
        return self.__rename_duplicate_bookmarks

    @rename_duplicate_bookmarks.setter
    def rename_duplicate_bookmarks(self, value: bool) -> None:
        self.__rename_duplicate_bookmarks = value

    @property
    def smart_style_behavior(self) -> bool:
        return self.__smart_style_behavior

    @smart_style_behavior.setter
    def smart_style_behavior(self, value: bool) -> None:
        self.__smart_style_behavior = value

    @property
    def use_existing_lists(self) -> bool:
        return self.__use_existing_lists

    @use_existing_lists.setter
    def use_existing_lists(self, value: bool) -> None:
        self.__use_existing_lists = value