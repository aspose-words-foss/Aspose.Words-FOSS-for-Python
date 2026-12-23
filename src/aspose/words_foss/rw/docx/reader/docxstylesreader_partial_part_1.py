from __future__ import annotations
from aspose.words_foss.model.styles.styletype import StyleType
from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_styles
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import localeclassifier
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.text.complexfontname import ComplexFontName
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.model.nrx.docxenum import docx_to_style_type
    from aspose.words_foss.model.text.linespacingrule import LineSpacingRule
    from aspose.words_foss.model.settings.mswordversion import MsWordVersion
    from aspose.words_foss.rw.nrx.reader.nrxstyleutil import set_style_name_and_identifiers
    from aspose.words_foss.rw.nrx.reader.nrxunresolvedstylepart import NrxUnresolvedStylePart
    from aspose.words_foss.model.nrx.nrxxmlutil import try_hex_to_int
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.styles.style import Style
    from aspose.words_foss.model.drawing.core.dml.themes.themefontcore import ThemeFontCore
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningstrings import UnexpectedAttribute
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    localeclassifier = _lazy_import(globals(), 'localeclassifier', 'aspose.foundation.base', 'localeclassifier')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    ComplexFontName = _lazy_import(globals(), 'ComplexFontName', 'aspose.words_foss.model.text.complexfontname', 'ComplexFontName')
    docx_to_style_type = _lazy_import(globals(), 'docx_to_style_type', 'aspose.words_foss.model.nrx.docxenum', 'docx_to_style_type')
    LineSpacingRule = _lazy_import(globals(), 'LineSpacingRule', 'aspose.words_foss.model.text.linespacingrule', 'LineSpacingRule')
    MsWordVersion = _lazy_import(globals(), 'MsWordVersion', 'aspose.words_foss.model.settings.mswordversion', 'MsWordVersion')
    set_style_name_and_identifiers = _lazy_import(globals(), 'set_style_name_and_identifiers', 'aspose.words_foss.rw.nrx.reader.nrxstyleutil', 'set_style_name_and_identifiers')
    NrxUnresolvedStylePart = _lazy_import(globals(), 'NrxUnresolvedStylePart', 'aspose.words_foss.rw.nrx.reader.nrxunresolvedstylepart', 'NrxUnresolvedStylePart')
    try_hex_to_int = _lazy_import(globals(), 'try_hex_to_int', 'aspose.words_foss.model.nrx.nrxxmlutil', 'try_hex_to_int')
    Style = _lazy_import(globals(), 'Style', 'aspose.words_foss.model.styles.style', 'Style')
    ThemeFontCore = _lazy_import(globals(), 'ThemeFontCore', 'aspose.words_foss.model.drawing.core.dml.themes.themefontcore', 'ThemeFontCore')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    UnexpectedAttribute = _lazy_import(globals(), 'UnexpectedAttribute', 'aspose.words_foss.model.document.warningstrings', 'UnexpectedAttribute')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class DocxStylesReader_partial_part_1:
    @staticmethod
    def init_default_para_pr(reader: DocxDocumentReaderBase) -> None:
        # WORDSNET-19598 In case of missing the 'pPrDefault' element inside the 'docDefaults' (styles.xml)
        # Chinese preferred language doesn't need any 'spacing' attributes.
        default_editing_language = int(
            reader.load_options.language_preferences.default_editing_language
        )
        if localeclassifier.is_chinese_or_japanese(default_editing_language):
            return

        para_pr = reader.document.styles.default_para_pr

        if reader.load_options.msw_version in (MsWordVersion.Word2007, MsWordVersion.Word2010):
            DocxStylesReader_partial_part_1.set_2007_default_para_pr(para_pr)
        else:
            DocxStylesReader_partial_part_1.set_2013_default_para_pr(para_pr)

    @staticmethod
    def init_default_run_pr(reader: DocxDocumentReaderBase) -> None:
        run_pr = reader.document.styles.default_run_pr
        DocxStylesReader_partial_part_1.set_2007_default_run_pr(run_pr)

    def read(self, reader: DocxDocumentReaderBase) -> None:
        if reader.load_options.skip_formatting:
            return

        from aspose.words_foss.rw.docx.reader.docxstylesreader import DocxStylesReader
        from aspose.words_foss.rw.nrx.reader.nrxunresolvedstylepartcollection import NrxUnresolvedStylePartCollection

        defaults_read = False
        xml_reader = reader.switch_to_part_reader_by_rel_type(reader.rel_types.styles)
        if xml_reader is not None:
            unresolved_parts = NrxUnresolvedStylePartCollection()

            while xml_reader.read_child("styles"):
                local_name = xml_reader.local_name
                if local_name == "docDefaults":
                    defaults_read = True
                    self.read_doc_defaults(reader)
                elif local_name == "latentStyles":
                    DocxStylesReader.read_latent_styles(reader)
                elif local_name == "style":
                    self.read_style(reader, unresolved_parts)
                else:
                    xml_reader.ignore_element()

            unresolved_parts.resolve_style_links(reader)
            reader.restore_part_reader()

        # When either rPrDefault or pPrDefault tags are missing,
        # Word loads some predefined document defaults depending on Word application version.
        if not defaults_read:
            self.init_default_para_pr(reader)
            self.init_default_run_pr(reader)

        # WORDSNET-23715 Fix base styles before we started to resolve toggle issues.
        reader.document.styles.fix_up_based_on_styles()
        # WORDSNET-26869 Fixed style name case issue.
        reader.document.styles.fix_up_case_issue()

    def read_doc_defaults(self, reader: DocxDocumentReaderBase) -> None:
        xml_reader = reader.xml_reader
        default_run_pr_read = False
        default_para_pr_read = False

        while xml_reader.read_child("docDefaults"):
            local_name = xml_reader.local_name
            if local_name == "rPrDefault":
                default_run_pr_read = True
                self.read_r_pr_default(reader)
            elif local_name == "pPrDefault":
                default_para_pr_read = True
                self.read_p_pr_default(reader)
            else:
                xml_reader.ignore_element()

        # When either rPrDefault or pPrDefault tags are missing,
        # Word loads some predefined document defaults depending on Word application version.
        if not default_run_pr_read:
            self.init_default_run_pr(reader)
        if not default_para_pr_read:
            self.init_default_para_pr(reader)

    def read_p_pr_default(self, reader: DocxDocumentReaderBase) -> None:
        styles = reader.document.styles

        xml_reader = reader.xml_reader
        while xml_reader.read_child("pPrDefault"):
            if xml_reader.local_name == "pPr":
                para_pr = styles.default_para_pr
                run_pr = styles.default_run_pr
                self._DocxStylesReader__para_pr_reader.read(reader, para_pr, run_pr)
            else:
                xml_reader.ignore_element()

        # andrnosk: WORDSNET-10126 Mimic MSWord behavior, ignore framePr inside ParaPrDefault.
        styles.default_para_pr.remove_floating_attrs()

    def read_r_pr_default(self, reader: DocxDocumentReaderBase) -> None:
        styles = reader.document.styles

        xml_reader = reader.xml_reader
        while xml_reader.read_child("rPrDefault"):
            if xml_reader.local_name == "rPr":
                run_pr = styles.default_run_pr
                self._DocxStylesReader__run_pr_reader.read(reader, run_pr)
            else:
                xml_reader.ignore_element()

    def read_style(self, reader: DocxDocumentReaderBase, unresolvedParts: 'NrxUnresolvedStylePartCollection') -> None:
        if _fast_paths.ENABLED:
            if _fast_styles.read_style(self, reader, unresolvedParts) is not _fast_paths.DECLINED:
                return
        self._read_style_port(reader, unresolvedParts)

    def _read_style_port(self, reader: DocxDocumentReaderBase, unresolvedParts: 'NrxUnresolvedStylePartCollection') -> None:
        xml_reader = reader.xml_reader
        styles = reader.document.styles

        # Read attributes into temporary local variables.
        is_custom_style = False
        style_id = None
        style_type = StyleType.Paragraph

        is_default = False
        while xml_reader.move_to_next_attribute():
            local_name = xml_reader.local_name
            if local_name == "customStyle":
                is_custom_style = xml_reader.value_as_bool
            elif local_name == "default":
                # WORDSNET-23886 Read as boolean, instead of just as 'true' value.
                is_default = xml_reader.value_as_bool
            elif local_name == "styleId":
                # This string identifies style in DOCX, we convert it to istd below for the model use.
                style_id = xml_reader.value
            elif local_name == "type":
                style_type = docx_to_style_type(xml_reader.value)
            else:
                message = UnexpectedAttribute.format(xml_reader.local_name)
                reader.warn(WarningType.UnexpectedContent, WarningSource.Docx, message)

        # This is the style we are building.
        style = Style.create(style_type)
        unresolved_style_part = NrxUnresolvedStylePart(style)

        name = None
        aliases = None

        while xml_reader.read_child("style"):
            local_name = xml_reader.local_name
            if local_name == "name":
                # We have to do this as soon as we read the name because this is a primary
                # non-localized style name and we use it to recognize built-in styles.
                # Further code that reads formatting properties relies on istd properly set.
                name = xml_reader.read_val()
            elif local_name == "aliases":
                aliases = xml_reader.read_val()
            elif local_name == "basedOn":
                unresolved_style_part.BasedOn = xml_reader.read_val()
            elif local_name == "next":
                unresolved_style_part.Next = xml_reader.read_val()
            elif local_name == "link":
                unresolved_style_part.Link = xml_reader.read_val()
            elif local_name == "autoRedefine":
                style.automatically_update = xml_reader.read_bool_val()
            elif local_name == "hidden":
                style.hidden = xml_reader.read_bool_val()
            elif local_name == "uiPriority":
                style.priority = xml_reader.read_int_val()
            elif local_name == "unhideWhenUsed":
                style.unhide_when_used = xml_reader.read_bool_val()
            elif local_name == "qFormat":
                style.is_quick_style = xml_reader.read_bool_val()
            elif local_name == "semiHidden":
                style.semi_hidden = xml_reader.read_bool_val()
            elif local_name == "locked":
                style.locked = xml_reader.read_bool_val()
            elif local_name == "personal":
                style.personal = xml_reader.read_bool_val()
            elif local_name == "personalCompose":
                style.personal_compose = xml_reader.read_bool_val()
            elif local_name == "personalReply":
                style.personal_reply = xml_reader.read_bool_val()
            elif local_name == "rsid":
                # WORDSNET-5028, xmlReader.ReadVal() can be not hex value, so we try parse and on error return int.MinValue
                rsid = try_hex_to_int(xml_reader.read_val())
                if rsid != -2147483648:
                    style.rsid = rsid
            elif local_name == "pPr":
                self._DocxStylesReader__para_pr_reader.read(reader, style.para_pr, style.run_pr)
            elif local_name == "rPr":
                self._DocxStylesReader__run_pr_reader.read(reader, style.run_pr)
            else:
                # All other elements are related to table styles.
                self.read_table_style_element(reader, style)

        # RESILIENCY WORDSNET-22563 The problem occurred because the table style does not have name.
        # We ignored such styles, however MS Word read them normally.
        # It seems styleId and StyleName are interchangeable. So if id is not specified we use name of the style instead id,
        # and if name is not specified we use id instead of name.
        if not stringutil.has_chars(name) and stringutil.has_chars(style_id):
            name = style_id

        # WORDSNET-25354 Do not read styles exceeding maximum allowed count.
        if not styles.has_free_istd():
            return

        if stringutil.has_chars(name):
            set_style_name_and_identifiers(name, styles, is_custom_style, not is_custom_style, True, style)

            # WORDSNET-15791 There is no style id. MS Word reads it okay, so do we now.
            if not stringutil.has_chars(style_id):
                style_id = name

            reader.add_style_id_to_istd_mapping(style_id, style.istd)

        aliases_array = None
        if aliases is not None:
            aliases_array = aliases.split(",")

        # WORDSNET-5506 RK If a style has no name, it will not be properly initialized by the above code,
        # it is better to ignore such style completely.
        if stringutil.has_chars(style.name):
            styles.add_for_load(style, aliases_array)

            unresolvedParts.append(unresolved_style_part)

        if is_default:
            reader.default_styles[int(style.type_)] = style

    @staticmethod
    def set_2007_default_para_pr(paraPr: ParaPr) -> None:
        paraPr.space_after = 200
        paraPr.line_spacing = 276
        paraPr.line_spacing_rule = LineSpacingRule.Multiple

    @staticmethod
    def set_2007_default_run_pr(runPr: RunPr) -> None:
        runPr.complex_name_ascii = ComplexFontName.from_theme(ThemeFontCore.MinorHAnsi)
        runPr.complex_name_other = ComplexFontName.from_theme(ThemeFontCore.MinorHAnsi)
        runPr.complex_name_far_east = ComplexFontName.from_theme(ThemeFontCore.MinorEastAsia)
        runPr.complex_name_bi = ComplexFontName.from_theme(ThemeFontCore.MinorBidi)

        runPr.size = 22
        runPr.size_bi = 22

    @staticmethod
    def set_2013_default_para_pr(paraPr: ParaPr) -> None:
        paraPr.space_after = 160
        paraPr.line_spacing = 259
        paraPr.line_spacing_rule = LineSpacingRule.Multiple