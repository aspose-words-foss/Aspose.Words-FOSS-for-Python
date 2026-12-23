from __future__ import annotations
from aspose.words_foss.rw.docx.reader.docxrunprreader_partial_part_1 import DocxRunPrReader_partial_part_1

from typing import TYPE_CHECKING, overload

from aspose.foundation.base import debug
from aspose.foundation.base.language import Language
from aspose.words_foss.rw.dml.reader.dmlfillreader import DmlFillReader
from aspose.words_foss.rw.dml.reader.dmloutlinereader import DmlOutlineReader
from aspose.words_foss.rw.dml.reader.dmlscene3dreader import DmlScene3DReader
from aspose.words_foss.rw.dml.reader.dmlshapeeffectreader import DmlShapeEffectReader
from aspose.words_foss.rw.nrx.reader.nrxrunprreaderbase import NrxRunPrReaderBase
from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_runpr
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nrx import docxenum
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.nrx import nrxrunenum
    from aspose.words_foss.model.nrx import nrxxmlutil
    from aspose.foundation.base import localeconverter
    from aspose.words_foss.model.text.fareastlayout import FarEastLayout
    from aspose.words_foss.model.text.stylisticsets import StylisticSets
else:
    docxenum = _lazy_import(globals(), 'docxenum', 'aspose.words_foss.model.nrx', 'docxenum')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    nrxrunenum = _lazy_import(globals(), 'nrxrunenum', 'aspose.words_foss.model.nrx', 'nrxrunenum')
    nrxxmlutil = _lazy_import(globals(), 'nrxxmlutil', 'aspose.words_foss.model.nrx', 'nrxxmlutil')
    localeconverter = _lazy_import(globals(), 'localeconverter', 'aspose.foundation.base', 'localeconverter')
    FarEastLayout = _lazy_import(globals(), 'FarEastLayout', 'aspose.words_foss.model.text.fareastlayout', 'FarEastLayout')
    StylisticSets = _lazy_import(globals(), 'StylisticSets', 'aspose.words_foss.model.text.stylisticsets', 'StylisticSets')

if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.reader.docxannotationreader import DocxAnnotationReader
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.rw.docx.reader.docxfldcharreader import DocxFldCharReader
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.text.runpr import RunPr


class DocxRunPrReader(DocxRunPrReader_partial_part_1, NrxRunPrReaderBase):
    @overload
    def __init__(self) -> None: ...

    @overload
    def __init__(self, fldCharReader: DocxFldCharReader, /) -> None: ...

    def __init__(self, fldCharReader: DocxFldCharReader = ..., /) -> None:
        super().__init__()
        self.__annotation_reader: DocxAnnotationReader = None
        if fldCharReader is ...:
            self.__fld_char_reader: DocxFldCharReader = None
        else:
            self.__fld_char_reader: DocxFldCharReader = fldCharReader

    @staticmethod
    def read_far_east_layout(runPr: RunPr, reader: NrxXmlReader) -> None:
        fe_layout = FarEastLayout()
        while reader.move_to_next_attribute():
            name = reader.local_name
            if name == "id":
                fe_layout.far_east_layout_id = reader.value_as_int
            elif name == "vert":
                fe_layout.vertical = reader.value_as_bool
            elif name == "vertCompress":
                fe_layout.vertical_compress = reader.value_as_bool
            elif name == "combine":
                fe_layout.combine = reader.value_as_bool
            elif name == "combineBrackets":
                fe_layout.combine_brackets = nrxrunenum.xml_to_combine_brackets(reader.value)

        runPr.far_east_layout = fe_layout

    @staticmethod
    def read_lang(xmlReader: NrxXmlReader, runPr: RunPr) -> None:
        if _fast_paths.ENABLED:
            if _fast_runpr.read_lang(xmlReader, runPr) is not _fast_paths.DECLINED:
                return
        DocxRunPrReader._read_lang_port(xmlReader, runPr)

    @staticmethod
    def _read_lang_port(xmlReader: NrxXmlReader, runPr: RunPr) -> None:
        is_locale_id_specified = False
        while xmlReader.move_to_next_attribute():
            name = xmlReader.local_name
            if name == "val":
                DocxRunPrReader.set_locale(runPr, fontattr.LocaleId, xmlReader.value)
                is_locale_id_specified = True
            elif name == "eastAsia":
                DocxRunPrReader.set_locale(runPr, fontattr.LocaleIdFarEast, xmlReader.value)
                is_locale_id_specified = True
            elif name == "bidi":
                DocxRunPrReader.set_locale(runPr, fontattr.LocaleIdBi, xmlReader.value)
                is_locale_id_specified = True

        # Set LocaleId to some invalid value to ensure correctness of the roundtrip.
        if not is_locale_id_specified:
            runPr.set_attr(fontattr.LocaleId, int(Language.LanguageNotSet))

    @staticmethod
    def read_run_pr_color(xmlReader: NrxXmlReader, runPr: RunPr) -> None:
        if _fast_paths.ENABLED:
            if _fast_runpr.read_run_pr_color(xmlReader, runPr) is not _fast_paths.DECLINED:
                return
        DocxRunPrReader._read_run_pr_color_port(xmlReader, runPr)

    @staticmethod
    def _read_run_pr_color_port(xmlReader: NrxXmlReader, runPr: RunPr) -> None:
        # WORDSNET-23566 Remove color-related attributes that may have already been read before to mimic Word.
        runPr.remove(fontattr.Color)
        runPr.remove(fontattr.ThemeColor)
        runPr.remove(fontattr.ThemeShade)
        runPr.remove(fontattr.ThemeTint)

        while xmlReader.move_to_next_attribute():
            name = xmlReader.local_name
            if name == "val":
                runPr.set_attr(fontattr.Color, nrxxmlutil.xml_to_color(xmlReader.value))
            elif name == "themeColor":
                runPr.set_attr(fontattr.ThemeColor, xmlReader.value)
            elif name == "themeShade":
                runPr.set_attr(fontattr.ThemeShade, xmlReader.value)
            elif name == "themeTint":
                runPr.set_attr(fontattr.ThemeTint, xmlReader.value)

    @staticmethod
    def read_stylistic_sets(reader: DocxDocumentReaderBase) -> StylisticSets:

        stylistic_sets = StylisticSets.Default
        xml_reader = reader.xml_reader
        tag_name = xml_reader.local_name
        while xml_reader.read_child(tag_name):
            if xml_reader.local_name == "styleSet" and xml_reader.read_bool_val():
                stylistic_sets |= docxenum.xml_to_stylistic_sets(xml_reader.read_id())

        return stylistic_sets

    @staticmethod
    def read_underline(xmlReader: NrxXmlReader, runPr: RunPr) -> None:
        if _fast_paths.ENABLED:
            if _fast_runpr.read_underline(xmlReader, runPr) is not _fast_paths.DECLINED:
                return
        DocxRunPrReader._read_underline_port(xmlReader, runPr)

    @staticmethod
    def _read_underline_port(xmlReader: NrxXmlReader, runPr: RunPr) -> None:
        while xmlReader.move_to_next_attribute():
            name = xmlReader.local_name
            if name == "val":
                runPr.set_attr(fontattr.Underline, nrxrunenum.xml_to_underline(xmlReader.value))
            elif name == "color":
                runPr.set_attr(fontattr.UnderlineColor, nrxxmlutil.xml_to_color(xmlReader.value))
            elif name == "themeColor":
                runPr.set_attr(fontattr.UnderlineThemeColor, xmlReader.value)
            elif name == "themeShade":
                runPr.set_attr(fontattr.UnderlineThemeShade, xmlReader.value)
            elif name == "themeTint":
                runPr.set_attr(fontattr.UnderlineThemeTint, xmlReader.value)

    @staticmethod
    def read_w_14_child(reader: DocxDocumentReaderBase, runPr: RunPr) -> None:
        xml_reader = reader.xml_reader
        compliance_info = reader.compliance_info
        name = xml_reader.local_name
        if name == "glow":
            runPr.set_attr(fontattr.EffectGlow, DmlShapeEffectReader.read(reader))
        elif name == "shadow":
            runPr.set_attr(fontattr.EffectShadow, DmlShapeEffectReader.read(reader))
        elif name == "reflection":
            runPr.set_attr(fontattr.EffectReflection, DmlShapeEffectReader.read(reader))
        elif name == "textOutline":
            runPr.set_attr(fontattr.EffectOutline, DmlOutlineReader.read(reader))
        elif name == "textFill":
            runPr.set_attr(fontattr.EffectFill, DmlFillReader.read_text_fill(reader))
        elif name == "scene3d":
            runPr.set_attr(
                fontattr.EffectScene3D,
                DmlScene3DReader.read_scene_3_d_properties(reader, compliance_info))
        elif name == "props3d":
            runPr.set_attr(
                fontattr.EffectProps3D,
                DmlScene3DReader.read_shape_3_d_properties(reader, compliance_info))
        elif name == "stylisticSets":
            runPr.set_attr(fontattr.OpenTypeStylisticSets, DocxRunPrReader.read_stylistic_sets(reader))
        elif name == "ligatures":
            runPr.set_attr(fontattr.OpenTypeLigature, docxenum.xml_to_ligature(xml_reader.read_val()))
        elif name == "numForm":
            runPr.set_attr(fontattr.OpenTypeNumForm, docxenum.xml_to_num_form(xml_reader.read_val()))
        elif name == "numSpacing":
            runPr.set_attr(fontattr.OpenTypeNumSpacing, docxenum.xml_to_num_spacing(xml_reader.read_val()))
        elif name == "cntxtAlts":
            runPr.set_attr(fontattr.OpenTypeContextualAlternates, xml_reader.read_bool_val())
        else:
            xml_reader.ignore_element()

    def set_annotation_reader(self, annotationReader: DocxAnnotationReader) -> None:
        self.__annotation_reader = annotationReader

    @staticmethod
    def set_locale(runPr: RunPr, key: int, value: str) -> None:
        if value == "x-none":
            runPr.set_attr(key, Language.LanguageNotSet)
        else:
            runPr.set_attr(key, localeconverter.docx_tag_to_locale(value))