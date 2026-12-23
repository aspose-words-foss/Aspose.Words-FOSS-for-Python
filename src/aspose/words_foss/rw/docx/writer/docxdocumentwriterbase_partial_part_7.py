from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.foundation.opcpackaging.opcpackagebase import OpcPackageBase
    from aspose.foundation.opcpackaging.opcpackagepart import OpcPackagePart
    from aspose.words_foss.rw.docx.writer.docxwriter import DocxWriter
    from aspose.words_foss.model.settings.mswordversioncore import MsWordVersionCore
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
    from aspose.words_foss.model.drawing.ole.oleformat import OleFormat
    from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
    from aspose.words_foss.model.saving.ooxmlsaveoptions import OoxmlSaveOptions
    from aspose.words_foss.model.tables.row import Row
    from aspose.words_foss.model.document.saveinfo import SaveInfo
    from aspose.words_foss.model.sections.storytype import StoryType
    from aspose.words_foss.model.text.stylisticsets import StylisticSets
    from aspose.words_foss.model.tables.table import Table
    from aspose.words_foss.model.document.visitoraction import VisitorAction


class DocxDocumentWriterBase_partial_part_7:
    @property
    def compliance(self) -> OoxmlComplianceCore:
        from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo

        return OoxmlComplianceInfo.get_compliance(
            self._DocxDocumentWriterBase__writer.document.compliance_info,
            self.save_options,
        )

    def create_embedded_object_part(self, oleFormat: OleFormat, fileNameBase: str, relType: str) -> OpcPackagePart:
        from aspose.words_foss.model.nrx import docxenum

        content_type = self.get_content_type(oleFormat)

        # OLE objects for both main document and glossary are stored in the same hardcoded place.
        part_name = (
            "/word/embeddings/"
            + ("" if fileNameBase is None else fileNameBase)
            + str(self.get_next_embedded_part_number(relType))
            + docxenum.content_type_to_extension(content_type)
        )

        builder = self._DocxDocumentWriterBase__builder
        part, rel_id = self.package.create_child_part(builder.part, part_name, content_type, relType, None)
        builder.write_attribute("r:id", rel_id)

        return part

    def generate_para_id(self, storyType: StoryType) -> int:
        from aspose.foundation.common import randomutil

        while True:
            para_id = randomutil.guid_hash_code(randomutil.new_guid()) & 0x7FFFFFFF
            # WORDSNET-16092 ID should be a positive number, otherwise MS Word cannot find such paragraph.
            if para_id == 0:
                continue

            # Check that paraId is not used.
            used_para_id = self._DocxDocumentWriterBase__writer.save_info.UsedParaIdArray[int(storyType)]
            if used_para_id.contains(para_id):
                continue

            used_para_id.add(para_id)
            return para_id

    @staticmethod
    def get_content_type(oleFormat: OleFormat) -> str:
        from aspose.words_foss.rw.ole import oleutil
        from aspose.foundation.base import stringutil

        ooxml_object = oleFormat.ooxml_object
        if ooxml_object is not None:
            content_type = ooxml_object.content_type
            if stringutil.has_chars(content_type):
                return content_type

        return oleutil.get_content_type(oleFormat.prog_id)

    def get_next_embedded_part_number(self, relType: str) -> int:
        return self._DocxDocumentWriterBase__writer.get_next_embedded_part_number(relType)

    @property
    def ms_word_extensions_version(self) -> MsWordVersionCore:
        from aspose.words_foss.model.settings.mswordversioncore import MsWordVersionCore

        doc = self._DocxDocumentWriterBase__writer.document
        if doc.compliance_info is not None:
            return doc.compliance_info.ms_word_extensions_version

        return MsWordVersionCore.Unspecified

    @property
    def package(self) -> OpcPackageBase:
        return self._DocxDocumentWriterBase__writer.package

    @property
    def save_info(self) -> SaveInfo:
        return self._DocxDocumentWriterBase__writer.save_info

    @property
    def save_options(self) -> OoxmlSaveOptions:
        return self.save_info.SaveOptions

    def visit_row_end(self, row: Row) -> VisitorAction:
        from aspose.words_foss.model.document.visitoraction import VisitorAction

        self._DocxDocumentWriterBase__builder.end_element("w:tr")
        return VisitorAction.Continue

    def visit_row_start(self, row: Row) -> VisitorAction:
        from aspose.words_foss.model.formatting import attrcollectionextension
        from aspose.words_foss.rw.nrx.writer import nrxrowprwriter
        from aspose.words_foss.model.nrx import nrxxmlutil
        from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
        from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
        from aspose.words_foss.model.document.visitoraction import VisitorAction

        builder = self._DocxDocumentWriterBase__builder
        builder.start_element("w:tr")

        if self.compliance != OoxmlComplianceCore.Ecma376:
            if self.save_options.write_extended_ids:
                if row.para_id > 0:
                    builder.write_attribute("w14:paraId", nrxxmlutil.int_to_hex(row.para_id))

                if row.text_id > 0:
                    builder.write_attribute("w14:textId", nrxxmlutil.int_to_hex(row.text_id))

        effective_row_pr = attrcollectionextension.clone(row.table_pr)

        # Collapse row attributes to get table in DOCX format.
        DocxDocumentWriterBase.collapse_attrs(row.parent_table.first_row.table_pr, effective_row_pr)

        nrxrowprwriter.write(effective_row_pr, False, False, self)
        return VisitorAction.Continue

    def visit_table_end(self, table: Table) -> VisitorAction:
        from aspose.words_foss.model.document.visitoraction import VisitorAction

        self._DocxDocumentWriterBase__builder.end_element("w:tbl")
        return VisitorAction.Continue

    def visit_table_start(self, table: Table) -> VisitorAction:
        from aspose.words_foss.rw.nrx.writer import nrxrowprwriter
        from aspose.words_foss.rw.nrx import nrxtablegrid
        from aspose.words_foss.model.document.visitoraction import VisitorAction

        builder = self._DocxDocumentWriterBase__builder
        builder.start_element("w:tbl")

        nrxrowprwriter.write(table.first_row.table_pr, True, False, self)

        table.cell_widths_to_table_grid()
        nrxtablegrid.write_tbl_grid(builder, table)

        return VisitorAction.Continue

    @staticmethod
    def write_stylistic_sets(builder: NrxXmlBuilder, stylisticSets: StylisticSets) -> None:
        from aspose.words_foss.model.nrx import docxenum
        from aspose.words_foss.model.text.stylisticsets import StylisticSets


        if stylisticSets == StylisticSets.Default:
            builder.write_raw('<w14:stylisticSets xmlns:w14="http://schemas.microsoft.com/office/word/2010/wordml" />')
            return

        # In this case, we don't need to write the namespace.
        # The namespace in the previous case is written to avoid changing old gold tests.
        builder.start_element("w14:stylisticSets")
        i = int(StylisticSets.Set01)
        while i <= int(StylisticSets.Set20):
            style_set = StylisticSets(i)
            if (stylisticSets & style_set) != 0:
                builder.write_element_with_attributes(
                    "w14:styleSet", "w14:id", docxenum.stylistic_sets_to_xml(style_set)
                )
            i <<= 1
        builder.end_element("w14:stylisticSets")

    @property
    def writer(self) -> DocxWriter:
        return self._DocxDocumentWriterBase__writer