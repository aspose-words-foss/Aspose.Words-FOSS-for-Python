from __future__ import annotations
from aspose.words_foss.model.math.mathobject import MathObject
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import mathattr
    from aspose.words_foss.model.math.mathobjecttype import MathObjectType
    from aspose.words_foss.model.math.mathposition import MathPosition
else:
    mathattr = _lazy_import(globals(), 'mathattr', 'aspose.words_foss.model.formatting', 'mathattr')
    MathObjectType = _lazy_import(globals(), 'MathObjectType', 'aspose.words_foss.model.math.mathobjecttype', 'MathObjectType')
    MathPosition = _lazy_import(globals(), 'MathPosition', 'aspose.words_foss.model.math.mathposition', 'MathPosition')


class MathObjectBar(MathObject):
    @property
    def math_object_type(self) -> MathObjectType:
        return MathObjectType.Bar

    @property
    def position(self) -> MathPosition:
        return MathPosition(self.fetch_attr(mathattr.Position))

    @position.setter
    def position(self, value: MathPosition) -> None:
        self.set_attr(mathattr.Position, value, value != MathPosition.Default)