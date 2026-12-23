from __future__ import annotations
from aspose.words_foss.model.math.mathobject import MathObject
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import mathattr
    from aspose.words_foss.model.math.mathobjecttype import MathObjectType
    from aspose.words_foss.model.nodes.node import Node
else:
    mathattr = _lazy_import(globals(), 'mathattr', 'aspose.words_foss.model.formatting', 'mathattr')
    MathObjectType = _lazy_import(globals(), 'MathObjectType', 'aspose.words_foss.model.math.mathobjecttype', 'MathObjectType')


class MathObjectSubSuperscript(MathObject):
    def can_insert(self, node: Node) -> bool:
        if super().can_insert(node):
            return True

        if node.node_type == NodeType.OfficeMath:
            # This object can host arguments and also special objects subscript part and
            # superscript part.
            object_type = node.math_object.math_object_type
            return (object_type == MathObjectType.SubscriptPart) or (object_type == MathObjectType.SuperscriptPart)

        return False

    @property
    def is_align_scripts(self) -> bool:
        return bool(self.fetch_attr(mathattr.IsAlignScripts))

    @is_align_scripts.setter
    def is_align_scripts(self, value: bool) -> None:
        self.set_attr(mathattr.IsAlignScripts, value, value)

    @property
    def math_object_type(self) -> MathObjectType:
        return MathObjectType.SubSuperscript