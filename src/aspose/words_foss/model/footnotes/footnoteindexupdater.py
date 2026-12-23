from __future__ import annotations
from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.footnotes.footnote import Footnote
from aspose.words_foss.model.sections.section import Section
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.footnotes.footnotenumberingrule import FootnoteNumberingRule
    from aspose.words_foss.model.footnotes.footnotetype import FootnoteType
    from aspose.words_foss.model.footnotes.ifootnoteoptions import IFootnoteOptions
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    FootnoteNumberingRule = _lazy_import(globals(), 'FootnoteNumberingRule', 'aspose.words_foss.model.footnotes.footnotenumberingrule', 'FootnoteNumberingRule')
    FootnoteType = _lazy_import(globals(), 'FootnoteType', 'aspose.words_foss.model.footnotes.footnotetype', 'FootnoteType')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')


class FootnoteIndexUpdater(DocumentVisitor):
    def __init__(self, doc: Document) -> None:
        super().__init__()
        # FOSS
        self.__footnote_index_generator: FootnoteIndexUpdater.IndexGenerator = FootnoteIndexUpdater.IndexGenerator()
        self.__endnote_index_generator: FootnoteIndexUpdater.IndexGenerator = FootnoteIndexUpdater.IndexGenerator()

    @staticmethod
    def execute(doc: Document) -> None:
        doc.accept(FootnoteIndexUpdater(doc))

    def visit_footnote_start(self, footnote: Footnote) -> VisitorAction:
        if not footnote.is_auto:
            return VisitorAction.Continue

        if footnote.footnote_type == FootnoteType.Footnote:
            footnote.index = self.__footnote_index_generator.get_next_index(footnote)
        else:
            footnote.index = self.__endnote_index_generator.get_next_index(footnote)

        return VisitorAction.Continue

    def visit_section_start(self, section: Section) -> VisitorAction:
        self.__footnote_index_generator.options = section.page_setup.footnote_options
        self.__footnote_index_generator.reset_index_in_section()

        self.__endnote_index_generator.options = section.page_setup.endnote_options
        self.__endnote_index_generator.reset_index_in_section()

        return VisitorAction.Continue

    class IndexGenerator:
        def __init__(self) -> None:
            self.__index_in_document: int = 0
            self.__index_in_section: int = 0
            self.__index_in_page: int = 0
            self.__options = None

        def get_next_index(self, footnote: Node) -> int:
            # Looks like MS Word uses Continuous numbering rule if start number is not 1.
            rule = (self.options.restart_rule
                    if self.options.start_number == 1
                    else FootnoteNumberingRule.Continuous)

            if rule == FootnoteNumberingRule.RestartSection:
                index = self.__index_in_section
            elif rule == FootnoteNumberingRule.RestartPage:
                # FOSS
                index = self.__index_in_page
            else:
                index = self.__index_in_document

            self.__index_in_document += 1
            self.__index_in_section += 1
            self.__index_in_page += 1

            return index + self.options.start_number

        @property
        def options(self) -> IFootnoteOptions:
            return self.__options

        @options.setter
        def options(self, value: IFootnoteOptions) -> None:
            self.__options = value

        def reset_index_in_section(self) -> None:
            self.__index_in_section = 0