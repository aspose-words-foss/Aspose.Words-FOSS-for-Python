from __future__ import annotations

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.styles import styleindex
    from aspose.words_foss.model.styles import styletype
    from aspose.foundation.base import convertutilcore
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    styletype = _lazy_import(globals(), 'styletype', 'aspose.words_foss.model.styles', 'styletype')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')

if TYPE_CHECKING:
    from aspose.words_foss.model.lists.listlevel import ListLevel
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.styles.style import Style


class ListLevel_partial_part_1:

    @staticmethod
    def are_same_legacy_list_levels(expected: ListLevel, actual: ListLevel) -> bool:
        return (
            (expected.legacy == actual.legacy)
            and (expected.number_style == actual.number_style)
            and (expected.number_format == actual.number_format)
            and (expected.run_pr.name_ascii == actual.run_pr.name_ascii)
            and (expected.run_pr.name_other == actual.run_pr.name_other)
            and (expected.legacy_indent == actual.legacy_indent)
            and (expected.legacy_space == actual.legacy_space)
            and (expected.legacy_prev == actual.legacy_prev)
            and (expected.start_at == actual.start_at)
            and (expected.run_pr.color == actual.run_pr.color)
        )

    @staticmethod
    def is_legacy_space_valid(legacySpace: int) -> bool:
        return (legacySpace >= -31680) and (legacySpace <= 31680)

    @staticmethod
    def is_placeholder(c: str) -> bool:
        return '\x00' <= c <= '\x08'

    @property
    def is_restart_after_level_custom(self) -> bool:
        return self.get_instance._ListLevel__restart_after_level != self.get_instance._ListLevel__level_number - 1

    @staticmethod
    def is_restart_after_level_valid(value: int) -> bool:
        from aspose.words_foss.model.lists.listlevel import ListLevel
        return (value >= -1) and (value < ListLevel.MaxLevels)

    @staticmethod
    def is_start_at_valid(value: int) -> bool:
        # This is what MS Word limits the value to.
        return (value >= 0) and (value <= 32767)

    @property
    def legacy(self) -> bool:
        return self.get_instance._ListLevel__legacy

    @legacy.setter
    def legacy(self, value: bool) -> None:
        self.get_instance._ListLevel__legacy = value

    @property
    def legacy_indent(self) -> int:
        return self.get_instance._ListLevel__legacy_indent

    @legacy_indent.setter
    def legacy_indent(self, value: int) -> None:
        self.get_instance._ListLevel__legacy_indent = value

    @property
    def legacy_prev(self) -> bool:
        return self.get_instance._ListLevel__legacy_prev

    @legacy_prev.setter
    def legacy_prev(self, value: bool) -> None:
        self.get_instance._ListLevel__legacy_prev = value

    @property
    def legacy_space(self) -> int:
        return self.get_instance._ListLevel__legacy_space

    @legacy_space.setter
    def legacy_space(self, value: int) -> None:
        self.get_instance._ListLevel__legacy_space = value

    @property
    def level_number(self) -> int:
        return self.get_instance._ListLevel__level_number

    @property
    def linked_style(self) -> Style:
        if self.para_style_istd == styleindex.Nil:
            return None
        else:
            return self._ListLevel__document.styles.get_by_istd(self.para_style_istd, True)

    @linked_style.setter
    def linked_style(self, value: Style) -> None:
        if value is None:
            self.para_style_istd = styleindex.Nil
        else:
            if value.type_ != styletype.StyleType.Paragraph:
                raise ArgumentException("The style must be a paragraph style.")

            if value.document is not self._ListLevel__document:
                raise ArgumentException("The style must belong to this document.")

            self.para_style_istd = value.istd

    @property
    def number_format(self) -> str:
        return self.get_instance._ListLevel__number_format

    @number_format.setter
    def number_format(self, value: str) -> None:
        from aspose.words_foss.model.lists.listlevel import ListLevel
        if not ListLevel.is_number_format_valid(value):
            raise ArgumentException("value")

        self.get_instance._ListLevel__number_format = value

    @property
    def number_position(self) -> float:
        return convertutilcore.twip_to_point(self.para_pr.left_indent + self.para_pr.first_line_indent)

    @number_position.setter
    def number_position(self, value: float) -> None:
        # Lets' say left indent is 100 and the user sets a new number position 80.
        # New left indent should become -20.
        self.para_pr.first_line_indent = convertutilcore.point_to_twip(value) - self.para_pr.left_indent

    @property
    def para_pr(self) -> ParaPr:
        return self.get_instance._ListLevel__para_pr

    @property
    def para_style_istd(self) -> int:
        return self.get_instance._ListLevel__para_style_istd

    @para_style_istd.setter
    def para_style_istd(self, value: int) -> None:
        self.get_instance._ListLevel__para_style_istd = value

    @property
    def restart_after_level(self) -> int:
        return self.get_instance._ListLevel__restart_after_level

    @restart_after_level.setter
    def restart_after_level(self, value: int) -> None:
        if not self.is_restart_after_level_valid(value):
            raise ArgumentOutOfRangeException("value")

        self.get_instance._ListLevel__restart_after_level = value

    def set_number_format_safe(self, value: str) -> None:
        from aspose.words_foss.model.lists.listlevel import ListLevel
        if ListLevel.is_number_format_valid(value):
            self.get_instance._ListLevel__number_format = value

    def set_restart_after_level_safe(self, value: int) -> None:
        if self.is_restart_after_level_valid(value):
            self.get_instance._ListLevel__restart_after_level = value

    def set_start_at_safe(self, value: int) -> None:
        if self.is_start_at_valid(value):
            self.get_instance._ListLevel__start_at = value

    @property
    def start_at(self) -> int:
        return self.get_instance._ListLevel__start_at

    @start_at.setter
    def start_at(self, value: int) -> None:
        if not self.is_start_at_valid(value):
            raise ArgumentOutOfRangeException("value")

        self.get_instance._ListLevel__start_at = value

    @property
    def text_position(self) -> float:
        return convertutilcore.twip_to_point(self.para_pr.left_indent)

    @text_position.setter
    def text_position(self, value: float) -> None:
        # TextPosition corresponds to LeftIndent of the paragraph, but
        # NumberPosition is derived from LeftIndent and FirstLineIndent.
        # Therefore, changing TextPosition will change NumberPosition and we don't want that.
        # So remember the old NumberPosition and reapply it after LeftIndent was modified.
        old_number_position = self.number_position
        self.para_pr.left_indent = convertutilcore.point_to_twip(value)
        self.number_position = old_number_position