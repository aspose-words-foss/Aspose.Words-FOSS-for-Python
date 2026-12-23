from __future__ import annotations
from aspose.words_foss.model.validation.istdvisitor import IstdVisitor
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.styles import styleindex
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.words_foss.model.document.cleanupoptions import CleanupOptions
    from aspose.words_foss.model.settings.docpr import DocPr
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.validation.duplicatestyleremover import DuplicateStyleRemover
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.validation.styleistdnormalizer import StyleIstdNormalizer
    from aspose.words_foss.model.tables.tablepr import TablePr
else:
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')
    DuplicateStyleRemover = _lazy_import(globals(), 'DuplicateStyleRemover', 'aspose.words_foss.model.validation.duplicatestyleremover', 'DuplicateStyleRemover')
    StyleIstdNormalizer = _lazy_import(globals(), 'StyleIstdNormalizer', 'aspose.words_foss.model.validation.styleistdnormalizer', 'StyleIstdNormalizer')


class DocumentCleaner(IstdVisitor):
    def __init__(self, options: CleanupOptions) -> None:
        super().__init__()
        self.__doc: DocumentBase = None
        self.__used_styles: HashSetGeneric[int] = HashSetGeneric()
        self.__used_lists: HashSetGeneric[int] = HashSetGeneric()
        self.__used_list_defs: HashSetGeneric[int] = HashSetGeneric()
        self.__options: CleanupOptions = options

    def add_built_in_styles(self) -> None:
        for i in range(self.__doc.styles.count):
            style = self.__doc.styles[i]
            if style.built_in:
                self.add_style(style.istd)

    def add_list(self, listId: int) -> None:
        self.__used_lists.add(listId)

        lst = self.__doc.lists.get_list_by_list_id(listId)

        if lst is not None:
            list_def = lst.list_def
            self.add_style(list_def.list_style_istd)
            self.__used_list_defs.add(list_def.list_def_id)

    def add_lists_referred_by_style(self) -> None:
        for i in range(self.__doc.lists.count):
            lst = self.__doc.lists[i]
            if lst.style is not None and self.__used_styles.contains(lst.style.istd):
                self.add_list(lst.list_id)

    def add_style(self, istd: int) -> None:
        if self.__used_styles.contains(istd):
            return

        style = self.__doc.styles.get_by_istd(istd, False)

        self.__used_styles.add(istd)

        if style is None:
            return

        # Add referred list if needed.
        if style.para_pr.list_id != 0:
            self.add_list(style.para_pr.list_id)

        # Add linked style if needed.
        if style.linked_istd != styleindex.Nil:
            self.add_style(style.linked_istd)

        # Recursively add all based styles.
        if style.based_on_istd != styleindex.Nil:
            self.add_style(style.based_on_istd)

    def can_remove_list(self, listId: int) -> bool:
        # WORDSNET-18579 If there is only one list and some content has reference to list (even not this one)
        # treat this list as indirectly referred and do not remove from document.
        if self.__used_lists.count > 0 and self.__doc.lists.count == 1:
            return False

        return not self.__used_lists.contains(listId)

    @staticmethod
    def execute(doc: DocumentBase, options: CleanupOptions) -> None:
        cleaner = DocumentCleaner(options)
        cleaner.execute_core(doc)

    def execute_core(self, doc: DocumentBase) -> None:
        self.__doc = doc

        # Visit all document content and collect used styles/lists.
        self.run(doc)

        if not self.__options.unused_builtin_styles:
            self.add_built_in_styles()

        self.add_lists_referred_by_style()

        if self.__options.unused_lists:
            self.remove_unused_lists()
            self.remove_unused_list_defs()

        if self.__options.unused_styles:
            self.remove_unused_styles()

        if self.__options.duplicate_style:
            DuplicateStyleRemover.execute(doc)

        if self.__options.unused_styles or self.__options.duplicate_style:
            StyleIstdNormalizer.execute(doc)

    def on_doc_pr(self, docPr: DocPr) -> None:
        style = self.__doc.styles.get_by_istd(docPr.ClickTypeParaStyleIstd, False)
        if style is not None:
            self.add_style(style.istd)
        style = self.__doc.styles.get_by_istd(docPr.DefaultTableStyleIstd, False)
        if style is not None:
            self.add_style(style.istd)

    def on_para_pr(self, paraPr: ParaPr) -> None:
        self.add_style(paraPr.istd)

        if paraPr.list_id != 0:
            self.add_list(paraPr.list_id)

    def on_row_pr(self, tablePr: TablePr) -> None:
        self.add_style(tablePr.istd)

    def on_run_pr(self, runPr: RunPr) -> None:
        self.add_style(runPr.istd)

    def remove_unused_list_defs(self) -> None:
        i = 0
        while i < len(self.__doc.lists.list_defs):
            list_def = self.__doc.lists.list_defs[i]
            if not self.__used_list_defs.contains(list_def.list_def_id):
                self.__doc.lists.list_defs.pop(i)
            else:
                i += 1

    def remove_unused_lists(self) -> None:
        i = 0
        while i < self.__doc.lists.count:
            lst = self.__doc.lists[i]
            if self.can_remove_list(lst.list_id):
                self.__doc.lists.remove_core(lst.list_id)
            else:
                i += 1

    def remove_unused_styles(self) -> None:
        i = 0
        while i < self.__doc.styles.count:
            style = self.__doc.styles[i]
            if not self.__used_styles.contains(style.istd):
                self.__doc.styles.remove_core(style)
            else:
                i += 1