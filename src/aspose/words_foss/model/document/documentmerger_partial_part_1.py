from __future__ import annotations
from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.sections.sectionstart import SectionStart
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.words_foss.model.formatting.attrboolex import AttrBoolEx
    from aspose.words_foss.model.document.docmergervisitor import DocMergerVisitor
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.footnotes.footnoteseparator import FootnoteSeparator
    from aspose.words_foss.model.footnotes.footnoteseparatortype import FootnoteSeparatorType
    from aspose.words_foss.model.sections.headerfootercollection import HeaderFooterCollection
    from aspose.words_foss.model.sections.headerfootertype import HeaderFooterType
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')
    AttrBoolEx = _lazy_import(globals(), 'AttrBoolEx', 'aspose.words_foss.model.formatting.attrboolex', 'AttrBoolEx')
    DocMergerVisitor = _lazy_import(globals(), 'DocMergerVisitor', 'aspose.words_foss.model.document.docmergervisitor', 'DocMergerVisitor')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    FootnoteSeparatorType = _lazy_import(globals(), 'FootnoteSeparatorType', 'aspose.words_foss.model.footnotes.footnoteseparatortype', 'FootnoteSeparatorType')
    HeaderFooterType = _lazy_import(globals(), 'HeaderFooterType', 'aspose.words_foss.model.sections.headerfootertype', 'HeaderFooterType')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentmerger import DocumentMerger


class DocumentMerger_partial_part_1:
    @staticmethod
    def are_equal(a: FootnoteSeparator, b: FootnoteSeparator) -> bool:
        if a is not None:
            return a.equals(b)

        return b is None

    def execute(self) -> None:
        from aspose.words_foss.model.document.documentmerger import DocumentMerger

        # WORDSNET-28311 Word always updates `NUMPAGES` field when loads a document.
        # Replace `NUMPAGES` fields with their results from the original document.
        field_filter = DocumentMerger.FieldRemoverFilter(FieldType.FieldNumPages)
        self.replace_fields_with_results(self.dst_doc, field_filter)

        # Remember last section of the original destination document.
        last_section = self.dst_doc.last_section

        # The collection of forcibly unlinked from previous Header and Footer types.
        unlinked_header_footers = None

        for src_section in self.src_doc.sections:
            imported_section = self._DocumentMerger__node_importer.import_node(
                src_section, True, self._DocumentMerger__info_collector)
            self.dst_doc.append_child(imported_section)

            # For the very first section, unlink it from a previous section and
            # reset section break to a `NewPage`.
            if src_section.is_first_section:
                unlinked_header_footers = self.unlink_from_previous(imported_section.headers_footers)
                imported_section.page_setup.section_start = SectionStart.NewPage

                # WORDSNET-25831 Preserve original page numbering.
                imported_section.page_setup.restart_page_numbering = True
            else:

                # WORDSNET-25832 Compensate Header/Footer distance for empty unlinked types.
                for i in range(imported_section.headers_footers.count - 1, -1, -1):
                    header_footer = imported_section.headers_footers[i]
                    if (header_footer.is_linked_to_previous
                            and unlinked_header_footers.contains(header_footer.header_footer_type)):
                        unlinked_header_footers.remove(header_footer.header_footer_type)
                        imported_section.headers_footers.remove_at(i)

                # WORDSNET-28445 Compensate Distance only when there is no content in headers/footers.
                if not self.has_content_in_headers(imported_section):
                    imported_section.page_setup.header_distance = 0.0

                if not self.has_content_in_footers(imported_section):
                    imported_section.page_setup.footer_distance = 0.0

            # WORDSNET-28311 Replace `NUMPAGES` fields with their results.
            self.replace_fields_with_results(imported_section, field_filter)

        # WORDSNET-26046 Replace destination footnote separator formatting with the source one
        # when the destination has no footnotes.
        dst_separator = self.dst_doc.footnote_separators[FootnoteSeparatorType.FootnoteSeparator]
        src_separator = self.src_doc.footnote_separators[FootnoteSeparatorType.FootnoteSeparator]

        # WORDSNET-28957 First check whether the source document contains FootnoteSeparator.
        try_resolve_footnotes = (src_separator is not None
                                 and self._DocumentMerger__info_collector.has_footnotes
                                 and not self.are_equal(dst_separator, src_separator))

        # WORDSNET-25885 Override `DoNotShadeFormData` when there are no form fields in destination.
        try_resolve_form_fields = (
            self._DocumentMerger__info_collector.has_form_fields
            and (self.dst_doc.doc_pr.DoNotShadeFormData != self.src_doc.doc_pr.DoNotShadeFormData))

        if try_resolve_footnotes or try_resolve_form_fields:
            # Run visitor to collect data up to original last section of the destination document.
            merger_visitor = DocMergerVisitor(last_section)
            self.dst_doc.accept(merger_visitor)

            if try_resolve_footnotes and not merger_visitor.has_footnotes:
                # WORDSNET-26604 We should import, instead of just clone a node.
                cloned_separator = self._DocumentMerger__node_importer.import_node(src_separator, True)
                cloned_separator.set_document(self.dst_doc)
                self.dst_doc.footnote_separators.add(cloned_separator)

            if try_resolve_form_fields and not merger_visitor.has_form_fields:
                self.dst_doc.doc_pr.DoNotShadeFormData = self.src_doc.doc_pr.DoNotShadeFormData

        # WORDSNET-25408 Update cloned SDTs mapped to document core properties.
        self.update_core_properties_sdts()

        # WORDSNET-25587 Added importing citations.
        self._DocumentMerger__node_importer.import_citation_sources()

    @overload
    @staticmethod
    def get_used_header_footer_types(doc: 'Document', /) -> HashSetGeneric[HeaderFooterType]: ...
    @overload
    @staticmethod
    def get_used_header_footer_types(section: 'Section', /) -> HashSetGeneric[HeaderFooterType]: ...
    @staticmethod
    def get_used_header_footer_types(doc: 'Document | Section', /) -> HashSetGeneric[HeaderFooterType]:
        from aspose.words_foss.model.sections.section import Section

        header_footer_types = HashSetGeneric()

        if isinstance(doc, Section):
            for header_footer in doc.headers_footers:
                header_footer_types.add(header_footer.header_footer_type)

            return header_footer_types

        for section in doc.sections:
            cur_section_header_footer_types = DocumentMerger_partial_part_1.get_used_header_footer_types(section)
            for cur_section_header_footer_type in cur_section_header_footer_types:
                header_footer_types.add(cur_section_header_footer_type)

        return header_footer_types

    @staticmethod
    def has_content_in_footers(section: 'Section') -> bool:
        return (DocumentMerger_partial_part_1.has_content_in_header_footer(section, HeaderFooterType.FooterFirst)
                or DocumentMerger_partial_part_1.has_content_in_header_footer(section, HeaderFooterType.FooterPrimary)
                or DocumentMerger_partial_part_1.has_content_in_header_footer(section, HeaderFooterType.FooterEven))

    @staticmethod
    def has_content_in_header_footer(section: 'Section', type: HeaderFooterType) -> bool:
        while section is not None:
            hf = section.headers_footers[type]
            section = section.previous_sibling

            if hf is None or not hf.has_child_nodes:
                continue

            if hf.count > 1:
                return True

            return (hf.first_paragraph is not None) and hf.first_paragraph.has_child_nodes

        return False

    @staticmethod
    def has_content_in_headers(section: 'Section') -> bool:
        return (DocumentMerger_partial_part_1.has_content_in_header_footer(section, HeaderFooterType.HeaderFirst)
                or DocumentMerger_partial_part_1.has_content_in_header_footer(section, HeaderFooterType.HeaderPrimary)
                or DocumentMerger_partial_part_1.has_content_in_header_footer(section, HeaderFooterType.HeaderEven))

    @staticmethod
    def has_footers(headerFooterTypes: HashSetGeneric[HeaderFooterType]) -> bool:
        for header_footer_type in headerFooterTypes:
            if (header_footer_type == HeaderFooterType.FooterEven
                    or header_footer_type == HeaderFooterType.FooterFirst
                    or header_footer_type == HeaderFooterType.FooterPrimary):
                return True

        return False

    @staticmethod
    def has_headers(headerFooterTypes: HashSetGeneric[HeaderFooterType]) -> bool:
        for header_footer_type in headerFooterTypes:
            if (header_footer_type == HeaderFooterType.HeaderEven
                    or header_footer_type == HeaderFooterType.HeaderFirst
                    or header_footer_type == HeaderFooterType.HeaderPrimary):
                return True

        return False

    @staticmethod
    def merge_documents(dstDoc: 'Document', *srcDocs: 'Document') -> None:
        from aspose.words_foss.model.document.documentmerger import DocumentMerger

        for src_doc in srcDocs:
            merger = DocumentMerger(dstDoc, src_doc)

            DocumentMerger.update_last_paragraph(dstDoc)

            # WORDSNET-26891 Apply compatibility options from the source document
            # in case of destination document is blank.
            if DocumentMerger.is_blank(dstDoc):
                dstDoc.doc_pr.CompatibilityOptions = src_doc.compatibility_options.clone()

            # WORDSNET-24985 Ensure vertically anchored to paragraph TextBox,
            # will not be inside a section break paragraph.
            DocumentMerger.ensure_no_text_box_in_last_para(dstDoc)

            merger.execute()

    @overload
    @staticmethod
    def replace_fields_with_results(doc: 'Document', filter: 'DocumentMerger.FieldRemoverFilter', /) -> None: ...
    @overload
    @staticmethod
    def replace_fields_with_results(section: 'Section', filter: 'DocumentMerger.FieldRemoverFilter', /) -> None: ...
    @staticmethod
    def replace_fields_with_results(doc: 'Document | Section', filter: 'DocumentMerger.FieldRemoverFilter', /) -> None:
        from aspose.words_foss.model.nodes.manipulation.fieldremover import FieldRemover
        from aspose.words_foss.model.sections.section import Section

        if isinstance(doc, Section):
            for header_footer in doc.headers_footers:
                node_range = NodeRange(header_footer, header_footer)
                FieldRemover.replace_fields_with_results(node_range, filter)

            return

        for section in doc.sections:
            DocumentMerger_partial_part_1.replace_fields_with_results(section, filter)

    def unlink_from_previous(self, headersFooters: HeaderFooterCollection) -> HashSetGeneric[HeaderFooterType]:
        unlinked_header_footers = HashSetGeneric()

        # Collect existing types of HeadersFooters in destination document.
        dst_header_footer_types = self.get_used_header_footer_types(self.dst_doc)

        # WORDSNET-25886 Compensate distance only when destination has header/footer and
        # merging section does not have it.
        if not headersFooters.has_headers and self.has_headers(dst_header_footer_types):
            headersFooters.parent_section.page_setup.header_distance = 0.0

        if not headersFooters.has_footers and self.has_footers(dst_header_footer_types):
            headersFooters.parent_section.page_setup.footer_distance = 0.0

        for header_footer_type in dst_header_footer_types:
            header_footer = headersFooters[header_footer_type]
            is_linked_to_previous = (header_footer is None) or header_footer.is_linked_to_previous

            # There is such HeaderFooter type in destination document,
            # so unlink this type from previous forcibly.
            if is_linked_to_previous:
                headersFooters.link_to_previous(header_footer_type, False)
                unlinked_header_footers.add(header_footer_type)

                header_footer = headersFooters[header_footer_type]
                # As we unlinked HeaderFooter, there must be at least one paragraph.

                # Compensate by hiding the paragraph.
                header_footer.first_paragraph.paragraph_break_run_pr[fontattr.Size] = 0
                header_footer.first_paragraph.paragraph_break_run_pr[fontattr.Hidden] = AttrBoolEx.True_

        return unlinked_header_footers