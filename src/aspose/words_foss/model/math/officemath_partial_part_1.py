from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
    from dotnet.exceptions import ArgumentException
    from aspose.words_foss.model.math.mathobjecttype import MathObjectType
    from aspose.words_foss.model.math.officemathdisplaytype import OfficeMathDisplayType
    from aspose.words_foss.model.math.officemathjustification import OfficeMathJustification
else:
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    MathObjectType = _lazy_import(globals(), 'MathObjectType', 'aspose.words_foss.model.math.mathobjecttype', 'MathObjectType')
    OfficeMathDisplayType = _lazy_import(globals(), 'OfficeMathDisplayType', 'aspose.words_foss.model.math.officemathdisplaytype', 'OfficeMathDisplayType')
    OfficeMathJustification = _lazy_import(globals(), 'OfficeMathJustification', 'aspose.words_foss.model.math.officemathjustification', 'OfficeMathJustification')

if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.nodes.node import Node


class OfficeMath_partial_part_1:
    """Part 1 of OfficeMath: the members OfficeMath inherits from this mixin."""

    def all_revisable_parts_have_delete_revisions(self) -> bool:
        from aspose.words_foss.model.math.officemath import OfficeMath

        if self.is_revisable() and not self.run_pr.has_delete_revision:
            return False

        child_node = self.first_child
        while child_node is not None:
            if isinstance(child_node, OfficeMath) and not child_node.all_revisable_parts_have_delete_revisions():
                return False
            child_node = child_node.next_sibling

        return True

    def all_revisable_parts_have_insert_revisions(self) -> bool:
        from aspose.words_foss.model.math.officemath import OfficeMath

        if self.is_revisable() and not self.run_pr.has_insert_revision:
            return False

        child_node = self.first_child
        while child_node is not None:
            if isinstance(child_node, OfficeMath) and not child_node.all_revisable_parts_have_insert_revisions():
                return False
            child_node = child_node.next_sibling

        return True

    def can_insert(self, newChild: Node) -> bool:
        return self._OfficeMath__math_object.can_insert(newChild)

    @staticmethod
    def child_nodes_to_string(sb: StringBuilder, rootNode: CompositeNode, indent: str) -> None:
        from aspose.words_foss.model.nodes.compositenode import CompositeNode
        from aspose.words_foss.model.nodes.node import Node
        from aspose.words_foss.model.math.officemath import OfficeMath

        for node in rootNode:
            if isinstance(node, OfficeMath):
                sb.append_line(node.to_string_internal(indent))
            else:
                sb.append_line(indent + Node.node_type_to_string(node.node_type))
                if isinstance(node, CompositeNode):
                    OfficeMath.child_nodes_to_string(sb, node, indent + "  ")

    @property
    def display_type(self) -> OfficeMathDisplayType:
        if self.math_object.math_object_type == MathObjectType.OMathPara:
            return OfficeMathDisplayType.Display

        return OfficeMathDisplayType.Inline

    @display_type.setter
    def display_type(self, value: OfficeMathDisplayType) -> None:
        # DisplayType can be changed for top level Office Math only.
        # OMath paragraph cannot be nested inside another OMath paragraph.
        if not self.is_top_level:
            raise ArgumentException(
                "DisplayType cannot be changed for the nested Office Math. "
                "Please, check the parent node type to make sure it is top level Office Math."
            )

        from aspose.words_foss.model.math import officemathutil

        if value == OfficeMathDisplayType.Inline:
            officemathutil.OfficeMathUtil.change_to_inline(self)
        elif value == OfficeMathDisplayType.Display:
            officemathutil.OfficeMathUtil.change_to_display(self)
        # Otherwise do nothing.

    def get_id(self) -> str:
        from aspose.words_foss.model.nodes.node import Node

        sb = StringBuilder(Node.node_type_to_string(self.node_type))
        sb.append(" ")

        node = self
        while node is not None and node.parent_node is not None:
            index = 0
            n = node.parent_node.first_child
            while n is not None and n is not node:
                index += 1
                n = n.next_sibling
            sb.append_format("{0}{1}", "" if node is self else ".", index)
            node = node.parent_node

        return sb.to_string()

    def has_delete_revision(self) -> bool:
        return self.has_revisable_parts() and self.all_revisable_parts_have_delete_revisions()

    def has_insert_revision(self) -> bool:
        return self.has_revisable_parts() and self.all_revisable_parts_have_insert_revisions()

    def has_revisable_parts(self) -> bool:
        from aspose.words_foss.model.math.officemath import OfficeMath

        if self.is_revisable():
            return True

        child_node = self.first_child
        while child_node is not None:
            if isinstance(child_node, OfficeMath) and child_node.has_revisable_parts():
                return True
            child_node = child_node.next_sibling

        return False

    @property
    def is_inline(self) -> bool:
        from aspose.words_foss.model.math import officemathutil

        return officemathutil.OfficeMathUtil.is_inline(self)

    def is_revisable(self) -> bool:
        math_object_type = self.math_object_type
        return math_object_type not in (
            MathObjectType.OMathPara,
            MathObjectType.OMath,
            MathObjectType.Argument,
            MathObjectType.SubscriptPart,
            MathObjectType.SuperscriptPart,
            MathObjectType.Numerator,
            MathObjectType.Denominator,
            MathObjectType.FunctionName,
            MathObjectType.Degree,
        )

    @property
    def justification(self) -> OfficeMathJustification:
        if self.display_type == OfficeMathDisplayType.Display:
            return self.math_object.justification

        return OfficeMathJustification.Inline

    @justification.setter
    def justification(self, value: OfficeMathJustification) -> None:
        display_type = self.display_type
        if display_type == OfficeMathDisplayType.Display:
            if value == OfficeMathJustification.Inline:
                raise ArgumentException(
                    "Inline justification cannot be set to the Office Math displayed on its own line. "
                    "Please, use OfficeMath.DisplayType property to change OfficeMathDisplayType."
                )
            self.math_object.justification = value
        elif display_type == OfficeMathDisplayType.Inline:
            if value != OfficeMathJustification.Inline:
                raise ArgumentException(
                    "Justification cannot be set to the Office Math displayed inline with text. "
                    "Please, use OfficeMath.DisplayType property to change OfficeMathDisplayType."
                )
        # Otherwise do nothing.

    @property
    def math_object_type(self) -> MathObjectType:
        return self._OfficeMath__math_object.math_object_type

    @overload
    def to_string(self) -> str: ...
    @overload
    def to_string(self, saveFormat: SaveFormat, /) -> str: ...
    @overload
    def to_string(self, saveOptions: SaveOptions, /) -> str: ...
    def to_string(self, saveFormat: SaveFormat | SaveOptions = ..., /) -> str:
        from aspose.words_foss.model.nodes.node import Node

        if saveFormat is not ...:
            return Node.to_string(self, saveFormat)
        return f"{Node.to_string(self)} [{self.math_object_type.name}]"

    def to_string_internal(self, indent: str) -> str:
        sb = StringBuilder()
        sb.append_line(indent + "MathObject:" + self._OfficeMath__math_object.math_object_type.name)
        self.child_nodes_to_string(sb, self, indent + "  ")
        return sb.to_string()


from inspect import getattr_static as _static

OfficeMath_partial_part_1.to_string = _api.keywords(_static(OfficeMath_partial_part_1, 'to_string'), False, [[], ['saveFormat'], ['saveOptions']])
