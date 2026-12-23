from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentNullException
    from aspose.words_foss.model.formatting import sectattr
    from aspose.words_foss.model.loading.editinglanguage import EditingLanguage
    from aspose.words_foss.model.sections.headerfootertype import HeaderFooterType
    from aspose.words_foss.model.sections.papersize import PaperSize
    from aspose.words_foss.model.document.revisionsview import RevisionsView
else:
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    sectattr = _lazy_import(globals(), 'sectattr', 'aspose.words_foss.model.formatting', 'sectattr')
    EditingLanguage = _lazy_import(globals(), 'EditingLanguage', 'aspose.words_foss.model.loading.editinglanguage', 'EditingLanguage')
    HeaderFooterType = _lazy_import(globals(), 'HeaderFooterType', 'aspose.words_foss.model.sections.headerfootertype', 'HeaderFooterType')
    PaperSize = _lazy_import(globals(), 'PaperSize', 'aspose.words_foss.model.sections.papersize', 'PaperSize')

if TYPE_CHECKING:
    from aspose.words_foss.model.sections.section import Section
    from aspose.words_foss.model.drawing.shape import Shape


class Section_partial_part_1:
    def add_watermark(self, shape: Shape, createHeaders: bool) -> None:
        self.add_watermark_into_header(shape, HeaderFooterType.HeaderFirst, createHeaders)
        self.add_watermark_into_header(shape, HeaderFooterType.HeaderEven, createHeaders)
        self.add_watermark_into_header(shape, HeaderFooterType.HeaderPrimary, createHeaders)

    def append_content(self, sourceSection: Section) -> None:
        self.insert_content(sourceSection, True)

    def fetch_inherited_section_attr(self, key: int) -> object:
        from aspose.words_foss.model.sections.sectpr import SectPr

        # This attribute is only applicable document-wide, get it from docpr.
        if key == sectattr.EndnoteLocation:
            return self.document.doc_pr.FootnotePr.fetch_attr(key)
        else:
            return SectPr.fetch_default_attr(key)

    def insert_content(self, sourceSection: Section, isAfter: bool) -> None:
        from aspose.words_foss.model.sections.body import Body

        if sourceSection is None:
            raise ArgumentNullException("sourceSection")

        src_body = sourceSection.body
        if src_body is None:
            return

        dst_body = self.body
        # Ensure we have a body to copy into.
        if dst_body is None:
            dst_body = self.append_child(Body(self.document))

        # This makes a copy and ensures we can insert the nodes into this document.
        src_body = self.document.import_node(src_body, True)

        ref_node = dst_body.last_paragraph if isAfter else None

        # WORDSNET-22257 Reference node should be immediate child, update if needed.
        while ref_node is not None and ref_node.parent_node is not dst_body:
            ref_node = ref_node.parent_node

        dst_body.insert_after(src_body.first_child, None, ref_node)

    def prepend_content(self, sourceSection: Section) -> None:
        self.insert_content(sourceSection, False)

    def set_paper_size_by_language(self, editingLanguage: EditingLanguage) -> None:
        if editingLanguage in (
            EditingLanguage.EnglishCanada,
            EditingLanguage.EnglishPhilippines,
            EditingLanguage.EnglishUS,
            EditingLanguage.SpanishMexico,
            EditingLanguage.SpanishCostaRica,
            EditingLanguage.SpanishColombia,
            EditingLanguage.SpanishVenezuela,
            EditingLanguage.SpanishChile,
        ):
            self.page_setup.paper_size = PaperSize.Letter
        else:
            self.page_setup.paper_size = PaperSize.A4

    @overload
    def set_section_attr(self, key: int, value: object, /) -> None: ...
    @overload
    def set_section_attr(self, key: int, value: object, revisionsView: RevisionsView, /) -> None: ...
    def set_section_attr(self, key: int, value: object, revisionsView: RevisionsView = ..., /) -> None:
        if revisionsView is ...:
            # WORDSNET-9138 We have to clear PaperCode upon setting PageWidth or PageHeight.
            if key == sectattr.PageWidth or key == sectattr.PageHeight:
                self._Section__sect_pr.remove(sectattr.PaperCode)

            if key == sectattr.EndnoteLocation:
                self.document.doc_pr.FootnotePr.set_attr(key, value)
            else:
                self._Section__sect_pr.set_attr(key, value)
        else:
            # See appropriate comment above.
            if key == sectattr.PageWidth or key == sectattr.PageHeight:
                self._Section__sect_pr.remove(sectattr.PaperCode, revisionsView)

            if key == sectattr.EndnoteLocation:
                self.document.doc_pr.FootnotePr.set_attr(key, value, revisionsView)
            else:
                self._Section__sect_pr.set_attr(key, value, revisionsView)


from inspect import getattr_static as _static

Section_partial_part_1.append_content = _api.keywords(_static(Section_partial_part_1, 'append_content'), False, [['sourceSection']])
Section_partial_part_1.prepend_content = _api.keywords(_static(Section_partial_part_1, 'prepend_content'), False, [['sourceSection']])
