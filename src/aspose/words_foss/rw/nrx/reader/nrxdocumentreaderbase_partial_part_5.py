from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.sections.section import Section
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.sections.headerfooter import HeaderFooter
    from aspose.words_foss.model.lists.listdef import ListDef
    from aspose.words_foss.model.lists.listtype import ListType
else:
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    ListDef = _lazy_import(globals(), 'ListDef', 'aspose.words_foss.model.lists.listdef', 'ListDef')
    ListType = _lazy_import(globals(), 'ListType', 'aspose.words_foss.model.lists.listtype', 'ListType')

if TYPE_CHECKING:
    from aspose.words_foss.model.lists.list import List


class NrxDocumentReaderBase_partial_part_5:
    def add_predefined_list(self, listId: int) -> None:
        from aspose.words_foss.model.lists.list import List
        from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase

        list = List(self.document, listId)

        # All missed lists refers to one predefined list definition. Build it at first time.
        if self._NrxDocumentReaderBase__missed_lists_list_def is None:
            list_def_id = self.document.lists.get_next_available_list_def_id()
            self._NrxDocumentReaderBase__missed_lists_list_def = ListDef(
                self.document, list_def_id, ListType.HybridMultiLevel, list_def_id)
            self.document.lists.add_list_def(self._NrxDocumentReaderBase__missed_lists_list_def)

            missed_list_def = self._NrxDocumentReaderBase__missed_lists_list_def
            NrxDocumentReaderBase.setup_level(missed_list_def.levels[0], "\x00.", 36, 720, -720)
            NrxDocumentReaderBase.setup_level(missed_list_def.levels[1], "\x01.", 72, 1440, -720)
            NrxDocumentReaderBase.setup_level(missed_list_def.levels[2], "\x02.", 108, 2160, -720)
            NrxDocumentReaderBase.setup_level(missed_list_def.levels[3], "\x03.", 144, 2880, -720)
            NrxDocumentReaderBase.setup_level(missed_list_def.levels[4], "\x04.", 180, 3600, -720)
            NrxDocumentReaderBase.setup_level(missed_list_def.levels[5], "\x05.", 216, 4320, -720)
            NrxDocumentReaderBase.setup_level(missed_list_def.levels[6], "\x06.", 252, 5040, -720)
            NrxDocumentReaderBase.setup_level(missed_list_def.levels[7], "\x07.", 288, 5760, -720)
            NrxDocumentReaderBase.setup_level(missed_list_def.levels[8], "\x08.", 324, 6480, -720)
        else:
            # MS Word restarts each next list from '1' with list levels overrides.
            self.setup_list_overrides(list)

        list.list_def_id = self._NrxDocumentReaderBase__missed_lists_list_def.list_def_id
        self.document.lists.add_list(list)

    def ensure_used_lists_exist(self) -> None:
        i = 0
        while i < len(self.UsedListIds):
            list_id = self.UsedListIds[i]

            if self.document.lists.get_list_by_list_id(list_id) is None:
                self.add_predefined_list(list_id)
            i += 1

    def insert_header_footer(self, section: Section, headerFooter: HeaderFooter) -> None:
        # andrnosk: WORDSNET-5307 There are several header/footer of the same type,
        # we need to concatenate them like MS Word does.
        if section.headers_footers[headerFooter.header_footer_type] is None:
            # Insert the new header footer only if the section does not have a header footer of the same type already.
            self.insert_child_before(section, headerFooter, section.body)
        else:
            # Get existing HeaderFooter of the same type.
            existing_header_footer = section.headers_footers[headerFooter.header_footer_type]

            # Add empty paragraph like MS Word does.
            paragraph = Paragraph(existing_header_footer.document)
            paragraph.para_pr[paraattr.Istd] = (
                section.document.styles.get_by_sti(StyleIdentifier.Normal, True).istd)

            # WORDSNET-24181 Insert empty paragraph before a first child (not a paragraph due to it may be null).
            existing_header_footer.insert_before(paragraph, existing_header_footer.first_child)

            # Insert nodes of current HeaderFooter, before nodes of the exiting HeaderFooter of the same type.
            while headerFooter.has_child_nodes:
                existing_header_footer.insert_before(
                    headerFooter.last_child, existing_header_footer.first_child)

    @staticmethod
    def setup_list_overrides(list: 'List') -> None:
        from aspose.words_foss.model.lists.listleveloverride import ListLevelOverride

        for i in range(9):
            level_override = ListLevelOverride(list.document, i)
            level_override.IsStartAt = True
            list.overrides.add(level_override)