from __future__ import annotations
from typing import overload

from aspose.words_foss.model.document.document import Document
from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
from aspose.words_foss.model.nrx.docxnamespace import DocxNamespace
from aspose.words_foss.model.nrx.docxnamespaces import DocxNamespaces
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from aspose.words_foss.model.document.saveformat import SaveFormat
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nrx import docxcontenttype
    from aspose.words_foss.rw.docx.writer import themewriter
    from aspose.foundation.io.tempfiler import TempFiler
    from aspose.foundation.opcpackaging.opcpackagepart import OpcPackagePart
    from aspose.words_foss.assemblyconstants import AssemblyConstants
    from aspose.words_foss.rw.docx.writer.docxglossarywriter import DocxGlossaryWriter
    from aspose.words_foss.rw.docx.writer.docxwriter import DocxWriter
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.rw.nrx.writer.nrxsectprwriter import NrxSectPrWriter
    from aspose.words_foss.model.progress.savingprogressprocessor import SavingProgressProcessor
    from aspose.words_foss.model.progress.savingstagetype import SavingStageType
    from aspose.words_foss.model.themes.theme import Theme
else:
    docxcontenttype = _lazy_import(globals(), 'docxcontenttype', 'aspose.words_foss.model.nrx', 'docxcontenttype')
    themewriter = _lazy_import(globals(), 'themewriter', 'aspose.words_foss.rw.docx.writer', 'themewriter')
    AssemblyConstants = _lazy_import(globals(), 'AssemblyConstants', 'aspose.words_foss.assemblyconstants', 'AssemblyConstants')
    DocxGlossaryWriter = _lazy_import(globals(), 'DocxGlossaryWriter', 'aspose.words_foss.rw.docx.writer.docxglossarywriter', 'DocxGlossaryWriter')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    NrxSectPrWriter = _lazy_import(globals(), 'NrxSectPrWriter', 'aspose.words_foss.rw.nrx.writer.nrxsectprwriter', 'NrxSectPrWriter')
    SavingProgressProcessor = _lazy_import(globals(), 'SavingProgressProcessor', 'aspose.words_foss.model.progress.savingprogressprocessor', 'SavingProgressProcessor')
    SavingStageType = _lazy_import(globals(), 'SavingStageType', 'aspose.words_foss.model.progress.savingstagetype', 'SavingStageType')


class DocxDocumentWriter(DocxDocumentWriterBase):
    def __init__(self, writer: DocxWriter, tempFiler: TempFiler) -> None:
        super().__init__(writer, writer.document, writer.warning_callback)
        self.__temp_filer: TempFiler = tempFiler

    def do_create_document_part(self) -> OpcPackagePart:
        part = self.package.create_child_part(
            None,
            "/word/document.xml",
            self.get_document_part_content_type(),
            self.rel_types.office_document,
        )
        # Create either FileStream or MemoryStream depending on SaveOption.TempFolder.
        # Avoid to recreate MemoryStream.
        if self.__temp_filer.is_temp_files_enabled:
            part.stream = self.__temp_filer.get_new_stream()
        return part

    def do_write(self) -> None:
        from aspose.words_foss.rw.docx.writer import docxcustomxmlpartwriter

        docxcustomxmlpartwriter.write(self)
        self.write_document()
        from aspose.words_foss.rw.docx.writer import docxvbawriter

        docxvbawriter.write(self)
        from aspose.words_foss.rw.docx.writer import docxcustomizationswriter

        docxcustomizationswriter.write(self)
        self.write_glossary()
        self.write_theme()

    @property
    def document(self) -> Document:
        return super().document

    def get_document_part_content_type(self) -> str:
        save_format = self.save_info.save_format
        if save_format in (SaveFormat.Docx, SaveFormat.FlatOpc):
            return docxcontenttype.Document
        if save_format in (SaveFormat.Docm, SaveFormat.FlatOpcMacroEnabled):
            return docxcontenttype.DocumentMacroEnabled
        if save_format in (SaveFormat.Dotx, SaveFormat.FlatOpcTemplate):
            return docxcontenttype.Template
        if save_format in (SaveFormat.Dotm, SaveFormat.FlatOpcTemplateMacroEnabled):
            return docxcontenttype.TemplateMacroEnabled
        raise InvalidOperationException("Unexpected file format.")

    def write_document(self) -> None:
        doc = self.save_info.Document
        self._progress_processor = SavingProgressProcessor(doc, self.save_options, SavingStageType.Saving)

        builder = self.current_builder
        builder.start_document_with_standard_namespaces("w:document")

        if self.compliance == OoxmlComplianceCore.IsoStrict:
            builder.write_attribute("w:conformance", "strict")

        if self.save_options.export_generator_name:
            builder.write_comment(f" Generated by {AssemblyConstants.GeneratorName} ")

        from aspose.words_foss.rw.docx.writer import docxbackgroundwriter

        docxbackgroundwriter.write(self)

        builder.start_element("w:body")
        self.write_sections(doc)

        # Only section properties for the last section should be written from here.
        # Section properties for the other sections are written in the last paragraphs of these sections.
        if self.current_section.is_last_child:
            NrxSectPrWriter.write(self.current_section, self)

        builder.end_element("w:body")  # body

        builder.end_document()

        self._progress_processor.complete()
        # Reset reference to avoid progress call invocation for the glossary document.
        self._progress_processor = None

    def write_glossary(self) -> None:
        glossary = self.save_info.Document.glossary_document
        if glossary is None or not glossary.has_child_nodes:
            return

        glossary_writer = DocxGlossaryWriter(self.writer)
        glossary_writer.write()

    @overload
    def write_theme(self) -> None: ...
    @overload
    def write_theme(theme: Theme, writer: DocxDocumentWriterBase, isThemeOverride: bool, /) -> None: ...
    def write_theme(self, theme: Theme = ..., writer: DocxDocumentWriterBase = ..., isThemeOverride: bool = ..., /) -> None:
        if isinstance(self, DocxDocumentWriter):
            # Instance form: WriteTheme(SaveInfo.Document.GetThemeInternal(), this, false)
            DocxDocumentWriter.write_theme(self.save_info.Document.get_theme_internal(), self, False)
            return

        # Static form: WriteTheme(theme, writer, isThemeOverride); the first argument arrives as self.
        theme_obj = self
        writer_obj = theme
        is_theme_override = writer

        if theme_obj is None:
            return

        if is_theme_override:
            content_type = docxcontenttype.ThemeOverride
        else:
            content_type = docxcontenttype.Theme

        rel_type = writer_obj.rel_types.theme_override if is_theme_override else writer_obj.rel_types.theme
        part_number = writer_obj.get_next_embedded_part_number(rel_type)
        if is_theme_override:
            part_name = f"../theme/themeOverride{part_number}.xml"
        else:
            part_name = f"theme/theme{part_number}.xml"

        parent_part = writer_obj.current_builder.part if is_theme_override else writer_obj.document_part

        # If theme is not modified and format is not changed, we use unparsed stream.
        if theme_obj.is_modified or theme_obj.theme_namespace != DocxNamespaces.get_namespace(
            DocxNamespace.DrawingMLMain,
            writer_obj.compliance == OoxmlComplianceCore.IsoStrict,
        ):
            builder, dummy_rel_id = writer_obj.create_child_part_and_builder(
                parent_part, part_name, content_type, rel_type
            )
            new_theme_part = builder.part
            writer_obj.push_builder(builder)
            themewriter.write(writer_obj, theme_obj, is_theme_override)
            writer_obj.pop_builder()
        else:
            new_theme_part = writer_obj.package.create_child_part(parent_part, part_name, content_type, rel_type)
            new_theme_part.stream = theme_obj.theme_part.stream

        DocxDocumentWriterBase.write_unparsed_rels(
            theme_obj.theme_part, theme_obj.related_parts, new_theme_part, writer_obj
        )