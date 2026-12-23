from __future__ import annotations
from aspose.words_foss.model.math.mathobject import MathObject
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import mathattr
    from aspose.words_foss.model.formatting.attrcollection import AttrCollection
    from aspose.words_foss.model.math.mathbasejustification import MathBaseJustification
    from aspose.words_foss.model.math.mathmatrixcolumnprcollection import MathMatrixColumnPrCollection
    from aspose.words_foss.model.math.mathobjecttype import MathObjectType
    from aspose.words_foss.model.math.mathspacingrule import MathSpacingRule
    from aspose.words_foss.model.nodes.node import Node
else:
    mathattr = _lazy_import(globals(), 'mathattr', 'aspose.words_foss.model.formatting', 'mathattr')
    MathBaseJustification = _lazy_import(globals(), 'MathBaseJustification', 'aspose.words_foss.model.math.mathbasejustification', 'MathBaseJustification')
    MathMatrixColumnPrCollection = _lazy_import(globals(), 'MathMatrixColumnPrCollection', 'aspose.words_foss.model.math.mathmatrixcolumnprcollection', 'MathMatrixColumnPrCollection')
    MathObjectType = _lazy_import(globals(), 'MathObjectType', 'aspose.words_foss.model.math.mathobjecttype', 'MathObjectType')
    MathSpacingRule = _lazy_import(globals(), 'MathSpacingRule', 'aspose.words_foss.model.math.mathspacingrule', 'MathSpacingRule')


class MathObjectMatrix(MathObject):
    __ceiling_for_minimum_column_width: int = 31680

    def __init__(self) -> None:
        super().__init__()
        self.__column_pr_collection: MathMatrixColumnPrCollection = MathMatrixColumnPrCollection()
        self.__is_eq_array: bool = False

    @property
    def base_justification(self) -> MathBaseJustification:
        return MathBaseJustification(self.fetch_attr(mathattr.BaseJustification))

    @base_justification.setter
    def base_justification(self, value: MathBaseJustification) -> None:
        self.set_attr(mathattr.BaseJustification, value, value != MathBaseJustification.Default)

    def can_insert(self, node: Node) -> bool:
        return (node.node_type == NodeType.OfficeMath
                and node.math_object.math_object_type == MathObjectType.MatrixRow)

    def clone_core(self) -> AttrCollection:
        lhs = super().clone_core()
        lhs.__column_pr_collection = self.__column_pr_collection.clone()
        return lhs

    @property
    def column_gap(self) -> int:
        return int(self.fetch_attr(mathattr.ColumnGap))

    @column_gap.setter
    def column_gap(self, value: int) -> None:
        self.set_attr(mathattr.ColumnGap, value, value != 0)

    @property
    def column_pr_collection(self) -> MathMatrixColumnPrCollection:
        return self.__column_pr_collection

    @property
    def column_spacing_rule(self) -> MathSpacingRule:
        return MathSpacingRule(self.fetch_attr(mathattr.ColumnGapRule))

    @column_spacing_rule.setter
    def column_spacing_rule(self, value: MathSpacingRule) -> None:
        self.set_attr(mathattr.ColumnGapRule, value, value != MathSpacingRule.Default)

    @property
    def is_eq_array(self) -> bool:
        return self.__is_eq_array

    @is_eq_array.setter
    def is_eq_array(self, value: bool) -> None:
        self.__is_eq_array = value

    @property
    def is_hide_placeholders(self) -> bool:
        return bool(self.fetch_attr(mathattr.IsHidePlaceholders))

    @is_hide_placeholders.setter
    def is_hide_placeholders(self, value: bool) -> None:
        self.set_attr(mathattr.IsHidePlaceholders, value, value)

    @property
    def math_object_type(self) -> MathObjectType:
        return MathObjectType.Matrix

    @property
    def minimum_column_width(self) -> int:
        return int(self.fetch_attr(mathattr.MinColumnWidth))

    @minimum_column_width.setter
    def minimum_column_width(self, value: int) -> None:
        if value > self.__ceiling_for_minimum_column_width:
            value = self.__ceiling_for_minimum_column_width
        self.set_attr(mathattr.MinColumnWidth, value, value != 0)

    @property
    def row_spacing(self) -> int:
        return int(self.fetch_attr(mathattr.RowSpacing))

    @row_spacing.setter
    def row_spacing(self, value: int) -> None:
        self.set_attr(mathattr.RowSpacing, value, value != 0)

    @property
    def row_spacing_rule(self) -> MathSpacingRule:
        return MathSpacingRule(self.fetch_attr(mathattr.RowSpacingRule))

    @row_spacing_rule.setter
    def row_spacing_rule(self, value: MathSpacingRule) -> None:
        self.set_attr(mathattr.RowSpacingRule, value, value != MathSpacingRule.Default)