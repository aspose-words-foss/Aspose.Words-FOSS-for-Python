from __future__ import annotations
from aspose.words_foss.model.math.mathobject import MathObject
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import mathattr
    from aspose.words_foss.model.math.mathobjecttype import MathObjectType
    from aspose.words_foss.model.math.mathposition import MathPosition
    from aspose.words_foss.model.math.mathverticaljustification import MathVerticalJustification
else:
    mathattr = _lazy_import(globals(), 'mathattr', 'aspose.words_foss.model.formatting', 'mathattr')
    MathObjectType = _lazy_import(globals(), 'MathObjectType', 'aspose.words_foss.model.math.mathobjecttype', 'MathObjectType')
    MathPosition = _lazy_import(globals(), 'MathPosition', 'aspose.words_foss.model.math.mathposition', 'MathPosition')
    MathVerticalJustification = _lazy_import(globals(), 'MathVerticalJustification', 'aspose.words_foss.model.math.mathverticaljustification', 'MathVerticalJustification')


class MathObjectGroupCharacter(MathObject):
    DefaultCharacter: str = '\u23DF'

    @property
    def character(self) -> str:
        value = self.fetch_attr(mathattr.GroupChar)
        if isinstance(value, str):
            return value
        return chr(value & 0xFFFF)

    @character.setter
    def character(self, value: str) -> None:
        self.set_attr(mathattr.GroupChar, value,
                      value != MathObjectGroupCharacter.DefaultCharacter)

    @property
    def math_object_type(self) -> MathObjectType:
        return MathObjectType.GroupCharacter

    @property
    def position(self) -> MathPosition:
        return MathPosition(self.fetch_attr(mathattr.GroupCharPosition))

    @position.setter
    def position(self, value: MathPosition) -> None:
        self.set_attr(mathattr.GroupCharPosition, value,
                      value != MathPosition.Default)

    @property
    def vertical_justification(self) -> MathVerticalJustification:
        return MathVerticalJustification(
            self.fetch_attr(mathattr.VerticalJustification))

    @vertical_justification.setter
    def vertical_justification(self, value: MathVerticalJustification) -> None:
        self.set_attr(mathattr.VerticalJustification, value,
                      value != MathVerticalJustification.Default)