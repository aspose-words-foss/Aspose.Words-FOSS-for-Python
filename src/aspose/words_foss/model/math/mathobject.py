from __future__ import annotations
from abc import abstractmethod

from aspose.words_foss.model.formatting.attrcollection import AttrCollection
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import mathattr
    from aspose.words_foss.model.markup.markuplevel import MarkupLevel
    from aspose.words_foss.model.math.mathbasejustification import MathBaseJustification
    from aspose.words_foss.model.math.mathdelimitershape import MathDelimiterShape
    from aspose.words_foss.model.math.mathfractiontype import MathFractionType
    from aspose.words_foss.model.math.mathlimitlocation import MathLimitLocation
    from aspose.words_foss.model.math.mathobjecttype import MathObjectType
    from aspose.words_foss.model.math.mathposition import MathPosition
    from aspose.words_foss.model.math.mathspacingrule import MathSpacingRule
    from aspose.words_foss.model.math.mathverticaljustification import MathVerticalJustification
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.math.officemathjustification import OfficeMathJustification
else:
    mathattr = _lazy_import(globals(), 'mathattr', 'aspose.words_foss.model.formatting', 'mathattr')
    MarkupLevel = _lazy_import(globals(), 'MarkupLevel', 'aspose.words_foss.model.markup.markuplevel', 'MarkupLevel')
    MathBaseJustification = _lazy_import(globals(), 'MathBaseJustification', 'aspose.words_foss.model.math.mathbasejustification', 'MathBaseJustification')
    MathDelimiterShape = _lazy_import(globals(), 'MathDelimiterShape', 'aspose.words_foss.model.math.mathdelimitershape', 'MathDelimiterShape')
    MathFractionType = _lazy_import(globals(), 'MathFractionType', 'aspose.words_foss.model.math.mathfractiontype', 'MathFractionType')
    MathLimitLocation = _lazy_import(globals(), 'MathLimitLocation', 'aspose.words_foss.model.math.mathlimitlocation', 'MathLimitLocation')
    MathObjectType = _lazy_import(globals(), 'MathObjectType', 'aspose.words_foss.model.math.mathobjecttype', 'MathObjectType')
    MathPosition = _lazy_import(globals(), 'MathPosition', 'aspose.words_foss.model.math.mathposition', 'MathPosition')
    MathSpacingRule = _lazy_import(globals(), 'MathSpacingRule', 'aspose.words_foss.model.math.mathspacingrule', 'MathSpacingRule')
    MathVerticalJustification = _lazy_import(globals(), 'MathVerticalJustification', 'aspose.words_foss.model.math.mathverticaljustification', 'MathVerticalJustification')
    OfficeMathJustification = _lazy_import(globals(), 'OfficeMathJustification', 'aspose.words_foss.model.math.officemathjustification', 'OfficeMathJustification')


class MathObject(AttrCollection):
    EmptyCharacter: str = '\x00'
    __static_init_done: bool = False
    __lazy_defaults: AttrCollection = None

    @property
    def can_be_argument(self) -> bool:
        return True

    @staticmethod
    def can_be_math_argument(node: Node) -> bool:
        node_type = node.node_type
        if node_type == NodeType.OfficeMath:
            return node.math_object.can_be_argument
        if node_type in (
            NodeType.BookmarkStart,
            NodeType.BookmarkEnd,
            NodeType.EditableRangeStart,
            NodeType.EditableRangeEnd,
            NodeType.CommentRangeStart,
            NodeType.CommentRangeEnd,
            NodeType.MoveFromRangeStart,
            NodeType.MoveFromRangeEnd,
            NodeType.MoveToRangeStart,
            NodeType.MoveToRangeEnd,
            NodeType.Comment,
            NodeType.SmartTag,
            NodeType.Run,
            NodeType.FieldStart,
            NodeType.FieldSeparator,
            NodeType.FieldEnd,
            NodeType.FormField,
            NodeType.Shape,
            NodeType.GroupShape,
            NodeType.SpecialChar,
            NodeType.Footnote,
        ):
            return True
        if node_type == NodeType.StructuredDocumentTag:
            return node.level == MarkupLevel.Inline
        return False

    def can_insert(self, node: Node) -> bool:
        if self.needs_math_object_argument_wrapper:
            return (node.node_type == NodeType.OfficeMath) and (
                node.math_object.math_object_type == MathObjectType.Argument
            )
        return MathObject.can_be_math_argument(node)

    @staticmethod
    def ensure_static_init() -> None:
        if MathObject.__static_init_done:
            return
        from aspose.words_foss.model.math.mathobjectomath import MathObjectOMath
        from aspose.words_foss.model.math.mathobjectaccent import MathObjectAccent
        from aspose.words_foss.model.math.mathobjectdelimiter import MathObjectDelimiter
        from aspose.words_foss.model.math.mathobjectgroupcharacter import MathObjectGroupCharacter
        from aspose.words_foss.model.math.mathobjectnary import MathObjectNAry

        MathObject.__static_init_done = True
        MathObject.__lazy_defaults = MathObjectOMath()
        defaults = MathObject.__lazy_defaults
        defaults.add(mathattr.Justification, OfficeMathJustification.Default)
        defaults.add(mathattr.Position, MathPosition.Default)
        defaults.add(mathattr.AccentCharacter, MathObjectAccent.DefaultCharacter)
        defaults.add(mathattr.HideBottom, False)
        defaults.add(mathattr.HideTop, False)
        defaults.add(mathattr.HideLeft, False)
        defaults.add(mathattr.HideRight, False)
        defaults.add(mathattr.StrikeBLTR, False)
        defaults.add(mathattr.StrikeH, False)
        defaults.add(mathattr.StrikeTLBR, False)
        defaults.add(mathattr.StrikeV, False)
        defaults.add(mathattr.IsOpEmu, False)
        defaults.add(mathattr.IsAlignmentPoint, False)
        defaults.add(mathattr.IsDifferential, False)
        defaults.add(mathattr.NoBreaks, True)
        defaults.add(mathattr.BeginChar, MathObjectDelimiter.DefaultBeginningCharacter)
        defaults.add(mathattr.EndChar, MathObjectDelimiter.DefaultEndingCharacter)
        defaults.add(mathattr.SeparatorChar, MathObjectDelimiter.DefaultSeparatorCharacter)
        defaults.add(mathattr.GrowOperand, False)
        defaults.add(mathattr.DelimiterShape, MathDelimiterShape.Default)
        defaults.add(mathattr.RowSpacingRule, MathSpacingRule.Default)
        defaults.add(mathattr.RowSpacing, 0)
        defaults.add(mathattr.BaseJustification, MathBaseJustification.Default)
        defaults.add(mathattr.MaxDist, False)
        defaults.add(mathattr.ObjDist, False)
        defaults.add(mathattr.GroupCharPosition, MathPosition.Default)
        defaults.add(mathattr.VerticalJustification, MathVerticalJustification.Default)
        defaults.add(mathattr.GroupChar, MathObjectGroupCharacter.DefaultCharacter)
        defaults.add(mathattr.IsShown, True)
        defaults.add(mathattr.IsTransparent, False)
        defaults.add(mathattr.IsZeroAscent, False)
        defaults.add(mathattr.IsZeroWidth, False)
        defaults.add(mathattr.IsZeroDescent, False)
        defaults.add(mathattr.FractionType, MathFractionType.Default)
        defaults.add(mathattr.IsHidePlaceholders, False)
        defaults.add(mathattr.MinColumnWidth, 0)
        defaults.add(mathattr.ColumnGapRule, MathSpacingRule.Default)
        defaults.add(mathattr.ColumnGap, 0)
        defaults.add(mathattr.LimitLocation, MathLimitLocation.Undefined)
        defaults.add(mathattr.IsHideSubscript, False)
        defaults.add(mathattr.IsHideSuperscript, False)
        defaults.add(mathattr.NaryChar, MathObjectNAry.DefaultCharacter)
        defaults.add(mathattr.DegreeHide, False)
        defaults.add(mathattr.IsAlignScripts, False)

    def get_defaults(self) -> AttrCollection:
        return MathObject.g_defaults()

    @property
    @abstractmethod
    def math_object_type(self) -> MathObjectType:
        raise NotImplementedError

    @property
    def needs_math_object_argument_wrapper(self) -> bool:
        return True

    @staticmethod
    def g_defaults() -> AttrCollection:
        MathObject.ensure_static_init()
        return MathObject.__lazy_defaults