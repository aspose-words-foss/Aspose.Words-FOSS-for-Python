from __future__ import annotations

import typing

from aspose.words_foss.model.sections.body import Body
from aspose.words_foss.model.document.idocumentreader import IDocumentReader
from aspose.words_foss.model.document.loadformat import LoadFormat
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.model.sections.headerfooter import HeaderFooter
    from aspose.words_foss.model.document.htmlinsertoptions import HtmlInsertOptions
    from aspose.words_foss.rw.html.reader.htmlreader import HtmlReader
    from aspose.words_foss.model.loading.htmlreadersettings import HtmlReaderSettings
    from aspose.words_foss.rw.htmlcommon.htmlresourceloader import HtmlResourceLoader
    from aspose.words_foss.model.sections.sectpr import SectPr
    from aspose.words_foss.model.document.suspendedrevisiontypes import SuspendedRevisionTypes
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    HtmlInsertOptions = _lazy_import(globals(), 'HtmlInsertOptions', 'aspose.words_foss.model.document.htmlinsertoptions', 'HtmlInsertOptions')
    HtmlReader = _lazy_import(globals(), 'HtmlReader', 'aspose.words_foss.rw.html.reader.htmlreader', 'HtmlReader')
    HtmlReaderSettings = _lazy_import(globals(), 'HtmlReaderSettings', 'aspose.words_foss.model.loading.htmlreadersettings', 'HtmlReaderSettings')
    HtmlResourceLoader = _lazy_import(globals(), 'HtmlResourceLoader', 'aspose.words_foss.rw.htmlcommon.htmlresourceloader', 'HtmlResourceLoader')
    SuspendedRevisionTypes = _lazy_import(globals(), 'SuspendedRevisionTypes', 'aspose.words_foss.model.document.suspendedrevisiontypes', 'SuspendedRevisionTypes')


class HtmlDocumentInserter(IDocumentReader):
    class SectionFormatting:
        def __init__(self) -> None:
            self.SectPr: SectPr = None
            self.HeadersFooters: list[HeaderFooter] = None

    def __init__(self, html: str, insertOptions: HtmlInsertOptions, documentBuilder: DocumentBuilder, bookmarkNames: HashSetGeneric[str]) -> None:
        self.__insert_options: HtmlInsertOptions = insertOptions
        self.__html: str = html
        self.__document_builder: DocumentBuilder = documentBuilder
        self.__bookmark_names: HashSetGeneric[str] = bookmarkNames

    def decrypt(self) -> typing.IO[bytes]:
        return None

    @property
    def is_encrypted(self) -> bool:
        return False

    def read(self) -> None:
        doc = self.__document_builder.document
        resource_loader = HtmlResourceLoader(doc.resource_loading_callback, doc.warning_callback)
        reader_settings = HtmlReaderSettings()
        reader_settings.UseHtmlBlocks = (self.__insert_options & HtmlInsertOptions.PreserveBlocks) != 0
        reader = HtmlReader(reader_settings, LoadFormat.Html, resource_loader, self.__bookmark_names)

        # WORDSNET-25722 Section formatting of the last section imported from HTML must only be applied
        # if all of the following conditions are true:
        #  - HTML is inserted into the last section of the document;
        #  - the target section is empty;
        #  - the target section has no headers or footers.
        # Otherwise, the last section imported from HTML must have the same formatting as the target section.
        section_formatting = self.save_target_section_formatting()

        reader.read(self.__html, self.__document_builder, self.__insert_options, self.__bookmark_names is None)

        self.restore_target_section_formatting(section_formatting)

    def restore_target_section_formatting(self, savedSectionFormatting: HtmlDocumentInserter.SectionFormatting) -> None:
        if savedSectionFormatting is None:
            return

        section = self.__document_builder.current_section
        if section is None:
            return

        # WORDSNET-27848 The section's headers and footers are removed to be replaced with headers and footers that
        # we had stored before inserting HTML. Since these are just technical details of how section's headers and
        # footers are preserved, we don't want these operations to be tracked.
        self.__document_builder.document.suspend_track_revisions(SuspendedRevisionTypes.All)
        try:
            section.sect_pr = savedSectionFormatting.SectPr

            section.headers_footers.clear()
            for header_footer in savedSectionFormatting.HeadersFooters:
                section.headers_footers.add(header_footer)
        finally:
            self.__document_builder.document.resume_track_revisions(SuspendedRevisionTypes.All)

    def save_target_section_formatting(self) -> HtmlDocumentInserter.SectionFormatting:
        # If we're inserting into the main story of the last empty section, the last section imported from HTML can
        # be formatted using section formatting specified in HTML. There is no need to preserve target section's
        # formatting. This case also covers the scenario where HTML is inserted into a newly created empty document.
        # In this case, all sections imported from HTML will be formatted as specified in the HTML document.
        if self.target_section_is_last_and_empty():
            return None

        section = self.__document_builder.current_section

        section_formatting = HtmlDocumentInserter.SectionFormatting()
        section_formatting.SectPr = attrcollectionextension.clone(section.sect_pr)

        headers_footers: list[HeaderFooter] = []
        for header_footer in section.headers_footers:
            if not header_footer.is_linked_to_previous:
                headers_footers.append(header_footer)
        section_formatting.HeadersFooters = headers_footers

        # WORDSNET-27848 We're removing the section's headers and footers temporarily and will put them back after
        # HTML is inserted. Since these are just technical details of how section's headers and footers are
        # preserved, we don't want this removal to be tracked.
        self.__document_builder.document.suspend_track_revisions(SuspendedRevisionTypes.All)
        try:
            # Remove current section's headers and footers so that headers and footers from HTML can be loaded
            # instead. Original headers and footers will be restored by the calling code after HTML is inserted.
            section.headers_footers.clear()
        finally:
            self.__document_builder.document.resume_track_revisions(SuspendedRevisionTypes.All)

        return section_formatting

    def target_section_is_last_and_empty(self) -> bool:
        # This also covers the scenario where HTML is being inserted into a header/footer story. In that scenario
        # we don't do anything to current section's properties. If there is no valid target section, we cannot
        # preserve its formatting.
        body = self.__document_builder.current_story
        if not isinstance(body, Body):
            return True

        section = body.parent_section
        if section is None:
            return True

        if not section.is_last_section:
            return False

        for header_footer in section.headers_footers:
            if not header_footer.is_linked_to_previous:
                return False

        return body.is_section_break