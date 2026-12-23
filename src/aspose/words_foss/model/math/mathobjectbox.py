from __future__ import annotations
from aspose.words_foss.model.math.mathobject import MathObject
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import mathattr
    from aspose.words_foss.model.math.mathlinebreak import MathLineBreak
    from aspose.words_foss.model.math.mathobjecttype import MathObjectType
else:
    mathattr = _lazy_import(globals(), 'mathattr', 'aspose.words_foss.model.formatting', 'mathattr')
    MathObjectType = _lazy_import(globals(), 'MathObjectType', 'aspose.words_foss.model.math.mathobjecttype', 'MathObjectType')


class MathObjectBox(MathObject):

    @property
    def is_alignment_point(self) -> bool:
        return bool(self.fetch_attr(mathattr.IsAlignmentPoint))

    @is_alignment_point.setter
    def is_alignment_point(self, value: bool) -> None:
        self.set_attr(mathattr.IsAlignmentPoint, value, value)

    @property
    def is_differential(self) -> bool:
        return bool(self.fetch_attr(mathattr.IsDifferential))

    @is_differential.setter
    def is_differential(self, value: bool) -> None:
        self.set_attr(mathattr.IsDifferential, value, value)

    @property
    def is_operator_emulation(self) -> bool:
        return bool(self.fetch_attr(mathattr.IsOpEmu))

    @is_operator_emulation.setter
    def is_operator_emulation(self, value: bool) -> None:
        self.set_attr(mathattr.IsOpEmu, value, value)
        if not value:
            self.set_attr(mathattr.IsAlignmentPoint, False, False)

    @property
    def is_unbreakable(self) -> bool:
        return bool(self.fetch_attr(mathattr.NoBreaks))

    @is_unbreakable.setter
    def is_unbreakable(self, value: bool) -> None:
        self.set_attr(mathattr.NoBreaks, value, value)

    @property
    def line_break(self) -> MathLineBreak:
        return self.fetch_attr(mathattr.LineBreak)

    @line_break.setter
    def line_break(self, value: MathLineBreak) -> None:
        self.set_attr(mathattr.LineBreak, value, value is not None)

    @property
    def math_object_type(self) -> MathObjectType:
        return MathObjectType.Box