from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import bitutil
else:
    bitutil = _lazy_import(globals(), 'bitutil', 'aspose.foundation.base', 'bitutil')


class StylePaneFormatFilterSettings:
    StylePaneFormatFilterDefault: int = 0x5024
    __all_styles_bit: int = 0x0001
    __custom_styles_bit: int = 0x0002
    __latent_styles_bit: int = 0x0004
    __styles_in_use_bit: int = 0x0008
    __heading_styles_bit: int = 0x0020
    __numbering_styles_bit: int = 0x0040
    __table_styles_bit: int = 0x0080
    __direct_formatting_on_runs_bit: int = 0x0100
    __direct_formatting_on_paragraphs_bit: int = 0x0200
    __direct_formatting_on_numbering_bit: int = 0x0400
    __direct_formatting_on_tables_bit: int = 0x0800
    __clear_formatting_bit: int = 0x1000
    __top_3_heading_styles_bit: int = 0x2000
    __visible_styles_bit: int = 0x4000
    __alternate_style_names_bit: int = 0x8000

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, defaultFlags: int, /) -> None: ...
    def __init__(self, defaultFlags: int = ..., /) -> None:
        if defaultFlags is ...:
            self.__style_pane_format_filter_flags: int = StylePaneFormatFilterSettings.StylePaneFormatFilterDefault
        else:
            self.__style_pane_format_filter_flags = defaultFlags

    @property
    def all_styles(self) -> bool:
        return bitutil.is_set_int_32(self.__style_pane_format_filter_flags, self.__all_styles_bit)

    @all_styles.setter
    def all_styles(self, value: bool) -> None:
        self.set_flag(self.__all_styles_bit, value)

    @property
    def alternate_style_names(self) -> bool:
        return bitutil.is_set_int_32(self.__style_pane_format_filter_flags, self.__alternate_style_names_bit)

    @alternate_style_names.setter
    def alternate_style_names(self, value: bool) -> None:
        self.set_flag(self.__alternate_style_names_bit, value)

    @property
    def clear_formatting(self) -> bool:
        return bitutil.is_set_int_32(self.__style_pane_format_filter_flags, self.__clear_formatting_bit)

    @clear_formatting.setter
    def clear_formatting(self, value: bool) -> None:
        self.set_flag(self.__clear_formatting_bit, value)

    @property
    def custom_styles(self) -> bool:
        return bitutil.is_set_int_32(self.__style_pane_format_filter_flags, self.__custom_styles_bit)

    @custom_styles.setter
    def custom_styles(self, value: bool) -> None:
        self.set_flag(self.__custom_styles_bit, value)

    @property
    def data(self) -> int:
        return self.__style_pane_format_filter_flags

    @data.setter
    def data(self, value: int) -> None:
        self.__style_pane_format_filter_flags = value

    @property
    def direct_formatting_on_numbering(self) -> bool:
        return bitutil.is_set_int_32(self.__style_pane_format_filter_flags, self.__direct_formatting_on_numbering_bit)

    @direct_formatting_on_numbering.setter
    def direct_formatting_on_numbering(self, value: bool) -> None:
        self.set_flag(self.__direct_formatting_on_numbering_bit, value)

    @property
    def direct_formatting_on_paragraphs(self) -> bool:
        return bitutil.is_set_int_32(self.__style_pane_format_filter_flags, self.__direct_formatting_on_paragraphs_bit)

    @direct_formatting_on_paragraphs.setter
    def direct_formatting_on_paragraphs(self, value: bool) -> None:
        self.set_flag(self.__direct_formatting_on_paragraphs_bit, value)

    @property
    def direct_formatting_on_runs(self) -> bool:
        return bitutil.is_set_int_32(self.__style_pane_format_filter_flags, self.__direct_formatting_on_runs_bit)

    @direct_formatting_on_runs.setter
    def direct_formatting_on_runs(self, value: bool) -> None:
        self.set_flag(self.__direct_formatting_on_runs_bit, value)

    @property
    def direct_formatting_on_tables(self) -> bool:
        return bitutil.is_set_int_32(self.__style_pane_format_filter_flags, self.__direct_formatting_on_tables_bit)

    @direct_formatting_on_tables.setter
    def direct_formatting_on_tables(self, value: bool) -> None:
        self.set_flag(self.__direct_formatting_on_tables_bit, value)

    @property
    def heading_styles(self) -> bool:
        return bitutil.is_set_int_32(self.__style_pane_format_filter_flags, self.__heading_styles_bit)

    @heading_styles.setter
    def heading_styles(self, value: bool) -> None:
        self.set_flag(self.__heading_styles_bit, value)

    @property
    def latent_styles(self) -> bool:
        return bitutil.is_set_int_32(self.__style_pane_format_filter_flags, self.__latent_styles_bit)

    @latent_styles.setter
    def latent_styles(self, value: bool) -> None:
        self.set_flag(self.__latent_styles_bit, value)

    @property
    def numbering_styles(self) -> bool:
        return bitutil.is_set_int_32(self.__style_pane_format_filter_flags, self.__numbering_styles_bit)

    @numbering_styles.setter
    def numbering_styles(self, value: bool) -> None:
        self.set_flag(self.__numbering_styles_bit, value)

    def set_flag(self, flag: int, value: bool) -> None:
        self.__style_pane_format_filter_flags = bitutil.set_bit(self.__style_pane_format_filter_flags, flag, value)

    @property
    def styles_in_use(self) -> bool:
        return bitutil.is_set_int_32(self.__style_pane_format_filter_flags, self.__styles_in_use_bit)

    @styles_in_use.setter
    def styles_in_use(self, value: bool) -> None:
        self.set_flag(self.__styles_in_use_bit, value)

    @property
    def table_styles(self) -> bool:
        return bitutil.is_set_int_32(self.__style_pane_format_filter_flags, self.__table_styles_bit)

    @table_styles.setter
    def table_styles(self, value: bool) -> None:
        self.set_flag(self.__table_styles_bit, value)

    @property
    def top_3_heading_styles(self) -> bool:
        return bitutil.is_set_int_32(self.__style_pane_format_filter_flags, self.__top_3_heading_styles_bit)

    @top_3_heading_styles.setter
    def top_3_heading_styles(self, value: bool) -> None:
        self.set_flag(self.__top_3_heading_styles_bit, value)

    @property
    def visible_styles(self) -> bool:
        return bitutil.is_set_int_32(self.__style_pane_format_filter_flags, self.__visible_styles_bit)

    @visible_styles.setter
    def visible_styles(self, value: bool) -> None:
        self.set_flag(self.__visible_styles_bit, value)