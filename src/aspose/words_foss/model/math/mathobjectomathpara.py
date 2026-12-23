from __future__ import annotations
from aspose.words_foss.model.math.mathobject import MathObject
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import mathattr
    from aspose.words_foss.model.math.mathobjecttype import MathObjectType
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.math.officemathjustification import OfficeMathJustification
else:
    mathattr = _lazy_import(globals(), 'mathattr', 'aspose.words_foss.model.formatting', 'mathattr')
    MathObjectType = _lazy_import(globals(), 'MathObjectType', 'aspose.words_foss.model.math.mathobjecttype', 'MathObjectType')
    OfficeMathJustification = _lazy_import(globals(), 'OfficeMathJustification', 'aspose.words_foss.model.math.officemathjustification', 'OfficeMathJustification')


class MathObjectOMathPara(MathObject):

    def can_insert(self, node: Node) -> bool:
        # OMath object is only allowed inside OMathPara
        return (node.node_type == NodeType.OfficeMath) and (
            node.math_object.math_object_type == MathObjectType.OMath)

    @property
    def justification(self) -> OfficeMathJustification:
        return OfficeMathJustification(self.fetch_attr(mathattr.Justification))

    @justification.setter
    def justification(self, value: OfficeMathJustification) -> None:
        self.set_attr(mathattr.Justification, value,
                      value != OfficeMathJustification.Default)

    @property
    def math_object_type(self) -> MathObjectType:
        return MathObjectType.OMathPara