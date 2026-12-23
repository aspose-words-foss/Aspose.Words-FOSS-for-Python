from __future__ import annotations
from aspose.words_foss.model.math.mathobject import MathObject
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import mathattr
    from aspose.words_foss.model.math.mathbasejustification import MathBaseJustification
    from aspose.words_foss.model.math.mathobjecttype import MathObjectType
    from aspose.words_foss.model.math.mathspacingrule import MathSpacingRule
else:
    mathattr = _lazy_import(globals(), 'mathattr', 'aspose.words_foss.model.formatting', 'mathattr')
    MathBaseJustification = _lazy_import(globals(), 'MathBaseJustification', 'aspose.words_foss.model.math.mathbasejustification', 'MathBaseJustification')
    MathObjectType = _lazy_import(globals(), 'MathObjectType', 'aspose.words_foss.model.math.mathobjecttype', 'MathObjectType')
    MathSpacingRule = _lazy_import(globals(), 'MathSpacingRule', 'aspose.words_foss.model.math.mathspacingrule', 'MathSpacingRule')


class MathObjectArray(MathObject):
    @property
    def base_justification(self) -> MathBaseJustification:
        return MathBaseJustification(self.fetch_attr(mathattr.BaseJustification))

    @base_justification.setter
    def base_justification(self, value: MathBaseJustification) -> None:
        self.set_attr(mathattr.BaseJustification, value, value != MathBaseJustification.Default)

    @property
    def is_maximum_distribution(self) -> bool:
        return bool(self.fetch_attr(mathattr.MaxDist))

    @is_maximum_distribution.setter
    def is_maximum_distribution(self, value: bool) -> None:
        self.set_attr(mathattr.MaxDist, value, value)

    @property
    def is_object_distribution(self) -> bool:
        return bool(self.fetch_attr(mathattr.ObjDist))

    @is_object_distribution.setter
    def is_object_distribution(self, value: bool) -> None:
        self.set_attr(mathattr.ObjDist, value, value)

    @property
    def math_object_type(self) -> MathObjectType:
        return MathObjectType.Array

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