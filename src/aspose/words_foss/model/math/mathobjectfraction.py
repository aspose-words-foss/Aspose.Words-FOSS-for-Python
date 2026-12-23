from __future__ import annotations
from aspose.words_foss.model.math.mathobject import MathObject
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import mathattr
    from aspose.words_foss.model.math.mathfractiontype import MathFractionType
    from aspose.words_foss.model.math.mathobjecttype import MathObjectType
    from aspose.words_foss.model.nodes.node import Node
else:
    mathattr = _lazy_import(globals(), 'mathattr', 'aspose.words_foss.model.formatting', 'mathattr')
    MathFractionType = _lazy_import(globals(), 'MathFractionType', 'aspose.words_foss.model.math.mathfractiontype', 'MathFractionType')
    MathObjectType = _lazy_import(globals(), 'MathObjectType', 'aspose.words_foss.model.math.mathobjecttype', 'MathObjectType')


class MathObjectFraction(MathObject):
    def can_insert(self, node: Node) -> bool:
        if node.node_type == NodeType.OfficeMath:
            math_object = node.math_object
            return (math_object.math_object_type == MathObjectType.Numerator) or (math_object.math_object_type == MathObjectType.Denominator)

        return False

    @property
    def fraction_type(self) -> MathFractionType:
        return MathFractionType(self.fetch_attr(mathattr.FractionType))

    @fraction_type.setter
    def fraction_type(self, value: MathFractionType) -> None:
        self.set_attr(mathattr.FractionType, value, value != MathFractionType.Default)

    @property
    def math_object_type(self) -> MathObjectType:
        return MathObjectType.Fraction