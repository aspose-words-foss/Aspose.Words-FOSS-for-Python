from __future__ import annotations

from abc import ABC, abstractmethod
from enum import IntEnum
from typing import overload

from aspose.words_foss.model.lists.ilistlabelbuildbehaviour import IListLabelBuildBehaviour
from aspose.words_foss.model.lists.listlabelutil_partial_part_1 import ListLabelUtil_partial_part_1
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import arrayutil
    from aspose.foundation.base import bitutil
    from dotnet.encoding import StringBuilder
    from dotnet.globalization import CharUnicodeInfo
    from dotnet.globalization import UnicodeCategory
    from aspose.words_foss.model.lists.listlevel import ListLevel
    from aspose.words_foss.model.lists.listnumberstate import ListNumberState
    from aspose.words_foss.model.numbering.numberconverter import number_to_localized_string
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
else:
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    bitutil = _lazy_import(globals(), 'bitutil', 'aspose.foundation.base', 'bitutil')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    CharUnicodeInfo = _lazy_import(globals(), 'CharUnicodeInfo', 'dotnet.globalization', 'CharUnicodeInfo')
    UnicodeCategory = _lazy_import(globals(), 'UnicodeCategory', 'dotnet.globalization', 'UnicodeCategory')
    ListLevel = _lazy_import(globals(), 'ListLevel', 'aspose.words_foss.model.lists.listlevel', 'ListLevel')
    number_to_localized_string = _lazy_import(globals(), 'number_to_localized_string', 'aspose.words_foss.model.numbering.numberconverter', 'number_to_localized_string')
    NumberStyle = _lazy_import(globals(), 'NumberStyle', 'aspose.words_foss.model.numbering.numberstyle', 'NumberStyle')


class ListLabelUtil(ListLabelUtil_partial_part_1):
    class ListLabelAction(IntEnum):
        Undetermined = 0
        UpdateAndSet = 1
        UpdateAndClear = 2
        Clear = 3

        @classmethod
        def _missing_(cls, value):
            if not isinstance(value, int):
                return None
            member = int.__new__(cls, value)
            member._name_ = str(value)
            member._value_ = value
            return member

    class IListLabelBuilder(ABC):
        @abstractmethod
        def append(self, c: str) -> None:
            raise NotImplementedError

        @property
        @abstractmethod
        def length(self) -> int:
            raise NotImplementedError

        @length.setter
        @abstractmethod
        def length(self, value: int) -> None:
            raise NotImplementedError

    class ListLabelBuilder(IListLabelBuilder):
        def __init__(self) -> None:
            self.__builder: StringBuilder = StringBuilder()

        def append(self, c: str) -> None:
            self.__builder.append(c)

        @property
        def length(self) -> int:
            return self.__builder.length

        @length.setter
        def length(self, value: int) -> None:
            self.__builder.length = value

        def to_string(self) -> str:
            return self.__builder.to_string()

        def __str__(self) -> str:
            return self.to_string()

    class ListLabelFragmentsBuilder(IListLabelBuilder):
        def __init__(self) -> None:
            self.__list: list[str] = []

        def append(self, c: str) -> None:
            self.__list.append(c)

        def get_fragments(self) -> list[str]:
            return list(self.__list)

        @property
        def length(self) -> int:
            return len(self.__list)

        @length.setter
        def length(self, value: int) -> None:
            # Setter of length is used for trim non level number chars.
            # In case of list label fragment we should not trim it.
            pass

    class EmptyListLabelBuildBehaviour(IListLabelBuildBehaviour):
        Instance: IListLabelBuildBehaviour

        def __init__(self) -> None:
            pass

        def finalize_list_label_length(self, listLabelLength: int) -> int:
            return listLabelLength

        def normalize_number_style(self, numberStyle: NumberStyle) -> NumberStyle:
            return numberStyle

        def notify_list_number_appended(self, listLabelLength: int) -> None:
            # Nobody to notify.
            pass

        def should_append_not_list_number_char(self, c: str) -> bool:
            return True

    @overload
    @staticmethod
    def build_full_list_label(state: ListNumberState, behaviour: IListLabelBuildBehaviour, separator: str, /) -> str: ...
    @overload
    @staticmethod
    def build_full_list_label(state: ListNumberState, minLevel: int, behaviour: IListLabelBuildBehaviour, separator: str, /) -> str: ...
    @staticmethod
    def build_full_list_label(state: ListNumberState, behaviour: IListLabelBuildBehaviour | int, separator: str | IListLabelBuildBehaviour, separator_4: str = ..., /) -> str:
        if isinstance(behaviour, int):
            min_level = behaviour
            behaviour, separator = separator, separator_4
        else:
            min_level = ListLevel.MinLevel

        full_label = StringBuilder()

        # Go back from the current level.
        min_level_used = state.current_level + 1
        for level in range(state.current_level, min_level - 1, -1):
            # Do not add a label for the level if the level was already used via NumberFormat of the previous levels.
            if level >= min_level_used:
                continue

            if not ListLabelUtil.is_accounted_for_ref(state, level):
                continue

            level_pr = state.get_list_level(level)

            level_label, min_level_used_for_this_level = ListLabelUtil.build_level_label_string(state, level_pr, behaviour)

            # WORDSNET-13141 MS Word misses a dot symbol, if it is the last symbol of list level and next list level starts with parentheses.
            if level_label.endswith(".") and full_label.length > 0 and full_label[0] == "(":
                level_label = level_label[:-1]

            if separator and full_label.length != 0:
                full_label.insert(0, separator)

            full_label.insert(0, level_label)

            if min_level_used_for_this_level < min_level_used:
                min_level_used = min_level_used_for_this_level

        return full_label.to_string()

    @staticmethod
    def build_level_label(builder: ListLabelUtil.IListLabelBuilder, state: ListNumberState, levelPr: ListLevel, behaviour: IListLabelBuildBehaviour, isArabicNumbersWithoutSeparators: bool) -> int:
        if behaviour is None:
            behaviour = ListLabelUtil.EmptyListLabelBuildBehaviour.Instance

        min_level_used = levelPr.level_number

        # C# walks the format by UTF-16 code units, so walk it the same way.
        units = levelPr.number_format.encode("utf-16-le", "surrogatepass")
        for k in range(0, len(units), 2):
            code = units[k] | (units[k + 1] << 8)
            c = chr(code)

            # WORDSNET-14314 MS Word does not show non-printable characters in list label
            # in fixed file formats. Some of them are characters from Unicode category 'Format'.
            #
            # WORDSJAVA-1908 '-' is acceptable symbol
            if CharUnicodeInfo.get_unicode_category(c) == UnicodeCategory.Format and c != '\u00AD':
                continue

            if ListLevel.is_level_number_valid(code):
                # WORDSNET-12589 Avoid to build label if NumberStyle is None.
                # WORDSNET-17863 Check NumberStyle of list level of current placeholder instead of NumberStyle of list
                # level of current paragraph. In addition, Word ignores bulleted list levels in placeholders.
                # See [MS-OI29500], 2.1.285: If the numFmt is bullet, Word will use the literal text in lvlText,
                # ignoring %x syntax in lvlText.
                place_holder_level = state.get_list_level(code)
                if ListLabelUtil.has_counter(place_holder_level.number_style):
                    label_part = ListLabelUtil.build_list_label_part(state, levelPr, code, isArabicNumbersWithoutSeparators, behaviour)
                    if label_part:
                        builder.append(label_part)
                        behaviour.notify_list_number_appended(builder.length)

                    if min_level_used > code:
                        min_level_used = code
            elif not isArabicNumbersWithoutSeparators and behaviour.should_append_not_list_number_char(c):
                builder.append(c)

        builder.length = behaviour.finalize_list_label_length(builder.length)

        return min_level_used

    @staticmethod
    def build_level_label_fragments(state: ListNumberState, levelPr: ListLevel, behaviour: IListLabelBuildBehaviour, isArabicNumbersWithoutSeparators: bool) -> tuple[list[str], int]:
        builder = ListLabelUtil.create_list_label_fragments_builder()
        min_level_used = ListLabelUtil.build_level_label(builder, state, levelPr, behaviour, isArabicNumbersWithoutSeparators)
        return builder.get_fragments(), min_level_used

    @staticmethod
    def build_level_label_string(state: ListNumberState, levelPr: ListLevel, behaviour: IListLabelBuildBehaviour) -> tuple[str, int]:
        fragments, min_level_used = ListLabelUtil.build_level_label_fragments(state, levelPr, behaviour, False)
        return arrayutil.string_array_to_string(fragments), min_level_used

    @staticmethod
    def build_list_label(state: ListNumberState, behaviour: IListLabelBuildBehaviour) -> str:
        builder = ListLabelUtil.create_list_label_builder()
        ListLabelUtil.build_level_label(builder, state, state.get_list_level(), behaviour, False)
        return builder.to_string()

    @staticmethod
    def build_list_label_part(state: ListNumberState, currentLevelPr: ListLevel, levelOfLabel: int, isArabicNumbersWithoutSeparators: bool, behaviour: IListLabelBuildBehaviour) -> str:
        number = state.get_number(levelOfLabel)

        level_pr_of_label = state.get_list_level(levelOfLabel)

        # WORDSNET-9829 Skip level with picture number style
        if level_pr_of_label.has_picture_bullet:
            return ""

        number_style = behaviour.normalize_number_style(level_pr_of_label.number_style)

        if number_style == NumberStyle.Bullet:
            return level_pr_of_label.number_format

        # Most likely we don't need to check anything regarding levelOfLabel.
        # All levels output here are less or equal than current. And all they
        # should be output as Arabic for legal lists.
        # Several number styles are not affected by IsLegal.
        if isArabicNumbersWithoutSeparators or (
            currentLevelPr.is_legal and ListLabelUtil.has_counter(number_style) and number_style != NumberStyle.LeadingZero
        ):
            number_style = NumberStyle.Arabic

        # WORDSNET-5554 We should take state.LocaleId into consideration, to handle language depended OrdinalSuffix.
        return number_to_localized_string(number, number_style, level_pr_of_label.custom_number_style, True, state.locale_id)

    @staticmethod
    def create_list_label_builder() -> ListLabelUtil.ListLabelBuilder:
        return ListLabelUtil.ListLabelBuilder()

    @staticmethod
    def create_list_label_fragments_builder() -> ListLabelUtil.ListLabelFragmentsBuilder:
        return ListLabelUtil.ListLabelFragmentsBuilder()

    @staticmethod
    def has_counter(numberStyle: NumberStyle) -> bool:
        return numberStyle != NumberStyle.None_ and numberStyle != NumberStyle.Bullet

    @staticmethod
    def is_accounted_for_ref(state: ListNumberState, level: int) -> bool:
        all_levels = 0x1FF

        # Bit mask to test whether higher levels were used.
        higher_levels = all_levels >> (ListLevel.MaxLevels - level)

        this_level = 1 << level

        # Level was used so account it.
        if bitutil.is_set_int_32(state.used_levels, this_level):
            return True

        # Otherwise account level only if it before first used level.
        return (state.used_levels & higher_levels) == 0


ListLabelUtil.EmptyListLabelBuildBehaviour.Instance = ListLabelUtil.EmptyListLabelBuildBehaviour()
