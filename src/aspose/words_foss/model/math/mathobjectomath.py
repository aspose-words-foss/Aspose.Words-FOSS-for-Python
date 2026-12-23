from __future__ import annotations
from aspose.words_foss.model.math.mathobject import MathObject
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.math.mathobjecttype import MathObjectType
else:
    MathObjectType = _lazy_import(globals(), 'MathObjectType', 'aspose.words_foss.model.math.mathobjecttype', 'MathObjectType')


class MathObjectOMath(MathObject):
    @property
    def can_be_argument(self) -> bool:
        # MS-OI29500, 22.1.2.77.(b) Word fails to open a file with an oMath element inside
        # a math object argument or inside another oMath element.
        return False

    @property
    def math_object_type(self) -> MathObjectType:
        return MathObjectType.OMath

    @property
    def needs_math_object_argument_wrapper(self) -> bool:
        return False