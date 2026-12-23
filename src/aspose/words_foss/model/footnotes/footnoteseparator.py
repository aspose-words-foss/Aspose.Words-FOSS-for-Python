from __future__ import annotations
from aspose.words_foss.model.formatting import fontattr
from aspose.words_foss.model.formatting import paraattr
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.sections.story import Story
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.text import linespacing
    from aspose.words_foss.model.text import linespacingrule
    from aspose.words_foss.model.text import paragraph as paragraph_mod
    from aspose.words_foss.model.text import parapr
    from aspose.words_foss.model.formatting import revisionattr
    from aspose.words_foss.model.document import wordutil
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from aspose.words_foss.model.footnotes.footnoteseparatortype import FootnoteSeparatorType
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    linespacing = _lazy_import(globals(), 'linespacing', 'aspose.words_foss.model.text', 'linespacing')
    linespacingrule = _lazy_import(globals(), 'linespacingrule', 'aspose.words_foss.model.text', 'linespacingrule')
    paragraph_mod = _lazy_import(globals(), 'paragraph_mod', 'aspose.words_foss.model.text', 'paragraph')
    parapr = _lazy_import(globals(), 'parapr', 'aspose.words_foss.model.text', 'parapr')
    revisionattr = _lazy_import(globals(), 'revisionattr', 'aspose.words_foss.model.formatting', 'revisionattr')
    wordutil = _lazy_import(globals(), 'wordutil', 'aspose.words_foss.model.document', 'wordutil')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')


class FootnoteSeparator(Story):
    __para_pr_ignorable_keys: list[int] = [1580, 1610, 1620, 1630, 1640]
    __run_pr_ignorable_keys: list[int] = [
        fontattr.RsidRPr,
        fontattr.RsidR,
        paraattr.RsidP,
    ]

    def __init__(self, doc: DocumentBase, separatorType: FootnoteSeparatorType) -> None:
        super().__init__(doc, wordutil.footnote_separator_type_to_story_type(separatorType))
        self.__separator_type = separatorType

    def accept(self, visitor: DocumentVisitor) -> bool:
        return self.accept_children(visitor)

    def accept_end(self, visitor: DocumentVisitor) -> VisitorAction:
        return VisitorAction.Continue

    def accept_start(self, visitor: DocumentVisitor) -> VisitorAction:
        return VisitorAction.Continue

    def can_insert(self, newChild: Node) -> bool:
        return True

    def equals(self, other: "FootnoteSeparator") -> bool:
        if other is None or not isinstance(other, FootnoteSeparator):
            return False

        if self.separator_type != other.separator_type:
            return False

        paragraphs = self.get_child_nodes(NodeType.Paragraph, False)
        other_paragraphs = other.get_child_nodes(NodeType.Paragraph, False)

        if paragraphs.count != other_paragraphs.count:
            return False

        for i in range(paragraphs.count):
            paragraph = paragraphs[i]
            other_paragraph = other_paragraphs[i]

            if not paragraph.para_pr.equals(other_paragraph.para_pr, self.__para_pr_ignorable_keys):
                return False

            if not paragraph.paragraph_break_run_pr.equals(
                other_paragraph.paragraph_break_run_pr, self.__run_pr_ignorable_keys
            ):
                return False

        return True

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    # C# keeps the base GetHashCode; defining __eq__ alone would make the type unhashable.
    __hash__ = Story.__hash__

    @property
    def is_default(self) -> bool:
        # Default footnote/endnote separator seems to be single paragraph.
        children = self.get_child_nodes(NodeType.Any, False)
        if children.count > 1:
            return False

        para = children[0]
        if not isinstance(para, paragraph_mod.Paragraph):
            return False

        para_pr = attrcollectionextension.clone(para.para_pr)
        # WORDSNET-24128 Use final formatting.
        para_pr.accept_format_revision()

        # Remove inherited attributes.
        i = 0
        while i < para_pr.count:
            key = para_pr.get_key(i)

            # WORDSNET-29083 Ignore number revision attr since it cannot be inherited and not accepted above.
            if key == revisionattr.NumberRevision:
                i += 1
                continue

            inherited_value = para.fetch_inherited_para_attr(key)
            this_value = para_pr[key]

            if this_value == inherited_value:
                para_pr.remove_at(i)
            else:
                i += 1

        test_pr = parapr.ParaPr()
        test_pr.set_attr(paraattr.Istd, 0)
        test_pr.set_attr(paraattr.SpaceAfter, 0)
        test_pr.set_attr(
            paraattr.LineSpacing,
            linespacing.LineSpacing(240, linespacingrule.LineSpacingRule.Multiple),
        )

        # Ignore system and rsid attributes.
        para_pr.remove_equals(test_pr)
        para_pr.remove(paraattr.RsidP)
        para_pr.remove(paraattr.Sys_Alignment97)
        para_pr.remove(paraattr.Sys_LeftIndent97)
        para_pr.remove(paraattr.Sys_RightIndent97)

        if para_pr.count > 0:
            return False

        return True

    @property
    def node_type(self) -> NodeType:
        return NodeType.System

    @property
    def separator_type(self) -> FootnoteSeparatorType:
        return self.__separator_type


from inspect import getattr_static as _static

FootnoteSeparator.__init__ = _api.keywords(_static(FootnoteSeparator, '__init__'), False, [['doc', 'separatorType']])
