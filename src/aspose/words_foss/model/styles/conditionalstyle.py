from __future__ import annotations
from aspose.words_foss.model.styles.conditionalstyle_partial_part_1 import ConditionalStyle_partial_part_1
import copy
from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.formatting.iborderattrsource import IBorderAttrSource
from aspose.words_foss.model.formatting.ishadingattrsource import IShadingAttrSource
from aspose.words_foss.model.formatting.iparaattrsource import IParaAttrSource
from aspose.words_foss.model.formatting.irunattrsource import IRunAttrSource
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.borders.bordercollection import BorderCollection
    from aspose.words_foss.model.tables.cellpr import CellPr
    from aspose.words_foss.model.styles.conditionalstyletype import ConditionalStyleType
    from aspose.words_foss.model.text.font import Font
    from aspose.words_foss.model.text.paragraphformat import ParagraphFormat
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.styles.style import Style
    from aspose.words_foss.model.tables.tablepr import TablePr
    from aspose.words_foss.model.styles.tablestyleoverridetype import TableStyleOverrideType
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    BorderCollection = _lazy_import(globals(), 'BorderCollection', 'aspose.words_foss.model.borders.bordercollection', 'BorderCollection')
    CellPr = _lazy_import(globals(), 'CellPr', 'aspose.words_foss.model.tables.cellpr', 'CellPr')
    ConditionalStyleType = _lazy_import(globals(), 'ConditionalStyleType', 'aspose.words_foss.model.styles.conditionalstyletype', 'ConditionalStyleType')
    Font = _lazy_import(globals(), 'Font', 'aspose.words_foss.model.text.font', 'Font')
    ParagraphFormat = _lazy_import(globals(), 'ParagraphFormat', 'aspose.words_foss.model.text.paragraphformat', 'ParagraphFormat')
    ParaPr = _lazy_import(globals(), 'ParaPr', 'aspose.words_foss.model.text.parapr', 'ParaPr')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    Style = _lazy_import(globals(), 'Style', 'aspose.words_foss.model.styles.style', 'Style')
    TablePr = _lazy_import(globals(), 'TablePr', 'aspose.words_foss.model.tables.tablepr', 'TablePr')
    TableStyleOverrideType = _lazy_import(globals(), 'TableStyleOverrideType', 'aspose.words_foss.model.styles.tablestyleoverridetype', 'TableStyleOverrideType')

if TYPE_CHECKING:
    from aspose.words_foss.model.styles.tablestyle import TableStyle


def _to_int32(value: int) -> int:
    return ((value + 0x80000000) & 0xFFFFFFFF) - 0x80000000


class ConditionalStyle(ConditionalStyle_partial_part_1, IBorderAttrSource, IShadingAttrSource, IParaAttrSource, IRunAttrSource):
    @overload
    def __init__(self, overrideType: TableStyleOverrideType, /) -> None: ...
    @overload
    def __init__(self, overrideType: TableStyleOverrideType, parentStyle: 'TableStyle', /) -> None: ...
    def __init__(self, overrideType: TableStyleOverrideType, parentStyle: 'TableStyle' = ..., /) -> None:
        self.__override_type: TableStyleOverrideType = overrideType
        self.__para_pr: ParaPr = None
        self.__run_pr: RunPr = None
        self.__table_pr: TablePr = None
        self.__row_pr: TablePr = None
        self.__cell_pr: CellPr = None
        self.__parent_style: 'TableStyle' = None if parentStyle is ... else parentStyle
        self.__paragraph_format_cache: ParagraphFormat = None
        self.__font_cache: Font = None
        self.__borders_cache: BorderCollection = None

    @property
    def borders(self) -> BorderCollection:
        if self.__borders_cache is None:
            self.__borders_cache = BorderCollection(self)
        return self.__borders_cache

    @property
    def cell_pr(self) -> CellPr:
        if self.__cell_pr is None:
            self.__cell_pr = CellPr()
        return self.__cell_pr

    @cell_pr.setter
    def cell_pr(self, value: CellPr) -> None:
        self.__cell_pr = value

    def clone(self) -> 'ConditionalStyle':
        lhs = copy.copy(self)

        if self.__para_pr is not None:
            lhs.__para_pr = attrcollectionextension.clone(self.__para_pr)

        if self.__run_pr is not None:
            lhs.__run_pr = attrcollectionextension.clone(self.__run_pr)

        if self.__table_pr is not None:
            lhs.__table_pr = attrcollectionextension.clone(self.__table_pr)

        if self.__row_pr is not None:
            lhs.__row_pr = attrcollectionextension.clone(self.__row_pr)

        if self.__cell_pr is not None:
            lhs.__cell_pr = attrcollectionextension.clone(self.__cell_pr)

        return lhs

    @overload
    def equals(self, obj: object, /) -> bool: ...
    @overload
    def equals(self, style: 'ConditionalStyle', /) -> bool: ...
    def equals(self, obj: 'object | ConditionalStyle', /) -> bool:
        if obj is None:
            return False
        if obj is self:
            return True
        if not isinstance(obj, ConditionalStyle):
            return False
        return (
            self.override_type == obj.override_type
            and self.run_pr.equals(obj.run_pr, Style.ComparisonIgnorableKeys)
            and self.para_pr.equals(obj.para_pr, Style.ComparisonIgnorableKeys)
            and self.cell_pr.equals(obj.cell_pr, Style.ComparisonIgnorableKeys)
            and self.row_pr.equals(obj.row_pr, Style.ComparisonIgnorableKeys)
            and self.table_pr.equals(obj.table_pr, Style.ComparisonIgnorableKeys)
        )

    @property
    def font(self) -> Font:
        if self.__font_cache is None:
            self.__font_cache = Font(self, self.__parent_style.document)
        return self.__font_cache

    def get_hash_code(self) -> int:
        hash_code = int(self.override_type)

        term = self.__run_pr.get_hash_code(Style.ComparisonIgnorableKeys) if self.has_run_formatting else 0
        hash_code = _to_int32((hash_code * 397) ^ term)

        term = self.__para_pr.get_hash_code(Style.ComparisonIgnorableKeys) if self.has_paragraph_formatting else 0
        hash_code = _to_int32((hash_code * 397) ^ term)

        term = self.__cell_pr.get_hash_code(Style.ComparisonIgnorableKeys) if self.has_cell_formatting else 0
        hash_code = _to_int32((hash_code * 397) ^ term)

        term = self.__row_pr.get_hash_code(Style.ComparisonIgnorableKeys) if self.has_row_formatting else 0
        hash_code = _to_int32((hash_code * 397) ^ term)

        term = self.__table_pr.get_hash_code(Style.ComparisonIgnorableKeys) if self.has_table_formatting else 0
        hash_code = _to_int32((hash_code * 397) ^ term)

        return hash_code

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def has_cell_formatting(self) -> bool:
        return self.__cell_pr is not None and self.__cell_pr.count > 0

    @property
    def has_formatting(self) -> bool:
        return (
            self.has_table_formatting
            or self.has_row_formatting
            or self.has_cell_formatting
            or self.has_paragraph_formatting
            or self.has_run_formatting
        )

    @property
    def has_paragraph_formatting(self) -> bool:
        return self.__para_pr is not None and self.__para_pr.count > 0

    @property
    def has_row_formatting(self) -> bool:
        return self.__row_pr is not None and self.__row_pr.count > 0

    @property
    def has_run_formatting(self) -> bool:
        return self.__run_pr is not None and self.__run_pr.count > 0

    @property
    def has_table_formatting(self) -> bool:
        return self.__table_pr is not None and self.__table_pr.count > 0

    @property
    def override_type(self) -> TableStyleOverrideType:
        return self.__override_type

    @property
    def para_pr(self) -> ParaPr:
        if self.__para_pr is None:
            self.__para_pr = ParaPr()
        return self.__para_pr

    @para_pr.setter
    def para_pr(self, value: ParaPr) -> None:
        self.__para_pr = value

    @property
    def paragraph_format(self) -> ParagraphFormat:
        if self.__paragraph_format_cache is None:
            self.__paragraph_format_cache = ParagraphFormat(self, self.__parent_style.styles)
        return self.__paragraph_format_cache

    @property
    def row_pr(self) -> TablePr:
        if self.__row_pr is None:
            self.__row_pr = TablePr()
        return self.__row_pr

    @row_pr.setter
    def row_pr(self, value: TablePr) -> None:
        self.__row_pr = value

    @property
    def run_pr(self) -> RunPr:
        if self.__run_pr is None:
            self.__run_pr = RunPr()
        return self.__run_pr

    @run_pr.setter
    def run_pr(self, value: RunPr) -> None:
        self.__run_pr = value

    def set_parent_style(self, value: 'TableStyle') -> None:
        self.__parent_style = value

    @property
    def table_pr(self) -> TablePr:
        if self.__table_pr is None:
            self.__table_pr = TablePr()
        return self.__table_pr

    @table_pr.setter
    def table_pr(self, value: TablePr) -> None:
        self.__table_pr = value

    @property
    def type_(self) -> ConditionalStyleType:
        mapping = {
            TableStyleOverrideType.FirstRow: ConditionalStyleType.FirstRow,
            TableStyleOverrideType.FirstColumn: ConditionalStyleType.FirstColumn,
            TableStyleOverrideType.LastRow: ConditionalStyleType.LastRow,
            TableStyleOverrideType.LastColumn: ConditionalStyleType.LastColumn,
            TableStyleOverrideType.OddRowBanding: ConditionalStyleType.OddRowBanding,
            TableStyleOverrideType.OddColumnBanding: ConditionalStyleType.OddColumnBanding,
            TableStyleOverrideType.EvenRowBanding: ConditionalStyleType.EvenRowBanding,
            TableStyleOverrideType.EvenColumnBanding: ConditionalStyleType.EvenColumnBanding,
            TableStyleOverrideType.TopLeftCell: ConditionalStyleType.TopLeftCell,
            TableStyleOverrideType.TopRightCell: ConditionalStyleType.TopRightCell,
            TableStyleOverrideType.BottomLeftCell: ConditionalStyleType.BottomLeftCell,
            TableStyleOverrideType.BottomRightCell: ConditionalStyleType.BottomRightCell,
        }
        if self.__override_type in mapping:
            return mapping[self.__override_type]
        # WholeTable and None conditional styles are for internal usage and are not be visible for
        # customers.
        # 'Word does not apply and discards on save any properties within the tblStylePr element when
        # the "type" attribute has a value of "wholeTable"' [MS-OI29500].
        return ConditionalStyleType.FirstRow

    type = type_


from inspect import getattr_static as _static

ConditionalStyle.__init__ = _api.keywords(_static(ConditionalStyle, '__init__'), False, [['overrideType'], ['overrideType', 'parentStyle']])
