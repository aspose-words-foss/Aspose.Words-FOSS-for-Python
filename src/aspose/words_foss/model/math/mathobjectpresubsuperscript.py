from __future__ import annotations
from aspose.words_foss.model.math.mathobject import MathObject
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.math.mathobjecttype import MathObjectType
    from aspose.words_foss.model.nodes.node import Node
else:
    MathObjectType = _lazy_import(globals(), 'MathObjectType', 'aspose.words_foss.model.math.mathobjecttype', 'MathObjectType')


class MathObjectPreSubSuperscript(MathObject):
    def can_insert(self, node: Node) -> bool:
        if super().can_insert(node):
            return True

        if node.node_type == NodeType.OfficeMath:
            # This object can host arguments and also special objects subscript part and
            # superscript part.
            math_object_type = node.math_object.math_object_type
            return (math_object_type == MathObjectType.SubscriptPart) or (
                math_object_type == MathObjectType.SuperscriptPart
            )

        return False

    @property
    def math_object_type(self) -> MathObjectType:
        return MathObjectType.PreSubSuperscript