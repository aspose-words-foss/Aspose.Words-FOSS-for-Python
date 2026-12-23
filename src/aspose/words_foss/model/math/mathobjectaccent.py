from __future__ import annotations
from aspose.words_foss.model.formatting.mathattr import AccentCharacter
from aspose.words_foss.model.math.mathobject import MathObject
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.math.mathobjecttype import MathObjectType
else:
    MathObjectType = _lazy_import(globals(), 'MathObjectType', 'aspose.words_foss.model.math.mathobjecttype', 'MathObjectType')


class MathObjectAccent(MathObject):
    DefaultCharacter: str = '\u0302'

    @property
    def character(self) -> str:
        return self.fetch_attr(AccentCharacter)

    @character.setter
    def character(self, value: str) -> None:
        validated_value = MathObjectAccent.validate_character(value)
        self.set_attr(AccentCharacter, validated_value, validated_value != MathObjectAccent.DefaultCharacter)

    @staticmethod
    def is_additional_valid_accent(value: str) -> bool:
        return (
            ('\u2190' <= value <= '\u21FF') or  # WORDSNET-21728
            ('\u2300' <= value <= '\u23FF')     # WORDSNET-16200
        )

    @staticmethod
    def is_valid_accent(value: str) -> bool:
        return (
            ('\u0300' <= value <= '\u036F') or
            ('\u20D0' <= value <= '\u20EF') or MathObjectAccent.is_additional_valid_accent(value)
        )

    @property
    def math_object_type(self) -> MathObjectType:
        return MathObjectType.Accent

    @staticmethod
    def validate_character(value: str) -> str:
        if value < '\u0300':
            return '\u0300'

        # Char is located between two valid ranges, so see which boundary is closer and use this boundary
        # instead. U+121F is the middle of the (U+036F to U+20D0) interval.
        if '\u036F' < value < '\u20D0':
            return '\u036F' if value < '\u121F' else '\u20D0'

        if value > '\u20EF' and not MathObjectAccent.is_additional_valid_accent(value):
            return '\u20EF'
        return value