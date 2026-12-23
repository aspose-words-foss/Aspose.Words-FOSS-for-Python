from __future__ import annotations
from aspose.words_foss.model.styles.style_partial_part_1 import Style_partial_part_1
from aspose.words_foss.model.styles.style_partial_part_2 import Style_partial_part_2
from aspose.words_foss.model.styles.style_partial_part_3 import Style_partial_part_3
from aspose.words_foss.model.styles.style_partial_part_4 import Style_partial_part_4
from aspose.words_foss.model.styles.style_partial_part_5 import Style_partial_part_5
from typing import TYPE_CHECKING
from aspose.words_foss.model.formatting.iparaattrsource import IParaAttrSource
from aspose.words_foss.model.formatting.irunattrsource import IRunAttrSource
from aspose.words_foss.model.text.parapr import ParaPr
from aspose.words_foss.model.text.runpr import RunPr
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from aspose.words_foss.model.styles.styletype import StyleType
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.styles import styleindex
    from aspose.words_foss.model.text.frameformat import FrameFormat
else:
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
if TYPE_CHECKING:
    from aspose.words_foss.model.styles.tablestyle import TableStyle

if TYPE_CHECKING:
    from aspose.words_foss.model.text.font import Font
    from aspose.words_foss.model.text.listformat import ListFormat
    from aspose.words_foss.model.text.paragraphformat import ParagraphFormat
    from aspose.words_foss.model.styles.stylecollection import StyleCollection


class Style(Style_partial_part_1, Style_partial_part_2, Style_partial_part_3, Style_partial_part_4, Style_partial_part_5, IParaAttrSource, IRunAttrSource):
    ComparisonIgnorableKeys: list[int] = [30, 40, 50, 1000, 1120, 1580, 1610, 1620, 1630, 1640, 4005, 4400]
    __empty_run_pr: RunPr = RunPr()
    __empty_para_pr: ParaPr = ParaPr()
    MaxUIPriority: int = 99

    def __init__(self, styleType: StyleType) -> None:
        self.RawInvalidHeight = False
        self.RawHasUpe = False
        self.RawInternalUse = False
        self.__istd = styleindex.Nil
        self.__sti = StyleIdentifier.Nil
        self.__cloned_from_sti = StyleIdentifier.Nil
        self.__type = styleType
        self.__based_on_istd = styleindex.Nil
        self.__next_istd = styleindex.Nil
        self.__automatically_update = False
        self.__hidden = False
        self.__semi_hidden = False
        self.__locked = False
        self.__unhide_when_used = False
        self.__is_quick_style = False
        self.__ui_priority = 0
        self.__personal_compose = False
        self.__personal_reply = False
        self.__personal = False
        self.__lids_set = False
        self.__linked_istd = styleindex.Nil
        self.__rsid = 0
        self.__name = None
        self.__para_pr = ParaPr()
        self.__run_pr = RunPr()
        self.__styles = None
        self.__font_cache = None
        self.__paragraph_format_cache = None
        self.__frame_format_cache = None
        self.__list_format_cache = None

    @property
    def built_in(self) -> bool:
        return self.__sti != StyleIdentifier.User

    def clear_para_attrs(self) -> None:
        self.__para_pr.clear()

    def clear_run_attrs(self) -> None:
        self.__run_pr.clear()

    @property
    def cloned_from_style_identifier(self) -> StyleIdentifier:
        return self.__cloned_from_sti

    @property
    def hidden(self) -> bool:
        return self.__hidden

    @hidden.setter
    def hidden(self, value: bool) -> None:
        self.__hidden = value

    @property
    def priority(self) -> int:
        return self.__ui_priority

    @priority.setter
    def priority(self, value: int) -> None:
        self.__ui_priority = value

    def remove_para_attr(self, key: int) -> None:
        self.__para_pr.remove(key)

    def remove_run_attr(self, key: int) -> None:
        self.__run_pr.remove(key)

    @property
    def rsid(self) -> int:
        return self.__rsid

    @rsid.setter
    def rsid(self, value: int) -> None:
        self.__rsid = value

    @property
    def semi_hidden(self) -> bool:
        return self.__semi_hidden

    @semi_hidden.setter
    def semi_hidden(self, value: bool) -> None:
        self.__semi_hidden = value

    @property
    def style_identifier(self) -> StyleIdentifier:
        return self.__sti

    def __str__(self) -> str:
        return self.to_string()

    def as_table_style(self) -> 'TableStyle':
        """This object as TableStyle, None if it is not one."""
        from aspose.words_foss.model.styles.tablestyle import TableStyle
        return self if isinstance(self, TableStyle) else None


from inspect import getattr_static as _static

Style.type = _static(Style, 'type_')
Style.__init__ = _api.keywords(_static(Style, '__init__'), False, [['styleType']])
