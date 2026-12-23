from __future__ import annotations
from aspose.words_foss.model.validation.istdvisitor import IstdVisitor
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.styles import styleindex
    from aspose.words_foss.model.formatting import tableattr
    from aspose.foundation.collections.auto.inttointdictionary import IntToIntDictionary
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.settings.docpr import DocPr
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.styles.stylecollection import StyleCollection
    from aspose.words_foss.model.tables.tablepr import TablePr
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    tableattr = _lazy_import(globals(), 'tableattr', 'aspose.words_foss.model.formatting', 'tableattr')
    IntToIntDictionary = _lazy_import(globals(), 'IntToIntDictionary', 'aspose.foundation.collections.auto.inttointdictionary', 'IntToIntDictionary')
    StyleCollection = _lazy_import(globals(), 'StyleCollection', 'aspose.words_foss.model.styles.stylecollection', 'StyleCollection')


class StyleIstdNormalizer(IstdVisitor):
    def __init__(self) -> None:
        super().__init__()
        self.__document: DocumentBase = None
        self.__istd_map: IntToIntDictionary = IntToIntDictionary()
        self.__next_istd: int = StyleCollection.MaxFixedIstd + 1

    @staticmethod
    def execute(document: DocumentBase) -> None:
        normalizer = StyleIstdNormalizer()
        normalizer.execute_core(document)

    def execute_core(self, document: DocumentBase) -> None:
        self.__document = document

        self.generate_istd_map()

        # Visit all document content and update style Istd in node properties.
        self.run(document)

        self.update_list_style_istds()
        self.update_styles()

    def generate_istd_map(self) -> None:
        # Let's keep order of Istds, it is used on writing styles.
        styles = [None] * (self.__document.styles.max_istd + 1)
        for style in self.__document.styles:
            styles[style.istd] = style

        for style in styles:
            if style is not None and style.istd > StyleCollection.MaxFixedIstd:
                self.__istd_map[style.istd] = self.__next_istd
                self.__next_istd += 1

    def get_new_istd(self, oldIstd: int) -> int:
        # Need return a negative value for a fixed style to not set fixed style explicitly when a style property
        # returns a default value.
        if oldIstd <= StyleCollection.MaxFixedIstd:
            return oldIstd

        new_istd = self.__istd_map[oldIstd]

        # If it is an Istd that didn't exist, we need to return an Istd that does not exist too.
        if new_istd < 0:
            new_istd = self.__next_istd if oldIstd < self.__next_istd else oldIstd

        return new_istd

    def on_doc_pr(self, docPr: DocPr) -> None:
        docPr.ClickTypeParaStyleIstd = self.get_new_istd(docPr.ClickTypeParaStyleIstd)
        docPr.DefaultTableStyleIstd = self.get_new_istd(docPr.DefaultTableStyleIstd)

    def on_para_pr(self, paraPr: ParaPr) -> None:
        if paraPr.contains(paraattr.Istd):
            paraPr.istd = self.get_new_istd(paraPr.istd)

    def on_row_pr(self, tablePr: TablePr) -> None:
        if tablePr.contains(tableattr.Istd):
            tablePr.istd = self.get_new_istd(tablePr.istd)

    def on_run_pr(self, runPr: RunPr) -> None:
        if runPr.contains(fontattr.Istd):
            runPr.istd = self.get_new_istd(runPr.istd)

    def update_list_style_istds(self) -> None:
        for list_def in self.__document.lists.list_defs:
            list_def.list_style_istd = self.get_new_istd(list_def.list_style_istd)

            for level in list_def.levels:
                # If a level is not used, its style is removed by document cleaner: need update it, otherwise it
                # may become referred to another style after normalization.
                level.para_style_istd = (
                    self.get_new_istd(level.para_style_istd)
                    if self.__document.styles.get_by_istd(level.para_style_istd, False) is not None
                    else styleindex.Nil
                )

    def update_styles(self) -> None:
        for style in self.__document.styles:
            # Need to get all depending style Istd before assigning style Istd, since depending style Istds may
            # be reset on the assignment.
            linked_style_new_istd = self.get_new_istd(style.linked_istd)
            base_style_new_istd = self.get_new_istd(style.based_on_istd)
            # Next style may be not preserved during document cleanup: need to reset it, otherwise it may become to
            # refer another style after normalization.
            next_style_istd = (
                self.get_new_istd(style.next_istd)
                if self.__document.styles.get_by_istd(style.next_istd, False) is not None
                else styleindex.Nil
            )

            if style.istd > StyleCollection.MaxFixedIstd:
                style.set_istd(self.get_new_istd(style.istd), False)

            style.linked_istd = linked_style_new_istd
            style.based_on_istd = base_style_new_istd
            style.next_istd = next_style_istd

        self.__document.styles.update_istd_map()