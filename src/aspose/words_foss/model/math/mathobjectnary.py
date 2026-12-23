from __future__ import annotations
from aspose.words_foss.model.math.mathobject import MathObject
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import mathattr
    from aspose.words_foss.model.math.mathlimitlocation import MathLimitLocation
    from aspose.words_foss.model.math.mathobjecttype import MathObjectType
    from aspose.words_foss.model.nodes.node import Node
else:
    mathattr = _lazy_import(globals(), 'mathattr', 'aspose.words_foss.model.formatting', 'mathattr')
    MathLimitLocation = _lazy_import(globals(), 'MathLimitLocation', 'aspose.words_foss.model.math.mathlimitlocation', 'MathLimitLocation')
    MathObjectType = _lazy_import(globals(), 'MathObjectType', 'aspose.words_foss.model.math.mathobjecttype', 'MathObjectType')


class MathObjectNAry(MathObject):
    DefaultCharacter: str = '\u222b'

    def can_insert(self, node: Node) -> bool:
        if MathObject.can_insert(self, node):
            return True

        if node.node_type == NodeType.OfficeMath:
            # This object can host arguments and also special objects subscript part and
            # superscript part.
            object_type = node.math_object.math_object_type
            return (object_type == MathObjectType.SubscriptPart) or (object_type == MathObjectType.SuperscriptPart)

        return False

    @property
    def character(self) -> str:
        return self.fetch_attr(mathattr.NaryChar)

    @character.setter
    def character(self, value: str) -> None:
        self.set_attr(mathattr.NaryChar, value, value != self.DefaultCharacter)

    @property
    def grow_to_match_operand(self) -> bool:
        return self.fetch_attr(mathattr.GrowOperand)

    @grow_to_match_operand.setter
    def grow_to_match_operand(self, value: bool) -> None:
        self.set_attr(mathattr.GrowOperand, value, value)

    @property
    def is_hide_subscript(self) -> bool:
        return self.fetch_attr(mathattr.IsHideSubscript)

    @is_hide_subscript.setter
    def is_hide_subscript(self, value: bool) -> None:
        self.set_attr(mathattr.IsHideSubscript, value, value)

    @property
    def is_hide_superscript(self) -> bool:
        return self.fetch_attr(mathattr.IsHideSuperscript)

    @is_hide_superscript.setter
    def is_hide_superscript(self, value: bool) -> None:
        self.set_attr(mathattr.IsHideSuperscript, value, value)

    @property
    def limit_location(self) -> MathLimitLocation:
        return MathLimitLocation(self.fetch_attr(mathattr.LimitLocation))

    @limit_location.setter
    def limit_location(self, value: MathLimitLocation) -> None:
        self.set_attr(mathattr.LimitLocation, value, value != MathLimitLocation.Undefined)

    @property
    def math_object_type(self) -> MathObjectType:
        return MathObjectType.NAry