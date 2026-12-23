from __future__ import annotations
from typing import overload

from aspose.words_foss.model.text.iinline import IInline
from aspose.words_foss.model.revisions.itrackablenode import ITrackableNode
from aspose.words_foss.model.nodes.node import Node
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.formatting import revisionattr
    from aspose.foundation.fonts import fontutil
    from dotnet.exceptions import ArgumentNullException
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from aspose.words_foss.model.revisions.editrevision import EditRevision
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
    from aspose.words_foss.model.math.mathstyle import MathStyle
    from aspose.words_foss.model.revisions.moverevision.moverevision import MoveRevision
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.model.formatting.runprexpandflags import RunPrExpandFlags
    from aspose.words_foss.model.markup.sdt.sdttype import SdtType
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    revisionattr = _lazy_import(globals(), 'revisionattr', 'aspose.words_foss.model.formatting', 'revisionattr')
    fontutil = _lazy_import(globals(), 'fontutil', 'aspose.foundation.fonts', 'fontutil')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    MathStyle = _lazy_import(globals(), 'MathStyle', 'aspose.words_foss.model.math.mathstyle', 'MathStyle')
    RevisionsView = _lazy_import(globals(), 'RevisionsView', 'aspose.words_foss.model.document.revisionsview', 'RevisionsView')
    SdtType = _lazy_import(globals(), 'SdtType', 'aspose.words_foss.model.markup.sdt.sdttype', 'SdtType')


class Inline(Node, IInline, ITrackableNode):
    def __init__(self, doc: DocumentBase, runPr: "RunPr") -> None:
        self.__run_pr = None
        self.__font = None
        Node.__init__(self, doc)
        if runPr is None:
            raise ArgumentNullException("runPr")
        self.__run_pr = runPr

    @property
    def character_style(self) -> "Style":
        from aspose.words_foss.model.text import inlinehelper

        return inlinehelper.get_character_style(self)

    def clear_run_attrs(self) -> None:
        self.__run_pr.clear()

    @overload
    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener, /) -> Node: ...

    @overload
    def clone(self, isCloneChildren: bool, /) -> Node: ...

    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener = ..., /) -> Node:
        if cloningListener is ...:
            return Node.clone(self, isCloneChildren)
        lhs = Node.clone(self, isCloneChildren, cloningListener)
        run_pr = attrcollectionextension.clone(self.__run_pr)
        lhs.__run_pr = run_pr
        lhs.__font = None  # Don't clone this because created on demand.
        return lhs

    @property
    def delete_revision(self) -> EditRevision:
        return self.run_pr.delete_revision

    @delete_revision.setter
    def delete_revision(self, value: EditRevision) -> None:
        self.run_pr.delete_revision = value

    @property
    def document_i_inline(self) -> DocumentBase:
        return self.document

    def expand_run_pr(self, dstRunPr: "RunPr", flags: RunPrExpandFlags) -> None:
        from aspose.words_foss.model.text import inlinehelper

        inlinehelper.expand_run_pr(self, dstRunPr, flags)

    def fetch_inherited_run_attr(self, fontAttr: int) -> object:
        from aspose.words_foss.model.text import inlinehelper

        return inlinehelper.fetch_inherited_attr(self, fontAttr)

    @property
    def font(self) -> "Font":
        if self.__font is None:
            from aspose.words_foss.model.text.font import Font

            self.__font = Font(self, self.document)
        return self.__font

    @overload
    def get_direct_run_attr(self, key: int, /) -> object: ...

    @overload
    def get_direct_run_attr(self, key: int, revisionsView: RevisionsView, /) -> object: ...

    def get_direct_run_attr(self, key: int, revisionsView: RevisionsView = ..., /) -> object:
        if revisionsView is Ellipsis:
            revisionsView = RevisionsView.Original
        return self.__run_pr.get_direct_attr(key, revisionsView)

    def get_expanded_run_pr(self, flags: RunPrExpandFlags) -> "RunPr":
        from aspose.words_foss.model.text import inlinehelper

        return inlinehelper.get_expanded_run_pr(self, flags)

    def get_expanded_run_pr_i_inline(self, flags: RunPrExpandFlags) -> "RunPr":
        from aspose.words_foss.model.text import inlinehelper

        return inlinehelper.get_expanded_run_pr(self, flags)

    @property
    def insert_revision(self) -> EditRevision:
        return self.run_pr.insert_revision

    @insert_revision.setter
    def insert_revision(self, value: EditRevision) -> None:
        self.run_pr.insert_revision = value

    @property
    def is_delete_revision(self) -> bool:
        from aspose.words_foss.model.text import inlinehelper

        return inlinehelper.is_delete_revision(self)

    @property
    def is_format_revision(self) -> bool:
        from aspose.words_foss.model.text import inlinehelper

        return inlinehelper.is_format_revision(self)

    @property
    def is_hidden_or_deleted(self) -> bool:
        return self.is_delete_revision or self.font.hidden

    @property
    def is_insert_revision(self) -> bool:
        from aspose.words_foss.model.text import inlinehelper

        return inlinehelper.is_insert_revision(self)

    @property
    def is_move_from_revision(self) -> bool:
        from aspose.words_foss.model.text import inlinehelper

        return inlinehelper.is_move_from_revision(self)

    @property
    def is_move_to_revision(self) -> bool:
        from aspose.words_foss.model.text import inlinehelper

        return inlinehelper.is_move_to_revision(self)

    def is_visitor_acceptable(self, visitor: DocumentVisitor) -> bool:
        return not self.is_delete_revision or visitor.visits_deleted_nodes

    @property
    def is_write_as_symbol(self) -> bool:
        from aspose.words_foss.model.text.run import Run

        text = self.get_text()

        theme = (
            self.document.get_theme_internal()
            if self.document.node_type == NodeType.Document
            else None
        )

        font_name_other = (
            self.run_pr.complex_name_other.resolve(theme)
            if self.run_pr.complex_name_other.is_theme_font
            else self.run_pr.name_other
        )

        # WORDSNET-22241 Saving the Checkbox SDT with the symbolic font.
        parent_node = self.parent_node
        if parent_node is not None:
            from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag

            # WORDSNET-27559 Do not write character as symbol inside PlainText SDT.
            parent_tag = parent_node if isinstance(parent_node, StructuredDocumentTag) else None
            if parent_tag is not None and parent_tag.sdt_type == SdtType.PlainText:
                return False

            ancestor_parent = parent_node.parent_node
            ancestor_tag = (
                ancestor_parent if isinstance(ancestor_parent, StructuredDocumentTag) else None
            )
            if (
                ancestor_tag is not None
                and ancestor_tag.sdt_type == SdtType.Checkbox
                and fontutil.is_symbolic(font_name_other)
            ):
                return True

        # WORDSNET-17859 This character excluded from common SYM processing and should be written as symbol.
        # WORDSNET-19401 The font shouldn't be the theme font.
        if len(text) > 0 and text[0] == "\u00a0" and fontutil.is_symbolic(font_name_other):
            return True

        # WORDSNET-23237 Write SYM if font is symbolic only.
        if not Run.is_symbolic_character(text) or not fontutil.is_symbolic(font_name_other):
            return False

        if self.run_pr.contains(fontattr.CharacterCategoryHint):
            return False

        if not self.run_pr.contains(fontattr.NameOther):
            return False

        complex_ascii = self.run_pr.complex_name_ascii
        complex_other = self.run_pr.complex_name_other
        if not (
            complex_ascii is complex_other
            or (complex_ascii is not None and complex_ascii == complex_other)
        ):
            return False

        return True

    @property
    def move_from_revision(self) -> MoveRevision:
        return self.run_pr.move_from_revision

    @move_from_revision.setter
    def move_from_revision(self, value: MoveRevision) -> None:
        self.run_pr.move_from_revision = value

    @property
    def move_to_revision(self) -> MoveRevision:
        return self.run_pr.move_to_revision

    @move_to_revision.setter
    def move_to_revision(self, value: MoveRevision) -> None:
        self.run_pr.move_to_revision = value

    @property
    def parent_paragraph(self) -> "Paragraph":
        return self.get_ancestor(NodeType.Paragraph)

    @property
    def parent_paragraph_i_inline(self) -> "Paragraph":
        return self.parent_paragraph

    def remove_move_revisions(self) -> None:
        self.run_pr.remove(revisionattr.MoveFromRevision)
        self.run_pr.remove(revisionattr.MoveToRevision)

    def remove_run_attr(self, key: int) -> None:
        self.__run_pr.remove(key)

    @property
    def run_pr(self) -> "RunPr":
        return self.__run_pr

    @run_pr.setter
    def run_pr(self, value: "RunPr") -> None:
        self.__run_pr = value

    @property
    def run_pr_i_inline(self) -> "RunPr":
        return self.__run_pr

    @run_pr_i_inline.setter
    def run_pr_i_inline(self, value: "RunPr") -> None:
        self.__run_pr = value

    def set_run_attr(self, key: int, value: object) -> None:
        # WORDSNET-26171 Translate decoration attribute into MathStyle.
        if key == fontattr.Italic and self.get_ancestor(NodeType.OfficeMath) is not None:
            # AM. Actually we need more complex logic here, we should consider currently applied decoration,
            # but seems this feature is rarely used so lets start with very minimum solution.
            self.__run_pr.set_attr(
                fontattr.MathStyle,
                MathStyle.Italic if value.to_bool() else MathStyle.Plain,
            )
        else:
            self.__run_pr.set_attr(key, value)


from inspect import getattr_static as _static

Inline.__init__ = _api.keywords(_static(Inline, '__init__'), False, [['doc', 'runPr']])
Inline.clone = _api.keywords(_static(Inline, 'clone'), False, [['isCloneChildren', 'cloningListener'], ['isCloneChildren']])
