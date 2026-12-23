from __future__ import annotations
from typing import overload

from aspose.words_foss.model.nrx.docxcontenttype import FontTable
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from aspose.words_foss.model.document.saveformat import SaveFormat
from aspose.words_foss.model.document.warningstrings import FontsNotEmbeddedDueToEmbeddingDisabled
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.foundation.opcpackaging import opccontenttype
    from dotnet.exceptions import ArgumentException
    from aspose.words_foss.rw.nrx.writer.docxbuilder import DocxBuilder
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
    from aspose.words_foss.model.nrx.docxenum import font_family_to_docx
    from aspose.words_foss.rw.docx.docxfontobfuscator import write_obfuscated_to_stream
    from aspose.words_foss.model.fonts.embeddedfont import EmbeddedFont
    from aspose.words_foss.model.fonts.embeddedfontformat import EmbeddedFontFormat
    from aspose.words_foss.model.fonts.embeddedfontstyle import EmbeddedFontStyle
    from aspose.words_foss.model.fonts.fontinfo import FontInfo
    from aspose.words_foss.model.fonts.fontinfocollection import FontInfoCollection
    from aspose.words_foss.rw.nrx.writer.nrxfontwriter import write_alt_name
    from aspose.words_foss.model.nrx.nrxxmlutil import int_to_hex
    from aspose.words_foss.model.styles.styleconvertutil import font_pitch_to_xml
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    opccontenttype = _lazy_import(globals(), 'opccontenttype', 'aspose.foundation.opcpackaging', 'opccontenttype')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    font_family_to_docx = _lazy_import(globals(), 'font_family_to_docx', 'aspose.words_foss.model.nrx.docxenum', 'font_family_to_docx')
    write_obfuscated_to_stream = _lazy_import(globals(), 'write_obfuscated_to_stream', 'aspose.words_foss.rw.docx.docxfontobfuscator', 'write_obfuscated_to_stream')
    EmbeddedFontStyle = _lazy_import(globals(), 'EmbeddedFontStyle', 'aspose.words_foss.model.fonts.embeddedfontstyle', 'EmbeddedFontStyle')
    FontInfo = _lazy_import(globals(), 'FontInfo', 'aspose.words_foss.model.fonts.fontinfo', 'FontInfo')
    write_alt_name = _lazy_import(globals(), 'write_alt_name', 'aspose.words_foss.rw.nrx.writer.nrxfontwriter', 'write_alt_name')
    int_to_hex = _lazy_import(globals(), 'int_to_hex', 'aspose.words_foss.model.nrx.nrxxmlutil', 'int_to_hex')
    font_pitch_to_xml = _lazy_import(globals(), 'font_pitch_to_xml', 'aspose.words_foss.model.styles.styleconvertutil', 'font_pitch_to_xml')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class DocxFontTableWriter:
    def __init__(self, writer: DocxDocumentWriterBase) -> None:
        self.__embedded_font_ordinal: int = 1
        self.__writer: DocxDocumentWriterBase = writer
        self.__builder: DocxBuilder = self.__writer.create_child_part_and_builder(
            "fontTable.xml", FontTable, self.__writer.rel_types.font_table)

        doc = self.__writer.document
        doc_pr = doc.doc_pr
        embed_true_type_fonts = doc_pr.EmbedTrueTypeFonts
        embed_system_fonts = doc_pr.EmbedSystemFonts
        save_subset_fonts = doc_pr.SaveSubsetFonts
        # FOSS Removed subsetting of embedded fonts.
        self.__font_infos: FontInfoCollection = doc.font_infos.clone_without_embedded_fonts()

        if not embed_true_type_fonts and (embed_system_fonts or save_subset_fonts):
            self.__writer.warn(WarningType.FontEmbedding, FontsNotEmbeddedDueToEmbeddingDisabled)

    @staticmethod
    def get_embedded_font_element_name(fontStyle: EmbeddedFontStyle) -> str:
        if fontStyle == EmbeddedFontStyle.Regular:
            return "w:embedRegular"
        if fontStyle == EmbeddedFontStyle.Bold:
            return "w:embedBold"
        if fontStyle == EmbeddedFontStyle.Italic:
            return "w:embedItalic"
        if fontStyle == EmbeddedFontStyle.BoldItalic:
            return "w:embedBoldItalic"
        raise ArgumentException("fontStyle")

    @overload
    @staticmethod
    def write(writer: DocxDocumentWriterBase, /) -> None: ...
    @overload
    @staticmethod
    def write(self) -> None: ...

    # The static write(writer) and the instance x.write() are one function: the
    # instance arrives as writer, so isinstance tells the two calls apart.
    def write(writer: DocxDocumentWriterBase = ..., /) -> None:
        inst = writer if isinstance(writer, DocxFontTableWriter) else DocxFontTableWriter(writer)
        inst.__builder.start_font_table_document_part()

        # Write w:font elements.
        for font_info in inst.__font_infos:
            inst.write_font_info(font_info)

        inst.__builder.end_document()  # w:fonts

    def write_embedded_font(self, embeddedFont: EmbeddedFont, embeddedFontName: str) -> None:

        embedded_font_part, rel_id = self.__writer.package.create_child_part(
            self.__builder.part,
            embeddedFontName,
            opccontenttype.Odttf,
            self.__writer.rel_types.font, None)

        font_key = write_obfuscated_to_stream(embeddedFont, embedded_font_part.stream)

        self.__builder.start_element(
            DocxFontTableWriter.get_embedded_font_element_name(embeddedFont.style))
        self.__builder.write_attribute_string("r:id", rel_id)
        self.__builder.write_attribute_if_true("w:subsetted", embeddedFont.is_subsetted)
        self.__builder.write_attribute_string("w:fontKey", font_key)
        self.__builder.end_element()

    def write_embedded_fonts(self, embeddedFonts: list[EmbeddedFont]) -> None:

        for embedded_font in embeddedFonts:
            if embedded_font is None:
                continue

            # DOCX supports 'OpenType' font embedding format.
            open_type_font = embedded_font.get_as_open_type()
            if open_type_font is None:
                continue

            ordinal = self.__embedded_font_ordinal
            self.__embedded_font_ordinal += 1
            embedded_font_name = "fonts/font" + formatterpal.int_to_str(ordinal) + ".odttf"
            self.write_embedded_font(open_type_font, embedded_font_name)

    def write_font_info(self, fontInfo: FontInfo) -> None:

        self.__builder.start_element("w:font")

        font_name = fontInfo.name

        # WORDSNET-13825 Try to fix font name if it is invalid.
        if self.__builder.has_invalid_chars(font_name) and (not self.__builder.has_invalid_chars(fontInfo.alt_name)):
            font_name = fontInfo.alt_name

        # WORDSNET-19382 Truncate font name to maximum allowed length.
        # C# counts UTF-16 code units, so the length and the cut are taken in UTF-16.
        utf16 = font_name.encode("utf-16-le", "surrogatepass")
        if len(utf16) // 2 > FontInfo.MaxFontNameLength:
            font_name = utf16[:2 * FontInfo.MaxFontNameLength].decode("utf-16-le", "surrogatepass")

        self.__builder.write_attribute_string("w:name", font_name)

        write_alt_name(fontInfo, self.__builder, SaveFormat.Docx)

        if fontInfo.panose is not None:
            self.__builder.write_val("w:panose1", stringutil.bytes_to_hex(fontInfo.panose))

        if self.__builder.ooxml_compliance == OoxmlComplianceCore.IsoStrict:
            self.__builder.write_element_with_attributes("w:charset", "w:characterSet", fontInfo.iana_charset)
        else:
            self.__builder.write_val("w:charset", formatterpal.int_to_str_x_2(fontInfo.charset))
        self.__builder.write_val("w:family", font_family_to_docx(fontInfo.family))

        if not fontInfo.is_true_type:
            self.__builder.write_empty_element("w:notTrueType")

        self.__builder.write_val("w:pitch", font_pitch_to_xml(fontInfo.pitch))

        if fontInfo.sig is not None:
            self.write_sig_element(fontInfo.sig)

        embedded_fonts = fontInfo.get_embedded_fonts()
        if embedded_fonts is not None:
            self.write_embedded_fonts(embedded_fonts)

        self.__builder.end_element()  # font

    def write_sig_element(self, sig: list[int]) -> None:

        self.__builder.start_element("w:sig")
        self.__builder.write_attribute_string("w:usb0", int_to_hex(sig, 0))
        self.__builder.write_attribute_string("w:usb1", int_to_hex(sig, 4))
        self.__builder.write_attribute_string("w:usb2", int_to_hex(sig, 8))
        self.__builder.write_attribute_string("w:usb3", int_to_hex(sig, 12))
        self.__builder.write_attribute_string("w:csb0", int_to_hex(sig, 16))
        self.__builder.write_attribute_string("w:csb1", int_to_hex(sig, 20))
        self.__builder.end_element()  # sig