from __future__ import annotations
from aspose.words_foss.model.math.mathobject import MathObject
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import mathattr
    from aspose.words_foss.model.math.mathdelimitershape import MathDelimiterShape
    from aspose.words_foss.model.math.mathobjecttype import MathObjectType
else:
    mathattr = _lazy_import(globals(), 'mathattr', 'aspose.words_foss.model.formatting', 'mathattr')
    MathDelimiterShape = _lazy_import(globals(), 'MathDelimiterShape', 'aspose.words_foss.model.math.mathdelimitershape', 'MathDelimiterShape')
    MathObjectType = _lazy_import(globals(), 'MathObjectType', 'aspose.words_foss.model.math.mathobjecttype', 'MathObjectType')


class MathObjectDelimiter(MathObject):
    DefaultBeginningCharacter: str = '\u0028'
    DefaultEndingCharacter: str = '\u0029'
    DefaultSeparatorCharacter: str = '\u2502'

    @property
    def beginning_character(self) -> str:
        return self.fetch_attr(mathattr.BeginChar)

    @beginning_character.setter
    def beginning_character(self, value: str) -> None:
        self.set_attr(
            mathattr.BeginChar,
            value,
            value != MathObjectDelimiter.DefaultBeginningCharacter,
        )

    @property
    def delimiter_shape(self) -> MathDelimiterShape:
        return MathDelimiterShape(self.fetch_attr(mathattr.DelimiterShape))

    @delimiter_shape.setter
    def delimiter_shape(self, value: MathDelimiterShape) -> None:
        self.set_attr(
            mathattr.DelimiterShape,
            value,
            value != MathDelimiterShape.Default,
        )

    @property
    def ending_character(self) -> str:
        return self.fetch_attr(mathattr.EndChar)

    @ending_character.setter
    def ending_character(self, value: str) -> None:
        self.set_attr(
            mathattr.EndChar,
            value,
            value != MathObjectDelimiter.DefaultEndingCharacter,
        )

    @property
    def grow_to_match_operand(self) -> bool:
        return (
            self.get_direct_attr(mathattr.GrowOperand) is None
            or bool(self.fetch_attr(mathattr.GrowOperand))
        )

    @grow_to_match_operand.setter
    def grow_to_match_operand(self, value: bool) -> None:
        self.set_attr(mathattr.GrowOperand, value, not value)

    @property
    def math_object_type(self) -> MathObjectType:
        return MathObjectType.Delimiter

    @property
    def separator_character(self) -> str:
        return self.fetch_attr(mathattr.SeparatorChar)

    @separator_character.setter
    def separator_character(self, value: str) -> None:
        self.set_attr(
            mathattr.SeparatorChar,
            value,
            value != MathObjectDelimiter.DefaultSeparatorCharacter,
        )