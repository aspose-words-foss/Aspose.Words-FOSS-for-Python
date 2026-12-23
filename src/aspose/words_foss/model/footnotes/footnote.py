from __future__ import annotations
from typing import overload

from aspose.words_foss.model.text.inlinestory import InlineStory
from aspose.words_foss.model.revisions.itrackablenode import ITrackableNode
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.revisions.editrevision import EditRevision
    from aspose.words_foss.model.footnotes.footnotetype import FootnoteType
    from aspose.words_foss.model.revisions.moverevision.moverevision import MoveRevision
    from aspose.words_foss.model.numbering.numberconverter import number_to_string
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.sections.storytype import StoryType
    from aspose.words_foss.model.document.visitoraction import VisitorAction
    from aspose.words_foss.model.formatting import revisionattr
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    FootnoteType = _lazy_import(globals(), 'FootnoteType', 'aspose.words_foss.model.footnotes.footnotetype', 'FootnoteType')
    number_to_string = _lazy_import(globals(), 'number_to_string', 'aspose.words_foss.model.numbering.numberconverter', 'number_to_string')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    StoryType = _lazy_import(globals(), 'StoryType', 'aspose.words_foss.model.sections.storytype', 'StoryType')
    revisionattr = _lazy_import(globals(), 'revisionattr', 'aspose.words_foss.model.formatting', 'revisionattr')


class Footnote(InlineStory, ITrackableNode):
    @overload
    def __init__(self, doc: DocumentBase, footnoteType: FootnoteType, /) -> None: ...
    @overload
    def __init__(self, doc: DocumentBase, footnoteType: FootnoteType, isAuto: bool, referenceMark: str, runPr: RunPr, /) -> None: ...
    def __init__(self, doc: DocumentBase, footnoteType: FootnoteType, isAuto: bool = ..., referenceMark: str = ..., runPr: RunPr = ..., /) -> None:
        if isAuto is ...:
            isAuto = True
            referenceMark = ""
            runPr = RunPr()
        super().__init__(doc, runPr)
        self.__index = -1
        self.__footnote_type: FootnoteType = footnoteType
        self.__is_auto: bool = isAuto
        self.__reference_mark: str = referenceMark

    def accept(self, visitor: DocumentVisitor) -> bool:
        return self.accept_core(visitor)

    def accept_end(self, visitor: DocumentVisitor) -> VisitorAction:
        return visitor.visit_footnote_end(self)

    def accept_start(self, visitor: DocumentVisitor) -> VisitorAction:
        return visitor.visit_footnote_start(self)

    @property
    def actual_reference_mark(self) -> str:
        if not self.is_auto:
            return "" if self.__reference_mark is None else self.__reference_mark

        if self.__index < 0:
            return ""  # The value is not populated yet.

        parent_section = self.get_ancestor(NodeType.Section)
        if parent_section is None:
            return ""

        from aspose.words_foss.model.document.document import Document
        document = self.document
        if not isinstance(document, Document):
            return ""

        if self.footnote_type == FootnoteType.Footnote:
            number_style = parent_section.page_setup.footnote_options.number_style
        else:
            number_style = parent_section.page_setup.endnote_options.number_style

        return number_to_string(self.__index, number_style, True)

    @property
    def delete_revision(self) -> EditRevision:
        return self.run_pr.delete_revision

    @delete_revision.setter
    def delete_revision(self, value: EditRevision) -> None:
        self.run_pr.delete_revision = value

    @property
    def footnote_type(self) -> FootnoteType:
        return self.__footnote_type

    @property
    def index(self) -> int:
        return self.__index

    @index.setter
    def index(self, value: int) -> None:
        self.__index = value

    @property
    def insert_revision(self) -> EditRevision:
        return self.run_pr.insert_revision

    @insert_revision.setter
    def insert_revision(self, value: EditRevision) -> None:
        self.run_pr.insert_revision = value

    @property
    def is_auto(self) -> bool:
        return self.__is_auto

    @is_auto.setter
    def is_auto(self, value: bool) -> None:
        self.__is_auto = value
        if not self.__is_auto:
            self.__reference_mark = ""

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
    def node_type(self) -> NodeType:
        return NodeType.Footnote

    @property
    def reference_mark(self) -> str:
        return self.__reference_mark

    @reference_mark.setter
    def reference_mark(self, value: str) -> None:
        # TODO WORDSNET-23410 A footnote with no reference mark and not auto. Valid in Word, rendered as nothing.
        self.__reference_mark = value
        self.__is_auto = not stringutil.has_chars(self.__reference_mark)

    def remove_move_revisions(self) -> None:
        self.run_pr.remove(revisionattr.MoveFromRevision)
        self.run_pr.remove(revisionattr.MoveToRevision)

    def set_footnote_type(self, type: FootnoteType) -> None:
        self.__footnote_type = type

    @property
    def story_type(self) -> StoryType:
        if self.__footnote_type == FootnoteType.Footnote:
            return StoryType.Footnotes
        if self.__footnote_type == FootnoteType.Endnote:
            return StoryType.Endnotes
        raise InvalidOperationException("Unknown footnote type.")


from inspect import getattr_static as _static

Footnote.__init__ = _api.keywords(_static(Footnote, '__init__'), False, [['doc', 'footnoteType'], ['doc', 'footnoteType', 'isAuto', 'referenceMark', 'runPr']])
