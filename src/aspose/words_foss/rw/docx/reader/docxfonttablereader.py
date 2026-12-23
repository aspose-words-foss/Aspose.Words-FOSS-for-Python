from __future__ import annotations
from aspose.words_foss.model.nrx.nrxxmlutil import hex_to_bytes, hex_to_bytes_reversed, hex_to_int
from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_parts
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.model.nrx.docxenum import docx_to_font_family
    from aspose.words_foss.rw.docx.docxfontobfuscator import de_obfuscate
    from aspose.words_foss.model.fonts.embeddedfontformat import EmbeddedFontFormat
    from aspose.words_foss.model.fonts.embeddedfontstyle import EmbeddedFontStyle
    from aspose.words_foss.model.fonts.fontinfo import FontInfo
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.styles.styleconvertutil import xml_to_font_pitch
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    docx_to_font_family = _lazy_import(globals(), 'docx_to_font_family', 'aspose.words_foss.model.nrx.docxenum', 'docx_to_font_family')
    de_obfuscate = _lazy_import(globals(), 'de_obfuscate', 'aspose.words_foss.rw.docx.docxfontobfuscator', 'de_obfuscate')
    EmbeddedFontFormat = _lazy_import(globals(), 'EmbeddedFontFormat', 'aspose.words_foss.model.fonts.embeddedfontformat', 'EmbeddedFontFormat')
    EmbeddedFontStyle = _lazy_import(globals(), 'EmbeddedFontStyle', 'aspose.words_foss.model.fonts.embeddedfontstyle', 'EmbeddedFontStyle')
    FontInfo = _lazy_import(globals(), 'FontInfo', 'aspose.words_foss.model.fonts.fontinfo', 'FontInfo')
    xml_to_font_pitch = _lazy_import(globals(), 'xml_to_font_pitch', 'aspose.words_foss.model.styles.styleconvertutil', 'xml_to_font_pitch')


def add_embedded_data_to_font_info(reader: DocxDocumentReaderBase, xmlReader: NrxXmlReader, fontInfo: FontInfo, embeddedFontStyle: EmbeddedFontStyle) -> None:
    relId = xmlReader.read_id()
    fontKey = xmlReader.read_attribute("fontKey", None)
    isSubsetted = xmlReader.read_bool_attribute("subsetted", False)

    data = reader.get_detached_bin_data(relId)
    if fontKey is not None:
        de_obfuscate(data, fontKey)

    # DOCX can contain up to 4 identical font files of different styles (regular, bold, italic, bold-italic)
    # used for a font that has no special file for particular style. GetNonDuplicatedBytes function
    # saves space in the model for this case.
    data = reader.get_non_duplicated_bytes(data)

    fontInfo.add_embedded_font(data, EmbeddedFontFormat.OpenType, embeddedFontStyle, isSubsetted)


def read(reader: DocxDocumentReaderBase) -> None:
    if _fast_paths.ENABLED:
        if _fast_parts.read_font_table(reader) is not _fast_paths.DECLINED:
            return
    _read_font_table_port(reader)

def _read_font_table_port(reader: DocxDocumentReaderBase) -> None:
    if reader.load_options.skip_formatting:
        return

    xmlReader = reader.switch_to_part_reader_by_rel_type(reader.rel_types.font_table)
    if xmlReader is None:
        return

    fontInfos = reader.document.font_infos

    while xmlReader.read_child("fonts"):    # w:fonts
        if xmlReader.local_name == "font":    # w:font
            fontInfos.merge(read_font(reader))
        else:
            xmlReader.ignore_element()

    reader.restore_part_reader()


def read_font(reader: DocxDocumentReaderBase) -> FontInfo:
    if _fast_paths.ENABLED:
        result = _fast_parts.read_font(reader)
        if result is not _fast_paths.DECLINED:
            return result
    return _read_font_port(reader)

def _read_font_port(reader: DocxDocumentReaderBase) -> FontInfo:
    xmlReader = reader.xml_reader
    fontInfo = FontInfo(xmlReader.read_attribute("name", ""))

    while xmlReader.read_child("font"):
        localName = xmlReader.local_name
        if localName == "altName":
            # WORDSNET-27952 AltName specified as inner text rather than as val attribute.
            altName = xmlReader.read_val()
            if stringutil.has_chars(altName):
                fontInfo.alt_name = altName
        elif localName == "panose1":
            # WORDSNET-20762 Panose can be null, need to check it.
            panose = xmlReader.read_val()
            if stringutil.has_chars(panose):
                fontInfo.panose = hex_to_bytes(panose, FontInfo.PanoseLength)
        elif localName == "charset":
            charset = xmlReader.read_val()
            if stringutil.has_chars(charset):
                # WORDSNET-19353 0x prefix is not allowed. Make format parsable.
                fontInfo.charset = hex_to_int(charset.replace("x", ""))
            else:
                # characterSet - IANA Name of Character Set. Name of the character set associated with the font.
                # The values allowed by this attribute are defined by the names and aliases listed in the IANA registration table.
                # If this value is specified, the value of the val attribute is ignored.
                charset = xmlReader.read_attribute("characterSet", "")
                if stringutil.has_chars(charset):
                    fontInfo.iana_charset = charset
                    reader.compliance_info.mark_as_iso_transitional()
        elif localName == "family":
            fontInfo.family = docx_to_font_family(xmlReader.read_val())
        elif localName == "notTrueType":
            fontInfo.is_true_type = not xmlReader.read_bool_val()
        elif localName == "pitch":
            fontInfo.pitch = xml_to_font_pitch(xmlReader.read_val())
        elif localName == "sig":
            fontInfo.sig = [0] * FontInfo.SigLength
            while xmlReader.move_to_next_attribute():
                attrName = xmlReader.local_name
                if attrName == "usb0":
                    hex_to_bytes_reversed(xmlReader.value, fontInfo.sig, 0)
                elif attrName == "usb1":
                    hex_to_bytes_reversed(xmlReader.value, fontInfo.sig, 4)
                elif attrName == "usb2":
                    hex_to_bytes_reversed(xmlReader.value, fontInfo.sig, 8)
                elif attrName == "usb3":
                    hex_to_bytes_reversed(xmlReader.value, fontInfo.sig, 12)
                elif attrName == "csb0":
                    hex_to_bytes_reversed(xmlReader.value, fontInfo.sig, 16)
                elif attrName == "csb1":
                    hex_to_bytes_reversed(xmlReader.value, fontInfo.sig, 20)
                else:
                    pass
        elif localName == "embedRegular":
            add_embedded_data_to_font_info(reader, xmlReader, fontInfo, EmbeddedFontStyle.Regular)
        elif localName == "embedBold":
            add_embedded_data_to_font_info(reader, xmlReader, fontInfo, EmbeddedFontStyle.Bold)
        elif localName == "embedItalic":
            add_embedded_data_to_font_info(reader, xmlReader, fontInfo, EmbeddedFontStyle.Italic)
        elif localName == "embedBoldItalic":
            add_embedded_data_to_font_info(reader, xmlReader, fontInfo, EmbeddedFontStyle.BoldItalic)
        else:
            xmlReader.ignore_element()

    return fontInfo
