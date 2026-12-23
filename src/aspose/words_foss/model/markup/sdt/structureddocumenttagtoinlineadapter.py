from __future__ import annotations
from typing import overload

from aspose.words_foss.model.text.iinline import IInline
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text import inlinehelper
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.formatting.runprexpandflags import RunPrExpandFlags
else:
    inlinehelper = _lazy_import(globals(), 'inlinehelper', 'aspose.words_foss.model.text', 'inlinehelper')
    RevisionsView = _lazy_import(globals(), 'RevisionsView', 'aspose.words_foss.model.document.revisionsview', 'RevisionsView')


class StructuredDocumentTagToInlineAdapter(IInline):
    def __init__(self, sdt: StructuredDocumentTag, isStart: bool = True) -> None:
        self.__sdt: StructuredDocumentTag = sdt
        self.__is_start: bool = isStart

    def clear_run_attrs(self) -> None:
        self.run_pr.clear()

    @property
    def document_i_inline(self) -> DocumentBase:
        return self.__sdt.document

    def fetch_inherited_run_attr(self, fontAttr: int) -> object:
        return inlinehelper.fetch_inherited_attr(self, fontAttr)

    @overload
    def get_direct_run_attr(self, key: int, /) -> object: ...

    @overload
    def get_direct_run_attr(self, key: int, revisionsView: RevisionsView, /) -> object: ...

    def get_direct_run_attr(self, key: int, revisionsView: RevisionsView = ..., /) -> object:
        if revisionsView is ...:
            revisionsView = RevisionsView.Original
        return self.run_pr.get_direct_attr(key, revisionsView)

    def get_expanded_run_pr_i_inline(self, flags: RunPrExpandFlags) -> RunPr:
        return inlinehelper.get_expanded_run_pr(self, flags)

    @property
    def parent_paragraph_i_inline(self) -> Paragraph:
        parent = self.__sdt.parent_node
        return parent if isinstance(parent, Paragraph) else None

    def remove_run_attr(self, key: int) -> None:
        self.run_pr.remove(key)

    @property
    def run_pr(self) -> RunPr:
        return self.__sdt.contents_run_pr if self.__is_start else self.__sdt.end_character_run_pr

    @property
    def run_pr_i_inline(self) -> RunPr:
        return self.run_pr

    @run_pr_i_inline.setter
    def run_pr_i_inline(self, value: RunPr) -> None:
        if self.__is_start:
            self.__sdt.contents_run_pr = value
        else:
            self.__sdt.end_character_run_pr = value

    def set_run_attr(self, fontAttr: int, value: object) -> None:
        self.run_pr.set_attr(fontAttr, value)