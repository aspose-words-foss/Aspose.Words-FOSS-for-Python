from __future__ import annotations
from aspose.words_foss.model.lists.listlevel_partial_part_1 import ListLevel_partial_part_1
from aspose.words_foss.model.lists.listlevel_partial_part_2 import ListLevel_partial_part_2

import copy
from typing import overload

from aspose.words_foss.model.formatting.irunattrsource import IRunAttrSource
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.numbering import numberconverter
    from aspose.words_foss.model.styles import styleindex
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import stringutil
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.text.font import Font
    from aspose.words_foss.model.lists.listlevelalignment import ListLevelAlignment
    from aspose.words_foss.model.lists.listtrailingcharacter import ListTrailingCharacter
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.model.text.runpr import RunPr
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    numberconverter = _lazy_import(globals(), 'numberconverter', 'aspose.words_foss.model.numbering', 'numberconverter')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    Font = _lazy_import(globals(), 'Font', 'aspose.words_foss.model.text.font', 'Font')
    ListLevelAlignment = _lazy_import(globals(), 'ListLevelAlignment', 'aspose.words_foss.model.lists.listlevelalignment', 'ListLevelAlignment')
    ListTrailingCharacter = _lazy_import(globals(), 'ListTrailingCharacter', 'aspose.words_foss.model.lists.listtrailingcharacter', 'ListTrailingCharacter')
    NumberStyle = _lazy_import(globals(), 'NumberStyle', 'aspose.words_foss.model.numbering.numberstyle', 'NumberStyle')
    ParaPr = _lazy_import(globals(), 'ParaPr', 'aspose.words_foss.model.text.parapr', 'ParaPr')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')


class ListLevel(ListLevel_partial_part_1, ListLevel_partial_part_2, IRunAttrSource):
    MaxNumberFormatLength: int = 31
    MinLevel: int = 0
    MaxLevels: int = 9
    LeftIndent: int = 36
    DefaultNumberHanging: int = 18
    __place_holders_string: str = "\x00\x01\x02\x03\x04\x05\x06\x07\x08"

    @overload
    def __init__(self, document: DocumentBase, levelNumber: int, /) -> None: ...
    @overload
    def __init__(self, parentListLevel: ListLevel, parentRunAttrs: IRunAttrSource, /) -> None: ...
    def __init__(self, document: DocumentBase | ListLevel, levelNumber: int | IRunAttrSource, /) -> None:
        self.IsTentative = False
        self.__document = None
        self.__level_number = 0
        self.__start_at = 1
        self.__number_style = NumberStyle(0)
        self.__custom_number_style = ""
        self.__number_format = ""
        self.__alignment = ListLevelAlignment(0)
        self.__is_legal = False
        self.__restart_after_level = 0
        self.__trailing_character = ListTrailingCharacter(0)
        self.__para_pr = ParaPr()
        self.__run_pr = RunPr()
        self.__picture_bullet_id = -1
        self.__legacy = False
        self.__legacy_space = 0
        self.__legacy_indent = 0
        self.__legacy_prev_space = False
        self.__legacy_prev = False
        self.__para_style_istd = styleindex.Nil
        self.__font = None
        self.__parent_run_attr_source = None
        self.__parent_list_level = None
        if isinstance(document, ListLevel):
            self.__document = document.__document
            self.__parent_list_level = document
            self.__parent_run_attr_source = levelNumber
        else:
            self.__document = document
            self.__level_number = ListLevel.make_level_number_valid(levelNumber)
            self.__restart_after_level = levelNumber - 1

    @property
    def alignment(self) -> ListLevelAlignment:
        return self.get_instance.__alignment

    @alignment.setter
    def alignment(self, value: ListLevelAlignment) -> None:
        self.get_instance.__alignment = value

    def clear_run_attrs(self) -> None:
        self.run_pr.clear()

    def clone(self, dstDocument: DocumentBase) -> ListLevel:
        lhs = copy.copy(self)
        lhs.__document = dstDocument
        lhs.__para_pr = attrcollectionextension.clone(self.__para_pr)
        lhs.__run_pr = attrcollectionextension.clone(self.__run_pr)
        lhs.__font = None
        return lhs

    @property
    def custom_number_style(self) -> str:
        if self.get_instance.number_style == NumberStyle.Custom:
            return self.get_instance.__custom_number_style
        return ""

    @custom_number_style.setter
    def custom_number_style(self, value: str) -> None:
        if stringutil.has_chars(value):
            self.get_instance.number_style = NumberStyle.Custom
        self.get_instance.__custom_number_style = value

    @property
    def custom_number_style_format(self) -> str:
        return self.custom_number_style

    @custom_number_style_format.setter
    def custom_number_style_format(self, value: str) -> None:
        argumentutil.check_not_null(value, "CustomNumberStyleFormat")
        self.custom_number_style = value

    @property
    def font(self) -> Font:
        if self.__font is None:
            self.__font = Font(self, self.__document)
        return self.__font

    @overload
    def get_direct_run_attr(self, key: int, /) -> object: ...
    @overload
    def get_direct_run_attr(self, key: int, revisionsView: RevisionsView, /) -> object: ...
    def get_direct_run_attr(self, key: int, revisionsView: RevisionsView = ..., /) -> object:
        return self.run_pr[key]

    @staticmethod
    def get_effective_value(index: int, numberStyle: NumberStyle, customNumberStyleFormat: str) -> str:
        min_index = 1
        max_index = 32767
        custom_number_style_format_arg_name = "customNumberStyleFormat"

        if index < min_index or index > max_index:
            raise ArgumentOutOfRangeException(
                "index",
                index,
                f"Specified argument must be in the range from {min_index} to {max_index}.")

        if (not customNumberStyleFormat) and numberStyle == NumberStyle.Custom:
            raise ArgumentException(
                "Specified argument must not be null or empty if the number style is custom.",
                custom_number_style_format_arg_name)

        if customNumberStyleFormat and numberStyle != NumberStyle.Custom:
            raise ArgumentException(
                "For this number style, the specified argument must be null or empty.",
                custom_number_style_format_arg_name)

        return numberconverter.number_to_string(index, numberStyle, customNumberStyleFormat, True)

    @property
    def get_instance(self) -> ListLevel:
        if self.__parent_list_level is not None:
            return self.__parent_list_level
        return self

    @staticmethod
    def is_alignment_valid(alignment: ListLevelAlignment) -> bool:
        return ListLevelAlignment.Left <= alignment and alignment <= ListLevelAlignment.Right

    @property
    def is_legal(self) -> bool:
        return self.get_instance.__is_legal

    @is_legal.setter
    def is_legal(self, value: bool) -> None:
        self.get_instance.__is_legal = value

    @staticmethod
    def is_level_number_valid(levelNumber: int) -> bool:
        return levelNumber >= ListLevel.MinLevel and levelNumber < ListLevel.MaxLevels

    @staticmethod
    def is_number_format_chars_valid(value: str) -> bool:
        return value is not None and value.find("\uffff") < 0

    @staticmethod
    def is_number_format_length_valid(value: str) -> bool:
        return value is not None and len(value.encode("utf-16-le", "surrogatepass")) // 2 <= ListLevel.MaxNumberFormatLength

    @staticmethod
    def is_number_format_valid(value: str) -> bool:
        return ListLevel.is_number_format_length_valid(value) and ListLevel.is_number_format_chars_valid(value)

    @staticmethod
    def is_number_style_valid(numberStyle: NumberStyle) -> bool:
        return (
            (NumberStyle.Arabic <= numberStyle and numberStyle <= NumberStyle.UppercaseRussian)
            or numberStyle == NumberStyle.None_
            or numberStyle == NumberStyle.Custom
        )

    @staticmethod
    def is_placeholder_valid(numberFormat: str, levelNumber: int) -> bool:
        for c in numberFormat:
            if ListLevel.__place_holders_string.find(c) > levelNumber:
                return False
        return True

    @staticmethod
    def is_trailing_character_valid(trailingChar: ListTrailingCharacter) -> bool:
        return ListTrailingCharacter.Tab <= trailingChar and trailingChar <= ListTrailingCharacter.Nothing

    @property
    def legacy_prev_space(self) -> bool:
        return self.get_instance.__legacy_prev_space

    @legacy_prev_space.setter
    def legacy_prev_space(self, value: bool) -> None:
        self.get_instance.__legacy_prev_space = value

    @staticmethod
    def make_level_number_valid(levelNumber: int) -> int:
        return levelNumber if ListLevel.is_level_number_valid(levelNumber) else ListLevel.MinLevel

    @property
    def number_style(self) -> NumberStyle:
        return self.get_instance.__number_style

    @number_style.setter
    def number_style(self, value: NumberStyle) -> None:
        if value != NumberStyle.Custom:
            self.get_instance.__custom_number_style = ""
        self.get_instance.__number_style = value

    @property
    def picture_bullet_id(self) -> int:
        return self.get_instance.__picture_bullet_id

    @picture_bullet_id.setter
    def picture_bullet_id(self, value: int) -> None:
        self.get_instance.__picture_bullet_id = value

    def remove_run_attr(self, key: int) -> None:
        self.run_pr.remove(key)

    @property
    def run_pr(self) -> RunPr:
        return self.get_instance.__run_pr

    def set_run_attr(self, key: int, value: object) -> None:
        self.run_pr.set_attr(key, value)

    @property
    def trailing_character(self) -> ListTrailingCharacter:
        return self.get_instance.__trailing_character

    @trailing_character.setter
    def trailing_character(self, value: ListTrailingCharacter) -> None:
        self.get_instance.__trailing_character = value

    def __hash__(self) -> int:
        return self.get_hash_code()


from inspect import getattr_static as _static

ListLevel.__init__ = _api.keywords(_static(ListLevel, '__init__'), False, [['document', 'levelNumber'], ['parentListLevel', 'parentRunAttrs']])
ListLevel.get_effective_value = _api.keywords(_static(ListLevel, 'get_effective_value'), True, [['index', 'numberStyle', 'customNumberStyleFormat']])
