from __future__ import annotations
from typing import overload

from aspose.words_foss.model.formatting import fontattr
from aspose.words_foss.model.text.inline import Inline
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.formatting import attrcollectionextension
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.document.suspendtrackrevisionsdocument import SuspendTrackRevisionsDocument
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    Node = _lazy_import(globals(), 'Node', 'aspose.words_foss.model.nodes.node', 'Node')
    SuspendTrackRevisionsDocument = _lazy_import(globals(), 'SuspendTrackRevisionsDocument', 'aspose.words_foss.model.document.suspendtrackrevisionsdocument', 'SuspendTrackRevisionsDocument')


def _utf16_length(text: str) -> int:
    return len(text.encode('utf-16-le', 'surrogatepass')) // 2


def _utf16_substring(text: str, start: int, length: int) -> str:
    size = _utf16_length(text)
    if start < 0 or start > size:
        raise ArgumentOutOfRangeException('startIndex')
    if length < 0 or length > size - start:
        raise ArgumentOutOfRangeException('length')
    units = text.encode('utf-16-le', 'surrogatepass')
    return units[2 * start:2 * (start + length)].decode('utf-16-le', 'surrogatepass')


class Run(Inline):
    KeysToIgnoreInComparisonOnJoinLtrRuns: list[int] = [30, 40, 50, 250, 260, 270, 340, 350]
    KeysToIgnoreInComparisonOnJoinRtlRuns: list[int] = [30, 40, 50, 60, 70, 190, 230, 235, 240, 380, 390]
    KeysToIgnoreInComparisonOnJoinAll: list[int] = [
    20, 60, 70, 110, 120, 150, 160, 170, 180, 190, 200, 210, 220, 230, 235, 240, 250, 260, 265, 268,
    270, 290, 340, 350, 380, 390, 400, 440, 450, 500,
]
    KeysToIgnoreInComparisonOnJoinIgnoreSpacing: list[int] = [
    60, 70, 110, 120, 150, 160, 170, 180, 190, 200, 210, 220, 230, 235, 240, 250, 260, 268, 270,
    290, 340, 350, 380, 390, 400, 440, 450, 500,
]
    KeysToIgnoreInComparisonOnJoinInsignificantSpacing: list[int] = [
    60, 70, 110, 120, 160, 170, 180, 200, 210, 220, 230, 235, 240, 250, 260, 268, 270, 340, 380,
    390, 400, 440, 450, 500,
]
    KeysToIgnoreInComparisonOnJoinIgnoreRedundantSpacing: list[int] = [
        fontattr.Color,
        fontattr.VerticalAlignment,
        fontattr.NoProofing,
        fontattr.UnderlineColor,
        fontattr.ThemeColor,
    ]
    KeysToIgnoreInComparisonOnJoinIgnoreRedundant: list[int] = [60, 70, 190, 230, 235, 240, 250, 260, 265, 268, 270, 340, 350, 380, 390, 400, 440]
    KeysToConsiderOnJoinIgnoreRedundantAscii: list[int] = [
        fontattr.Bold,
        fontattr.Italic,
        fontattr.Size,
        fontattr.NameAscii,
        fontattr.LocaleId,
    ]
    KeysToConsiderOnJoinIgnoreRedundantFarEast: list[int] = [
        fontattr.Bold,
        fontattr.Italic,
        fontattr.Size,
        fontattr.NameFarEast,
        fontattr.LocaleIdFarEast,
        fontattr.CharacterCategoryHint,
    ]
    KeysToConsiderOnJoinIgnoreRedundantComplexScript: list[int] = [
        fontattr.BoldBi,
        fontattr.ItalicBi,
        fontattr.NameBi,
        fontattr.LocaleIdBi,
        fontattr.SizeBi,
    ]
    KeysToConsiderOnJoinIgnoreRedundantOther: list[int] = [
        fontattr.Bold,
        fontattr.Italic,
        fontattr.Size,
        fontattr.NameOther,
        fontattr.LocaleId,
    ]

    @overload
    def __init__(self, doc: DocumentBase, /) -> None: ...
    @overload
    def __init__(self, doc: DocumentBase, text: str, /) -> None: ...
    @overload
    def __init__(self, doc: DocumentBase, text: str, runPr: 'RunPr', /) -> None: ...
    def __init__(self, doc: DocumentBase, text: str = ..., runPr: 'RunPr' = ..., /) -> None:
        if text is ...:
            text = ''
        if runPr is ...:
            from aspose.words_foss.model.text.runpr import RunPr
            runPr = RunPr()
        self.__text = None
        self.__phonetic_guide: 'PhoneticGuide' = None
        Inline.__init__(self, doc, runPr)
        if text is None:
            raise ArgumentNullException('text')
        self.__text: str = text

    def accept(self, visitor: DocumentVisitor) -> bool:
        return Node.visitor_action_to_bool(visitor.visit_run(self))

    def cut_text(self, startIndex: int, length: int, isClone: bool) -> 'Run':
        run = self.clone(False) if isClone else self
        if length == 0:
            run.text = ''
        else:
            run.text = _utf16_substring(run.text, startIndex, length)
        return run

    def get_text(self) -> str:
        return self.__text

    @property
    def is_phonetic_guide(self) -> bool:
        return self.run_pr.contains(fontattr.Ruby)

    @property
    def is_symbolic(self) -> bool:
        if len(self.__text) == 0:
            return False
        for c in self.__text:
            if ord(c) > 0xFFFF or not stringutil.is_private_use_category(c):
                return False
        return True

    @staticmethod
    def is_symbolic_character(text: str) -> bool:
        return stringutil.has_chars(text) and ord(text[0]) <= 0xFFFF and stringutil.is_private_use_category(text[0])

    @property
    def node_type(self) -> NodeType:
        return NodeType.Run

    @property
    def phonetic_guide(self) -> 'PhoneticGuide':
        from aspose.words_foss.model.text.phoneticguide import PhoneticGuide
        if self.__phonetic_guide is None:
            self.__phonetic_guide = PhoneticGuide(self)
        return self.__phonetic_guide

    def split_after(self, leftPartLength: int) -> 'Run':
        inserted_run = None
        size = _utf16_length(self.text)
        if leftPartLength > 0 and leftPartLength < size:
            inserted_run = self.parent_node.insert_after(
                Run(self.document,
                    _utf16_substring(self.text, leftPartLength, size - leftPartLength),
                    attrcollectionextension.clone(self.run_pr)),
                self)
            self.cut_text(0, leftPartLength, False)
        return inserted_run

    def split_before(self, leftPartLength: int) -> 'Run':
        inserted_run = None
        size = _utf16_length(self.text)
        if leftPartLength > 0 and leftPartLength < size:
            inserted_run = self.parent_node.insert_before(
                Run(self.document,
                    _utf16_substring(self.text, 0, leftPartLength),
                    attrcollectionextension.clone(self.run_pr)),
                self)
            self.cut_text(leftPartLength, size - leftPartLength, False)
        return inserted_run

    @property
    def text(self) -> str:
        return self.__text

    @text.setter
    def text(self, value: str) -> None:
        if value is None:
            raise ArgumentNullException('value')
        if self.__text == value:
            return
        if self.document.is_track_revisions_enabled:
            from aspose.words_foss.model.revisions import revisiontrackingutil
            edit_session = self.fetch_document_or_glossary_main().edit_session
            if self.__text != '':
                # Make copy of this run. It will be marked for deletion.
                old_text_run = Run(self.document, self.__text, attrcollectionextension.clone(self.run_pr))
                with SuspendTrackRevisionsDocument(self.document):
                    # Use ParentNode to insert it into SDT; tracking is suspended while the run is inserted.
                    self.parent_node.insert_after(old_text_run, self)
                    revisiontrackingutil.add_delete_revision(old_text_run, edit_session)
            revisiontrackingutil.add_insert_revision(self, edit_session)
        self.__text = value

    @overload
    def to_string(self) -> str: ...
    @overload
    def to_string(self, saveFormat: 'SaveFormat', /) -> str: ...
    @overload
    def to_string(self, saveOptions: 'SaveOptions', /) -> str: ...
    def to_string(self, saveFormat: 'SaveFormat | SaveOptions' = ..., /) -> str:
        if saveFormat is not ...:
            return Node.to_string(self, saveFormat)
        return f'{Node.to_string(self)} {self.text}'

    def __str__(self) -> str:
        return self.to_string()


from inspect import getattr_static as _static

Run.__init__ = _api.keywords(_static(Run, '__init__'), False, [['doc'], ['doc', 'text'], ['doc', 'text', 'runPr']])
Run.to_string = _api.keywords(_static(Run, 'to_string'), False, [[], ['saveFormat'], ['saveOptions']])
