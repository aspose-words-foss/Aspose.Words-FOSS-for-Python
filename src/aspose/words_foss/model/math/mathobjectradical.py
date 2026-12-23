from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.math.mathobject import MathObject
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import mathattr
    from aspose.words_foss.model.math.mathobjecttype import MathObjectType
else:
    mathattr = _lazy_import(globals(), 'mathattr', 'aspose.words_foss.model.formatting', 'mathattr')
    MathObjectType = _lazy_import(globals(), 'MathObjectType', 'aspose.words_foss.model.math.mathobjecttype', 'MathObjectType')

if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.node import Node


class MathObjectRadical(MathObject):

    def can_insert(self, node: Node) -> bool:
        if super().can_insert(node):
            return True

        if node.node_type == NodeType.OfficeMath:
            # Radical object can host arguments and also special object degree.
            return node.math_object.math_object_type == MathObjectType.Degree

        return False

    @property
    def is_hide_degree(self) -> bool:
        return self.fetch_attr(mathattr.DegreeHide)

    @is_hide_degree.setter
    def is_hide_degree(self, value: bool) -> None:
        self.set_attr(mathattr.DegreeHide, value, value)

    @property
    def math_object_type(self) -> MathObjectType:
        return MathObjectType.Radical