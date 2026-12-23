from __future__ import annotations
from aspose.words_foss.model.math.mathobject import MathObject
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.math.mathobjecttype import MathObjectType
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.math.officemath import OfficeMath
else:
    MathObjectType = _lazy_import(globals(), 'MathObjectType', 'aspose.words_foss.model.math.mathobjecttype', 'MathObjectType')


class MathObjectFunction(MathObject):
    def can_insert(self, node: Node) -> bool:
        if super().can_insert(node):
            return True

        if node.node_type == NodeType.OfficeMath:
            # Function object can host arguments and also special object FunctionName, which holds objects
            # that are associated with function name (it can be rather complex and can act as container
            # for other math objects).
            office_math: OfficeMath = node
            return office_math.math_object.math_object_type == MathObjectType.FunctionName

        return False

    @property
    def math_object_type(self) -> MathObjectType:
        return MathObjectType.Function