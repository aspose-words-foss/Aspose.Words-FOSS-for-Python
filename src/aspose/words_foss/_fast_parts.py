"""Fast paths of the port's readers of the auxiliary DOCX parts."""
from __future__ import annotations

import re

from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_attrs, _fast_nodes, _fast_styles

_DECLINED = _fast_paths.DECLINED
_next_child = _fast_paths.next_child
_ignore_plain = _fast_paths.ignore_element
_read_string = _fast_paths.read_string
_plain_inner = _fast_paths.plain_inner
_on_element = _fast_styles._on_element
_val = _fast_styles._val
_bool_val = _fast_styles._bool_val
_int_val = _fast_styles._int_val
_HEX8 = _fast_styles._HEX8
_xml_int = _fast_nodes._xml_int
_shared_value = _fast_nodes.shared_value
_pr_ok = _fast_attrs.pr_ok
_set_attr = _fast_attrs.set_attr
_HEX_PAIRS = re.compile(r"(?:[0-9A-Fa-f]{2})*", re.ASCII).fullmatch

_bound = False
_nrx = _p1 = _p2 = _p3 = _dsr = _wsr = _ftr = _core = _ext = _cust = _docxreader = _ffd = None
_HtmlBlock = _HtmlBlockType = _paraattr = _FontInfo = _EmbeddedFontStyle = _AnyXmlReader = None
_hex_to_int = _hex_to_bytes = _hex_to_bytes_reversed = _docx_to_font_family = _xml_to_font_pitch = None
_xml_to_int = _parse_double = _xml_to_date_time = _is_bool_true_false = _parse_bool_true_false = None
_xml_to_version_number = _DocumentSecurity = _propertyname = _streams = _LoadFormat = _docxcontenttype = None
_ViewType = _OoxmlComplianceCore = _DocxRelationshipType = _DocxRelationshipTypes = None
_M_FAMILY: dict = {}
_M_PITCH: dict = {}

_PANOSE = 10
_SIG = 24


def _bind() -> None:
    """Take the port's modules, classes and functions (first call)."""
    global _bound, _nrx, _p1, _p2, _p3, _dsr, _wsr, _ftr, _core, _ext, _cust, _docxreader, _ffd
    global _HtmlBlock, _HtmlBlockType, _paraattr, _FontInfo, _EmbeddedFontStyle, _AnyXmlReader
    global _hex_to_int, _hex_to_bytes, _hex_to_bytes_reversed, _docx_to_font_family, _xml_to_font_pitch
    global _xml_to_int, _parse_double, _xml_to_date_time, _is_bool_true_false, _parse_bool_true_false
    global _xml_to_version_number, _DocumentSecurity, _propertyname, _streams, _LoadFormat, _docxcontenttype
    global _ViewType, _OoxmlComplianceCore, _DocxRelationshipType, _DocxRelationshipTypes, _PANOSE, _SIG
    from dotnet.encoding import streams
    from aspose.foundation.common import formatterpal
    from aspose.foundation.xml.anyxmlreader import AnyXmlReader
    from aspose.words_foss.model.document.loadformat import LoadFormat
    from aspose.words_foss.model.fonts.embeddedfontstyle import EmbeddedFontStyle
    from aspose.words_foss.model.fonts.fontinfo import FontInfo
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.formatting.htmlblock import HtmlBlock
    from aspose.words_foss.model.formatting.htmlblocktype import HtmlBlockType
    from aspose.words_foss.model.nrx import docxcontenttype, nrxxmlutil
    from aspose.words_foss.model.nrx.docxenum import docx_to_font_family
    from aspose.words_foss.model.nrx.docxrelationshiptype import DocxRelationshipType
    from aspose.words_foss.model.nrx.docxrelationshiptypes import DocxRelationshipTypes
    from aspose.words_foss.model.properties import propertyname
    from aspose.words_foss.model.properties.documentsecurity import DocumentSecurity
    from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
    from aspose.words_foss.model.settings.viewtype import ViewType
    from aspose.words_foss.model.styles.styleconvertutil import xml_to_font_pitch
    from aspose.words_foss.rw.docx.reader import (
        docxcorepropertiesreader, docxcustompropertiesreader, docxextentedpropertiesreader, docxfonttablereader,
        docxsettingsreader, docxsettingsreader_partial_part_1, docxsettingsreader_partial_part_2,
        docxsettingsreader_partial_part_3, docxwebsettingsreader, docxreader)
    from aspose.words_foss.rw.factories import fileformatdetector
    from aspose.words_foss.rw.nrx.reader import nrxsettingsreader
    _nrx, _dsr, _wsr, _ftr = nrxsettingsreader, docxsettingsreader, docxwebsettingsreader, docxfonttablereader
    _p1, _p2, _p3 = docxsettingsreader_partial_part_1, docxsettingsreader_partial_part_2, \
        docxsettingsreader_partial_part_3
    _core, _ext, _cust = docxcorepropertiesreader, docxextentedpropertiesreader, docxcustompropertiesreader
    _docxreader, _ffd = docxreader, fileformatdetector
    _HtmlBlock, _HtmlBlockType, _paraattr = HtmlBlock, HtmlBlockType, paraattr
    _FontInfo, _EmbeddedFontStyle, _AnyXmlReader = FontInfo, EmbeddedFontStyle, AnyXmlReader
    _PANOSE, _SIG = FontInfo.PanoseLength, FontInfo.SigLength
    _hex_to_int, _hex_to_bytes = nrxxmlutil.hex_to_int, nrxxmlutil.hex_to_bytes
    _hex_to_bytes_reversed = nrxxmlutil.hex_to_bytes_reversed
    _docx_to_font_family, _xml_to_font_pitch = docx_to_font_family, xml_to_font_pitch
    _xml_to_int, _parse_double, _xml_to_date_time = formatterpal.xml_to_int, formatterpal.parse_double, \
        formatterpal.xml_to_date_time
    _is_bool_true_false, _parse_bool_true_false = formatterpal.is_bool_true_false, formatterpal.parse_bool_true_false
    _xml_to_version_number = nrxxmlutil.xml_to_version_number
    _DocumentSecurity, _propertyname, _streams = DocumentSecurity, propertyname, streams
    _LoadFormat, _docxcontenttype = LoadFormat, docxcontenttype
    _ViewType, _OoxmlComplianceCore = ViewType, OoxmlComplianceCore
    _DocxRelationshipType, _DocxRelationshipTypes = DocxRelationshipType, DocxRelationshipTypes
    _settings_tables()
    _bound = True


def _ok(xml_reader):
    """``_fast_styles._on_element`` after binding this module."""
    if not _bound:
        _bind()
    return _on_element(xml_reader)


def _end_on_last(inner, attrs) -> None:
    """The reader where the port's attribute loop leaves it."""
    if attrs:
        inner._at = len(attrs) - 1
        inner._view = attrs[-1]


def _at(inner, i, a) -> None:
    """The reader on attribute *a* (index *i*), as the port's attribute loop has it there."""
    inner._at = i
    inner._view = a


def _hex(v):
    """``nrxxmlutil.hex_to_int(v)``."""
    if v is not None and _HEX8(v) is not None:
        n = int(v, 16)
        return n - 0x100000000 if n > 0x7FFFFFFF else n
    return _hex_to_int(v)


def _child(inner, xml_reader, parent: str) -> bool:
    """The port's ``xml_reader.read_child(parent)``."""
    if inner is not None:
        return _next_child(inner, parent)
    return xml_reader.read_child(parent)


def _local(inner, xml_reader) -> str:
    return inner._local if inner is not None else xml_reader.local_name


def _rbool(inner, xml_reader) -> bool:
    return _bool_val(inner, xml_reader) if inner is not None else xml_reader.read_bool_val()


def _rint(inner, xml_reader) -> int:
    return _int_val(inner, xml_reader) if inner is not None else xml_reader.read_int_val()


def _rval(inner, xml_reader):
    return _val(inner) if inner is not None else xml_reader.read_val()


def _rstring(inner, xml_reader) -> str:
    """``xml_reader.read_string()`` (``AnyXmlReader.read_string`` -> the ``XmlTextReader``'s)."""
    if inner is not None:
        s = _read_string(inner)
        if s is not _DECLINED:
            return s
    return xml_reader.read_string()


def _rstring_int(inner, xml_reader) -> int:
    """``read_string_as_int()``."""
    s = _rstring(inner, xml_reader)
    n = _xml_int(s) if s else None
    return _xml_to_int(s) if n is None else n


def _special(s: str, is_lpwstr: bool) -> str:
    """The rest of ``AnyXmlReader.read_string_convert_special_characters`` after its ``read_string``."""
    if is_lpwstr:
        s = s.replace("\r", "")
    return s.replace("_x000d_", "\r").replace("_x000D_", "\r").replace("_x000b_", "\v").replace("_x000B_", "\v")


def _put(pr, key, value) -> None:
    """``pr.set_attr(key, value)`` (``_fast_attrs.set_attr`` for a collection it takes)."""
    if _pr_ok(pr):
        _set_attr(pr, key, value)
    else:
        pr.set_attr(key, value)


def _twips(xml_reader, ci):
    """``xml_reader.read_val_as_twips(ci)`` on a child element."""
    v = _fast_nodes.read_val_as_twips(xml_reader, ci)
    return xml_reader._read_val_as_twips_port(ci) if v is _DECLINED else v


def read_rsids(xmlReader, docPr):
    """Fast path of ``nrxsettingsreader.read_rsids``."""
    inner = _ok(xmlReader)
    if inner is None:
        return _DECLINED
    while _next_child(inner, "rsids"):
        local = inner._local
        if local == "rsid":
            v = _val(inner)
            if v:
                docPr.Rsids.add(_hex(v))
        elif local == "rsidRoot":
            v = _val(inner)
            if v:
                docPr.RsidRoot = _hex(v)
    return None


def read_vars(xmlReader, vars):
    """Fast path of ``docxsettingsreader.read_vars``."""
    inner = _ok(xmlReader)
    if inner is None:
        return _DECLINED
    while _next_child(inner, "docVars"):
        local = inner._local
        if local == "docVar":
            name = None
            val = None
            attrs = inner._attrs
            i = -1
            for a in attrs:
                i += 1
                if a.prefix == "xmlns":
                    continue
                n = a.local
                if n == "name":
                    name = a.value
                elif n == "val":
                    val = (a.value.replace("_x000d_", "\r").replace("_x000D_", "\r")
                           .replace("_x000b_", "\v").replace("_x000B_", "\v"))
                else:
                    _at(inner, i, a)
                    xmlReader.warn(_MINOR, _DOCX, n)
            _end_on_last(inner, attrs)
            if name is not None:
                vars.add(name, val)
        elif local == "docVars":
            _dsr.read_vars(xmlReader, vars)
        else:
            xmlReader.ignore_element()
    return None


def read_custom_compatibility_setting(compat, xmlReader, cInfo):
    """Fast path of ``docxsettingsreader.read_custom_compatibility_setting``."""
    inner = _ok(xmlReader)
    if inner is None:
        return _DECLINED
    name = ""
    uri = ""
    val = ""
    attrs = inner._attrs
    i = -1
    for a in attrs:
        i += 1
        if a.prefix == "xmlns":
            continue
        n = a.local
        if n == "name":
            name = a.value
        elif n == "uri":
            uri = a.value
        elif n == "val":
            val = a.value
        else:
            _at(inner, i, a)
            xmlReader.warn(_MINOR, _DOCX, n)
    _end_on_last(inner, attrs)
    cInfo.mark_as_iso_transitional()
    if name == "compatibilityMode":
        compat.msw_version = _OoxmlComplianceInfo.ms_word_version_from_compatibility_mode(val)
    compat.custom_compatibility_settings.add(_CustomCompatibilitySetting(name, uri, val))
    return None


def read_compat(xmlReader, compat, cInfo):
    """Fast path of ``docxsettingsreader_partial_part_2.read_compat``."""
    inner = _ok(xmlReader)
    if inner is None:
        return _DECLINED
    bools = _COMPAT_BOOLS
    while _next_child(inner, "compat"):
        local = inner._local
        option = bools.get(local)
        if option is not None:
            setattr(compat, option, _bool_val(inner, xmlReader))
        elif local == "compatSetting":
            if read_custom_compatibility_setting(compat, xmlReader, cInfo) is _DECLINED:
                _dsr._read_custom_compatibility_setting_port(compat, xmlReader, cInfo)
        else:
            xmlReader.ignore_element()
    return None


_K_BOOL, _K_NOT_BOOL, _K_INT, _K_TWIPS, _K_EXT_BOOL, _K_EXT_INT, _K_NO_WARN = range(7)
_T_DOC, _T_VIEW, _T_HYPH, _T_COMPAT, _T_PROT = range(5)
_SETTINGS: dict = {}
_COMPAT_BOOLS: dict = {}
_MINOR = _DOCX = None
_OoxmlComplianceInfo = _CustomCompatibilitySetting = None


def _settings_tables() -> None:
    """The dispatch tables of the settings reader."""
    global _MINOR, _DOCX, _OoxmlComplianceInfo, _CustomCompatibilitySetting
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
    from aspose.words_foss.model.settings.customcompatibilitysetting import CustomCompatibilitySetting
    _MINOR, _DOCX = WarningType.MinorFormattingLoss, WarningSource.Docx
    _OoxmlComplianceInfo, _CustomCompatibilitySetting = OoxmlComplianceInfo, CustomCompatibilitySetting
    doc_bools = {
        "doNotIncludeSubdocsInStats": "DoNotIncludeSubDocsInStats", "alwaysMergeEmptyNamespace":
        "AlwaysMergeEmptyNamespace", "alwaysShowPlaceholderText": "AlwaysShowPlaceholderText", "embedSystemFonts":
        "EmbedSystemFonts", "printFractionalCharacterWidth": "PrintFractionalCharacterWidth",
        "printPostScriptOverText": "PrintPostScriptOverText", "removePersonalInformation":
        "RemovePersonalInformation", "removeDateAndTime": "RemoveDateAndTime", "showEnvelope": "ShowEnvelope",
        "saveInvalidXml": "SaveInvalidXml", "saveXmlDataOnly": "SaveXmlDataOnly", "showXMLTags": "ShowXmlTags",
        "ignoreMixedContent": "IgnoreMixedContent", "useXSLTWhenSaving": "UseXsltWhenSaving", "printFormsData":
        "PrintFormsData", "embedTrueTypeFonts": "EmbedTrueTypeFonts", "saveSubsetFonts": "SaveSubsetFonts",
        "saveFormsData": "SaveFormsData", "alignBordersAndEdges": "AlignBordersAndEdges",
        "bordersDoNotSurroundHeader": "BordersDoNotSurroundHeader", "bordersDoNotSurroundFooter":
        "BordersDoNotSurroundFooter", "doNotDemarcateInvalidXml": "DoNotUnderlineInvalidXml",
        "doNotEmbedSmartTags": "DoNotEmbedSmartTags", "gutterAtTop": "GutterAtTop", "linkStyles": "LinkStyles",
        "styleLockQFSet": "StyleLockQuickFormatSet", "styleLockTheme": "StyleLockTheme", "trackRevisions":
        "TrackRevisions", "doNotTrackMoves": "DoNotTrackMoves", "doNotTrackFormatting": "DoNotTrackFormatting",
        "evenAndOddHeaders": "EvenAndOddHeaders", "doNotShadeFormData": "DoNotShadeFormData",
        "strictFirstAndLastChars": "StrictFirstAndLastChars", "hideSpellingErrors": "HideSpellingErrors",
        "hideGrammaticalErrors": "HideGrammaticalErrors", "doNotAutoCompressPictures": "DoNotAutoCompressPictures",
        "updateFields": "UpdateFields", "forceUpgrade": "ForceUpgrade"}
    t = {k: (_K_BOOL, _T_DOC, v) for k, v in doc_bools.items()}
    t.update({
        "doNotValidateAgainstSchema": (_K_NOT_BOOL, _T_DOC, "ValidateAgainstSchema"),
        "doNotUseMarginsForDrawingGridOrigin": (_K_NOT_BOOL, _T_DOC, "UseMarginsForDrawingGridOrigin"),
        "noPunctuationKerning": (_K_NOT_BOOL, _T_DOC, "PunctuationKerning"),
        "doNotDisplayPageBoundaries": (_K_BOOL, _T_VIEW, "do_not_display_page_boundaries"),
        "displayBackgroundShape": (_K_BOOL, _T_VIEW, "display_background_shape"),
        "formsDesign": (_K_BOOL, _T_VIEW, "forms_design"),
        "autoFormatOverride": (_K_BOOL, _T_PROT, "auto_format_override"),
        "autoHyphenation": (_K_BOOL, _T_HYPH, "auto_hyphenation"),
        "doNotHyphenateCaps": (_K_NOT_BOOL, _T_HYPH, "hyphenate_caps"),
        "uiCompat97To2003": (_K_BOOL, _T_COMPAT, "ui_compat_97_to_2003"),
        "bookFoldPrintingSheets": (_K_INT, _T_DOC, "BookFoldPrintingSheets"),
        "displayHorizontalDrawingGridEvery": (_K_INT, _T_DOC, "DisplayHorizontalDrawingGridEvery"),
        "displayVerticalDrawingGridEvery": (_K_INT, _T_DOC, "DisplayVerticalDrawingGridEvery"),
        "defaultTabStop": (_K_TWIPS, _T_DOC, "DefaultTabStop"),
        "drawingGridHorizontalSpacing": (_K_TWIPS, _T_DOC, "DrawingGridHorizontalSpacing"),
        "drawingGridVerticalSpacing": (_K_TWIPS, _T_DOC, "DrawingGridVerticalSpacing"),
        "drawingGridHorizontalOrigin": (_K_TWIPS, _T_DOC, "DrawingGridHorizontalOrigin"),
        "drawingGridVerticalOrigin": (_K_TWIPS, _T_DOC, "DrawingGridVerticalOrigin"),
        "chartTrackingRefBased": (_K_EXT_BOOL, _T_DOC, "ChartTrackingRefBased"),
        "discardImageEditingData": (_K_EXT_BOOL, _T_DOC, "DiscardImageEditingData"),
        "defaultImageDpi": (_K_EXT_INT, _T_DOC, "DefaultImageDpi"),
        "clrSchemeMapping": (_K_NO_WARN, None, None), "decimalSymbol": (_K_NO_WARN, None, None),
        "listSeparator": (_K_NO_WARN, None, None), "savePreviewPicture": (_K_NO_WARN, None, None),
    })
    _SETTINGS.update(t)
    _COMPAT_BOOLS.update({
        "adjustLineHeightInTable": "adjust_line_height_in_table", "alignTablesRowByRow": "align_tables_row_by_row",
        "allowSpaceOfSameStyleInTable": "allow_space_of_same_style_in_table", "applyBreakingRules":
        "apply_breaking_rules", "autofitToFirstFixedWidthCell": "autofit_to_first_fixed_width_cell",
        "autoSpaceLikeWord95": "auto_space_like_word_95", "balanceSingleByteDoubleByteWidth":
        "balance_single_byte_double_byte_width", "cachedColBalance": "cached_col_balance", "convMailMergeEsc":
        "conv_mail_merge_esc", "displayHangulFixedWidth": "display_hangul_fixed_width",
        "doNotAutofitConstrainedTables": "do_not_autofit_constrained_tables", "doNotBreakConstrainedForcedTable":
        "do_not_break_constrained_forced_table", "doNotBreakWrappedTables": "do_not_break_wrapped_tables",
        "doNotExpandShiftReturn": "do_not_expand_shift_return", "doNotLeaveBackslashAlone":
        "do_not_leave_backslash_alone", "doNotSnapToGridInCell": "do_not_snap_to_grid_in_cell",
        "doNotSuppressIndentation": "do_not_suppress_indentation", "doNotSuppressParagraphBorders":
        "do_not_suppress_paragraph_borders", "doNotUseEastAsianBreakRules": "do_not_use_east_asian_break_rules",
        "doNotUseHTMLParagraphAutoSpacing": "do_not_use_html_paragraph_auto_spacing",
        "doNotUseIndentAsNumberingTabStop": "do_not_use_indent_as_numbering_tab_stop", "doNotVertAlignCellWithSp":
        "do_not_vert_align_cell_with_sp", "doNotVertAlignInTxbx": "do_not_vert_align_in_txbx",
        "doNotWrapTextWithPunct": "do_not_wrap_text_with_punct", "footnoteLayoutLikeWW8": "footnote_layout_like_ww_8",
        "forgetLastTabAlignment": "forget_last_tab_alignment", "growAutofit": "grow_autofit", "layoutRawTableWidth":
        "layout_raw_table_width", "layoutTableRowsApart": "layout_table_rows_apart", "lineWrapLikeWord6":
        "line_wrap_like_word_6", "mwSmallCaps": "mw_small_caps", "noColumnBalance": "no_column_balance",
        "noExtraLineSpacing": "no_extra_line_spacing", "noLeading": "no_leading", "noSpaceRaiseLower":
        "no_space_raise_lower", "noTabHangInd": "no_tab_hang_ind", "printBodyTextBeforeHeader":
        "print_body_text_before_header", "printColBlack": "print_col_black", "selectFldWithFirstOrLastChar":
        "select_fld_with_first_or_last_char", "shapeLayoutLikeWW8": "shape_layout_like_ww_8", "showBreaksInFrames":
        "show_breaks_in_frames", "spaceForUL": "space_for_ul", "spacingInWholePoints": "spacing_in_whole_points",
        "splitPgBreakAndParaMark": "split_pg_break_and_para_mark", "subFontBySize": "sub_font_by_size",
        "suppressBottomSpacing": "suppress_bottom_spacing", "suppressSpacingAtTopOfPage":
        "suppress_spacing_at_top_of_page", "suppressSpBfAfterPgBrk": "suppress_sp_bf_after_pg_brk",
        "suppressTopSpacing": "suppress_top_spacing", "suppressTopSpacingWP": "suppress_top_spacing_wp",
        "swapBordersFacingPages": "swap_borders_facing_pgs", "truncateFontHeightsLikeWP6":
        "truncate_font_heights_like_wp_6", "ulTrailSpace": "ul_trail_space", "underlineTabInNumList":
        "underline_tab_in_num_list", "useAltKinsokuLineBreakRules": "use_alt_kinsoku_line_break_rules",
        "useAnsiKerningPairs": "use_ansi_kerning_pairs", "useFELayout": "use_fe_layout", "useNormalStyleForList":
        "use_normal_style_for_list", "usePrinterMetrics": "use_printer_metrics",
        "useSingleBorderforContiguousCells": "use_single_borderfor_contiguous_cells", "useWord2002TableStyleRules":
        "use_word_2002_table_style_rules", "useWord97LineBreakRules": "use_word_97_line_break_rules",
        "wpJustification": "wp_justification", "wpSpaceWidth": "wp_space_width", "wrapTrailSpaces":
        "wrap_trail_spaces"})


def _settings_other(local, reader, xmlReader, doc, docPr, viewOptions, compat, hyphenationOptions,
                    complianceInfo) -> None:
    """The port's branches of the settings reader for the children not in ``_SETTINGS``."""
    p3 = _p3
    if local == "writeProtection":
        _dsr.read_write_protection(xmlReader, docPr, reader.compliance_info)
    elif local in ("bookFoldPrinting", "bookFoldRevPrinting", "mirrorMargins", "printTwoOnOne"):
        _nrx.read_multiple_pages_type(reader, docPr)
    elif local == "saveThroughXslt":
        docPr.SaveThroughXslt = reader.get_relationship_target(xmlReader.read_id())
    elif local == "view":
        viewOptions.view_type = p3.docx_to_view_type(xmlReader.read_val())
    elif local == "zoom":
        _dsr.read_zoom(xmlReader, viewOptions)
    elif local == "proofState":
        _dsr.read_proof_state(xmlReader, docPr)
    elif local == "attachedTemplate":
        docPr.AttachedTemplate = reader.get_relationship_target(xmlReader.read_id())
    elif local == "documentType":
        docPr.DocumentType = p3.docx_to_auto_format_document_type(xmlReader.read_val())
    elif local == "mailMerge":
        from aspose.words_foss.rw.docx.reader import docxreaderfactory
        docxreaderfactory.mail_merge_pr_reader().read(reader, docPr.MailMergeSettings)
    elif local == "mathPr":
        p3.read_math_properties(xmlReader, docPr.MathProperties, complianceInfo)
    elif local == "stylePaneFormatFilter":
        el_value = xmlReader.read_val()
        if el_value is not None and len(el_value) > 0:
            docPr.StylePaneFormatFilterSettings.data = _hex_to_int(el_value)
        docPr.StylePaneFormatFilterSettings = p3.StylePaneFormatFilterSettings(
            docPr.StylePaneFormatFilterSettings.data)
        _dsr.read_style_pane_format_filter_settings(
            xmlReader, docPr.StylePaneFormatFilterSettings, xmlReader.compliance_info)
    elif local == "stylePaneSortMethod":
        docPr.StylePaneSortMethod = p3.docx_to_style_pane_sort_method(xmlReader.read_val(), reader.compliance_info)
    elif local == "documentProtection":
        _dsr.read_document_protection(xmlReader, docPr.DocumentProtection, reader.compliance_info)
    elif local == "consecutiveHyphenLimit":
        hyphenationOptions.set_consecutive_hyphen_limit_safe(xmlReader.read_int_val())
    elif local == "hyphenationZone":
        hyphenationOptions.set_hyphenation_zone_safe(xmlReader.read_val_as_twips(complianceInfo))
    elif local == "characterSpacingControl":
        docPr.CharacterSpacingType = p3.docx_to_kinsoku_justification(xmlReader.read_val())
    elif local == "noLineBreaksAfter":
        docPr.NoLineBreaksAfter = _dsr.read_no_line_breaks(xmlReader, docPr)
    elif local == "noLineBreaksBefore":
        docPr.NoLineBreaksBefore = _dsr.read_no_line_breaks(xmlReader, docPr)
    elif local in ("footnotePr", "endnotePr"):
        p3.read_footnote_pr(reader, xmlReader.local_name, docPr.FootnotePr)
    elif local == "compat":
        p3.read_compat(xmlReader, compat, reader.compliance_info)
    elif local == "docVars":
        _dsr.read_vars(xmlReader, doc.variables)
    elif local == "revisionView":
        _dsr.read_revision_view(xmlReader, docPr)
    elif local == "themeFontLang":
        _dsr.read_theme_font_lang(xmlReader, docPr.ThemeFontLanguages)
    elif local == "attachedSchema":
        docPr.XmlSchemaReferences.add(xmlReader.read_val(), None)
    elif local == "schemaLibrary":
        _dsr.read_attached_schema_library(xmlReader, docPr)
    elif local in ("shapeDefaults", "hdrShapeDefaults"):
        from aspose.words_foss.rw.nrx.reader import nrxshapedefaultsreader
        nrxshapedefaultsreader.read(xmlReader, reader.ConnectorRules)
    elif local == "clickAndTypeStyle":
        reader.ClickAndTypeStyleId = xmlReader.read_val()
    elif local == "defaultTableStyle":
        reader.DefaultTableStyleId = xmlReader.read_val()
    elif local == "docId":
        if xmlReader.namespace_uri == p3.DocxNamespaces.get_namespace(
                p3.DocxNamespace.W15Markup, complianceInfo.compliance == p3.OoxmlComplianceCore.IsoStrict):
            complianceInfo.is_docx_extensions = True
            docPr.DocumentSetId = xmlReader.read_val()
        elif xmlReader.namespace_uri == p3.DocxNamespaces.get_namespace(
                p3.DocxNamespace.W14Markup, complianceInfo.compliance == p3.OoxmlComplianceCore.IsoStrict):
            complianceInfo.is_docx_extensions = True
            docPr.DocId = xmlReader.read_val()
        else:
            xmlReader.ignore_element()
    elif local == "rsids":
        _nrx.read_rsids(xmlReader, docPr)
    else:
        xmlReader.ignore_element()


def read_settings(reader):
    """Fast path of ``docxsettingsreader_partial_part_3.read``."""
    if not _bound:
        _bind()
    xmlReader = reader.switch_to_part_reader_by_rel_type(reader.rel_types.settings)
    if xmlReader is None:
        return None
    doc = reader.document
    docPr = doc.doc_pr
    viewOptions = docPr.ViewOptions
    compat = docPr.CompatibilityOptions
    hyphenationOptions = docPr.HyphenationOptions
    complianceInfo = reader.compliance_info
    docPr.PunctuationKerning = True
    viewOptions.view_type = _ViewType.PageLayout
    inner = _on_element(xmlReader)
    table = _SETTINGS
    while _child(inner, xmlReader, "settings"):
        local = _local(inner, xmlReader)
        spec = table.get(local)
        if spec is None:
            _settings_other(local, reader, xmlReader, doc, docPr, viewOptions, compat, hyphenationOptions,
                            complianceInfo)
            continue
        kind, target, field = spec
        if kind == _K_NO_WARN:
            xmlReader.ignore_element_no_warn()
            continue
        if kind == _K_EXT_BOOL or kind == _K_EXT_INT:
            complianceInfo.is_docx_extensions = True
        if kind == _K_BOOL or kind == _K_EXT_BOOL:
            value = _rbool(inner, xmlReader)
        elif kind == _K_NOT_BOOL:
            value = not _rbool(inner, xmlReader)
        elif kind == _K_INT or kind == _K_EXT_INT:
            value = _rint(inner, xmlReader)
        else:
            value = _twips(xmlReader, complianceInfo) if inner is not None else \
                xmlReader.read_val_as_twips(complianceInfo)
        if target == _T_DOC:
            setattr(docPr, field, value)
        elif target == _T_VIEW:
            setattr(viewOptions, field, value)
        elif target == _T_HYPH:
            setattr(hyphenationOptions, field, value)
        elif target == _T_COMPAT:
            setattr(compat, field, value)
        else:
            setattr(docPr.DocumentProtection, field, value)
    reader.restore_part_reader()
    return None


def read_web_settings(reader):
    """Fast path of ``docxwebsettingsreader.read``."""
    if not _bound:
        _bind()
    w = _wsr
    xml_reader = reader.switch_to_part_reader_by_rel_type(reader.rel_types.web_settings)
    if xml_reader is None:
        return None
    doc = reader.document
    doc_pr = doc.doc_pr
    inner = _on_element(xml_reader)
    bools = _WEB_BOOLS
    while _child(inner, xml_reader, "webSettings"):
        local = _local(inner, xml_reader)
        field = bools.get(local)
        if field is not None:
            setattr(doc_pr, field, _rbool(inner, xml_reader))
        elif local == "divs":
            _nrx.read_divs(reader)
        elif local == "encoding":
            doc_pr.WebPageEncoding = _rval(inner, xml_reader)
        elif local == "optimizeForBrowser":
            doc_pr.OptimizeForBrowser = _rbool(inner, xml_reader)
            if inner is None:
                while xml_reader.move_to_next_attribute():
                    if xml_reader.local_name == "target":
                        reader.compliance_info.mark_as_iso_transitional()
                        doc_pr.WebTarget = w.docxdopenum.docx_to_web_target(xml_reader.value)
            else:
                attrs = inner._attrs
                i = -1
                for a in attrs:
                    i += 1
                    if a.prefix != "xmlns" and a.local == "target":
                        _at(inner, i, a)
                        reader.compliance_info.mark_as_iso_transitional()
                        doc_pr.WebTarget = w.docxdopenum.docx_to_web_target(a.value)
                _end_on_last(inner, attrs)
        elif local == "pixelsPerInch":
            doc_pr.PixelsPerInch = _rint(inner, xml_reader)
        elif local == "targetScreenSz":
            doc_pr.TargetScreenSize = w.styleconvertutil.xml_to_screen_size(_rval(inner, xml_reader))
        elif local == "frameset":
            frameset = w.Frameset()
            frameset.frameset_border_type = w.FramesetBorderType.Raised
            doc.frameset = frameset
            w.nrxframesetreader.read(reader, frameset, True)
        else:
            xml_reader.ignore_element()
    reader.restore_part_reader()
    return None


_WEB_BOOLS = {"relyOnVML": "RelyOnVml", "allowPNG": "AllowPng", "doNotRelyOnCSS": "DoNotRelyOnCss",
              "doNotSaveAsSingleFile": "DoNotSaveWebPagesAsSingleFile", "doNotOrganizeInFolder":
              "DoNotOrganizeInFolder", "doNotUseLongFileNames": "DoNotUseLongFileNames"}


def read_divs(reader, parentId):
    """Fast path of ``nrxsettingsreader.read_divs(reader[, parentId])``."""
    xml_reader = reader.xml_reader
    inner = _ok(xml_reader)
    if inner is None or reader.load_options.skip_formatting:
        return _DECLINED
    if parentId is ...:
        parentId = 0
    tag_name = inner._local
    while _next_child(inner, tag_name):
        if inner._local == "div":
            v = None
            for a in inner._attrs:
                if a.local == "id":
                    v = a.value
                    break
            if v is None:
                block_id = -1
            else:
                block_id = _xml_int(v)
                if block_id is None:
                    block_id = xml_reader.read_int_attribute("id", -1)
            html_block = _HtmlBlock(block_id)
            html_block.parent_id = parentId
            _nrx.read_div(reader, html_block)
            html_block.refine()
            reader.document.html_block_collection.add(html_block)
        else:
            xml_reader.ignore_element()
    return None


_DIV_MARGINS: dict = {}
_DIV_BORDERS: dict = {}


def _div_tables() -> None:
    p = _paraattr
    _DIV_MARGINS.update({"marLeft": p.HtmlMarginLeft, "marRight": p.HtmlMarginRight, "marTop": p.HtmlMarginTop,
                         "marBottom": p.HtmlMarginBottom})
    _DIV_BORDERS.update({"top": p.BorderTop, "bottom": p.BorderBottom, "left": p.BorderLeft,
                         "right": p.BorderRight})


def read_div(reader, htmlBlock):
    """Fast path of ``nrxsettingsreader.read_div``."""
    xml_reader = reader.xml_reader
    inner = _ok(xml_reader)
    if inner is None:
        return _DECLINED
    if not _DIV_MARGINS:
        _div_tables()
    compliance_info = reader.compliance_info
    margins = _DIV_MARGINS
    while _next_child(inner, "div"):
        local = inner._local
        key = margins.get(local)
        if key is not None:
            pr = htmlBlock.para_pr
            _put(pr, key, _twips(xml_reader, compliance_info))
        elif local == "bodyDiv":
            htmlBlock.html_block_type = _HtmlBlockType.Body
        elif local == "divBdr":
            _nrx.read_borders(reader, htmlBlock)
        elif local == "divsChild":
            _nrx.read_divs(reader, htmlBlock.id)
        elif local == "blockQuote":
            htmlBlock.html_block_type = _HtmlBlockType.BlockQuote
        else:
            xml_reader.ignore_element()
    return None


def read_div_borders(reader, htmlBlock):
    """Fast path of ``nrxsettingsreader.read_borders``."""
    xml_reader = reader.xml_reader
    inner = _ok(xml_reader)
    if inner is None:
        return _DECLINED
    if not _DIV_MARGINS:
        _div_tables()
    borders = _DIV_BORDERS
    while _next_child(inner, "divBdr"):
        key = borders.get(inner._local)
        if key is None:
            xml_reader.ignore_element()
            continue
        pr = htmlBlock.para_pr
        border = _fast_nodes.read_border(xml_reader)
        if border is None:
            border = xml_reader._read_border_port()
        _put(pr, key, border)
    return None


def read_font_table(reader):
    """Fast path of ``docxfonttablereader.read``."""
    if not _bound:
        _bind()
    if reader.load_options.skip_formatting:
        return None
    xml_reader = reader.switch_to_part_reader_by_rel_type(reader.rel_types.font_table)
    if xml_reader is None:
        return None
    font_infos = reader.document.font_infos
    inner = _on_element(xml_reader)
    while _child(inner, xml_reader, "fonts"):
        if _local(inner, xml_reader) == "font":
            font_infos.merge(_ftr.read_font(reader))
        else:
            xml_reader.ignore_element()
    reader.restore_part_reader()
    return None


def _sig(inner, xml_reader, sig, attrs) -> None:
    """The port's attribute loop of ``w:sig``."""
    i = -1
    for a in attrs:
        i += 1
        if a.prefix == "xmlns":
            continue
        start = _SIG_OFFSETS.get(a.local)
        if start is None:
            continue
        v = a.value
        k = len(v) >> 1
        if _HEX_PAIRS(v) is not None and 0 <= start and start + k <= len(sig):
            j = start + k - 1
            for p in range(0, len(v), 2):
                sig[j] = int(v[p:p + 2], 16)
                j -= 1
        else:
            _at(inner, i, a)
            _hex_to_bytes_reversed(v, sig, start)
    _end_on_last(inner, attrs)


_SIG_OFFSETS = {"usb0": 0, "usb1": 4, "usb2": 8, "usb3": 12, "csb0": 16, "csb1": 20}
_EMBED: dict = {}


def read_font(reader):
    """Fast path of ``docxfonttablereader.read_font``."""
    xml_reader = reader.xml_reader
    inner = _ok(xml_reader)
    if inner is None:
        return _DECLINED
    if not _EMBED:
        s = _EmbeddedFontStyle
        _EMBED.update({"embedRegular": s.Regular, "embedBold": s.Bold, "embedItalic": s.Italic,
                       "embedBoldItalic": s.BoldItalic})
    name = ""
    for a in inner._attrs:
        if a.local == "name":
            name = a.value
            break
    font_info = _FontInfo(name)
    while _next_child(inner, "font"):
        local = inner._local
        if local == "sig":
            sig = [0] * _SIG
            font_info.sig = sig
            _sig(inner, xml_reader, font_info.sig, inner._attrs)
        elif local == "charset":
            charset = _val(inner)
            if charset:
                font_info.charset = _hex(charset.replace("x", ""))
            else:
                charset = ""
                for a in inner._attrs:
                    if a.local == "characterSet":
                        charset = a.value
                        break
                if charset:
                    font_info.iana_charset = charset
                    reader.compliance_info.mark_as_iso_transitional()
        elif local == "family":
            font_info.family = _shared_value(_M_FAMILY, _docx_to_font_family, _val(inner))
        elif local == "pitch":
            font_info.pitch = _shared_value(_M_PITCH, _xml_to_font_pitch, _val(inner))
        elif local == "panose1":
            panose = _val(inner)
            if panose:
                if _HEX_PAIRS(panose) is not None:
                    array = list(bytes.fromhex(panose))
                    if len(array) != _PANOSE:
                        array = (array + [0] * _PANOSE)[:_PANOSE]
                    font_info.panose = array
                else:
                    font_info.panose = _hex_to_bytes(panose, _PANOSE)
        elif local == "altName":
            alt_name = _val(inner)
            if alt_name:
                font_info.alt_name = alt_name
        elif local == "notTrueType":
            font_info.is_true_type = not _bool_val(inner, xml_reader)
        else:
            style = _EMBED.get(local)
            if style is not None:
                _ftr.add_embedded_data_to_font_info(reader, xml_reader, font_info, style)
            else:
                xml_reader.ignore_element()
    return font_info


def read_core_properties(reader):
    """Fast path of ``docxcorepropertiesreader.read``."""
    if not _bound:
        _bind()
    xml_reader = reader.create_package_child_part_reader(reader.rel_types.core_properties)
    if xml_reader is None:
        return None
    props = reader.document.built_in_document_properties
    inner = _on_element(xml_reader)
    strings = _CORE_STRINGS
    while _child(inner, xml_reader, "coreProperties"):
        local = _local(inner, xml_reader)
        field = strings.get(local)
        if field is not None:
            setattr(props, field, _rstring(inner, xml_reader))
        elif local == "created":
            props.created_time = _xml_to_date_time(_rstring(inner, xml_reader))
        elif local == "modified":
            props.last_saved_time = _xml_to_date_time(_rstring(inner, xml_reader))
        elif local == "revision":
            props.revision_number = _rstring_int(inner, xml_reader)
        elif local == "title":
            props.title = _special(_rstring(inner, xml_reader), False)
        elif local == "description":
            props.comments = _special(_rstring(inner, xml_reader), False)
        elif local == "lastPrinted":
            props.last_printed = _xml_to_date_time(_rstring(inner, xml_reader))
        elif local == "keywords":
            _core.parse_keywords(props, xml_reader)
        elif local == "language":
            s = _rstring(inner, xml_reader)
            props[_propertyname.Language].value = s
        elif local == "version":
            s = _rstring(inner, xml_reader)
            props[_propertyname.DocVersion].value = s
        else:
            xml_reader.ignore_element()
    return None


_CORE_STRINGS = {"subject": "subject", "creator": "author", "lastModifiedBy": "last_saved_by",
                 "category": "category", "contentStatus": "content_status", "contentType": "content_type"}

_E_STRING, _E_INT, _E_PASS = range(3)
_EXT = {"Template": (_E_STRING, "template"), "Pages": (_E_INT, "pages"), "Words": (_E_INT, "words"),
        "Characters": (_E_INT, "characters"), "Application": (_E_STRING, "name_of_application"),
        "Lines": (_E_INT, "lines"), "Paragraphs": (_E_INT, "paragraphs"), "Manager": (_E_STRING, "manager"),
        "Company": (_E_STRING, "company"), "CharactersWithSpaces": (_E_INT, "characters_with_spaces"),
        "HyperlinkBase": (_E_STRING, "hyperlink_base"), "LinksUpToDate": (_E_PASS, None),
        "HLinks": (_E_PASS, None), "DigSig": (_E_PASS, None)}


def read_extended_properties(reader):
    """Fast path of ``docxextentedpropertiesreader.read``."""
    if not _bound:
        _bind()
    xml_reader = reader.create_package_child_part_reader(reader.rel_types.extended_properties)
    if xml_reader is None:
        return None
    props = reader.document.built_in_document_properties
    inner = _on_element(xml_reader)
    table = _EXT
    flags = (_propertyname.ScaleCrop, _propertyname.SharedDoc, _propertyname.HyperlinksChanged)
    while _child(inner, xml_reader, "Properties"):
        name = _local(inner, xml_reader)
        spec = table.get(name)
        if spec is not None:
            kind, field = spec
            if kind == _E_INT:
                setattr(props, field, _rstring_int(inner, xml_reader))
            elif kind == _E_STRING:
                setattr(props, field, _rstring(inner, xml_reader))
        elif name == "TotalTime":
            props.set_total_editing_time_safe(_rstring_int(inner, xml_reader))
        elif name == "DocSecurity":
            props.security = _DocumentSecurity(_rstring_int(inner, xml_reader))
        elif name == "AppVersion":
            props.version = _xml_to_version_number(_rstring(inner, xml_reader))
        elif name in flags:
            val = _rstring(inner, xml_reader)
            if _is_bool_true_false(val):
                props.set_property(xml_reader.local_name, _parse_bool_true_false(val))
        elif name == "HeadingPairs":
            props.heading_pairs = _ext.read_heading_pairs(xml_reader)
        elif name == "TitlesOfParts":
            props.titles_of_parts = _ext.read_titles_of_parts(xml_reader)
        else:
            xml_reader.ignore_element()
    return None


def read_custom_properties(reader):
    """Fast path of ``docxcustompropertiesreader.read``."""
    if not _bound:
        _bind()
    xml_reader = reader.create_package_child_part_reader(reader.rel_types.custom_properties)
    if xml_reader is None and reader.document.compliance_info.compliance == _OoxmlComplianceCore.IsoStrict:
        xml_reader = reader.create_package_child_part_reader(
            _DocxRelationshipTypes.get_type(_DocxRelationshipType.CustomProperties, False))
    if xml_reader is None:
        return None
    props = reader.document.custom_document_properties
    inner = _on_element(xml_reader)
    while _child(inner, xml_reader, "Properties"):
        if _local(inner, xml_reader) == "property":
            _cust.read_property(props, xml_reader)
        else:
            xml_reader.ignore_element()
    return None


def read_custom_property(props, xmlReader):
    """Fast path of ``docxcustompropertiesreader.read_property``."""
    inner = _ok(xmlReader)
    if inner is None:
        return _DECLINED
    name = None
    link_target = None
    attrs = inner._attrs
    for a in attrs:
        if a.prefix == "xmlns":
            continue
        n = a.local
        if n == "name":
            name = a.value
        elif n == "linkTarget":
            link_target = a.value
    _end_on_last(inner, attrs)
    if not name:
        return None
    while _next_child(inner, "property"):
        prop = None
        kind = inner._local
        if kind == "lpwstr":
            prop = props.add_safe(name, _special(_rstring(inner, xmlReader), True))
        elif kind == "i4":
            prop = props.add_safe(name, _rstring_int(inner, xmlReader))
        elif kind == "bool":
            value = _rstring(inner, xmlReader)
            props.add_safe(name, True if value in ("true", "t") else False if value in ("false", "f") else False)
        elif kind == "r8":
            prop = props.add_safe(name, _parse_double(_rstring(inner, xmlReader)))
        elif kind == "filetime":
            props.add_safe(name, _xml_to_date_time(_rstring(inner, xmlReader)))
        else:
            xmlReader.ignore_element()
        if link_target and prop is not None:
            prop.link_target = link_target
    return None


def contains_relationship_of_type(relsStream, relType):
    """Fast path of ``DocxReader.contains_relationship_of_type``."""
    if not _bound:
        _bind()
    reader = _AnyXmlReader(relsStream)
    inner = _plain_inner(reader)
    if inner is None:
        return _DECLINED
    while _next_child(inner, "Relationships"):
        if inner._local == "Relationship":
            value = ""
            for a in inner._attrs:
                if a.local == "Type":
                    value = a.value
                    break
            if value == relType:
                return True
        else:
            _ignore_plain(inner)
    return False


def detect_load_format(contentTypesStream):
    """Fast path of ``DocxReader.detect_load_format``."""
    if not _bound:
        _bind()
    reader = _AnyXmlReader(contentTypesStream)
    inner = _plain_inner(reader)
    if inner is None:
        return _DECLINED
    ct = _docxcontenttype
    while _next_child(inner, "Types"):
        local = inner._local
        if local == "Default" or local == "Override":
            content_type = ""
            for a in inner._attrs:
                if a.local == "ContentType":
                    content_type = a.value
                    break
            if content_type == ct.Document:
                return _LoadFormat.Docx
            if content_type == ct.DocumentMacroEnabled:
                return _LoadFormat.Docm
            if content_type == ct.Template:
                return _LoadFormat.Dotx
            if content_type == ct.TemplateMacroEnabled:
                return _LoadFormat.Dotm
        else:
            _ignore_plain(inner)
    return _LoadFormat.Unknown


def get_name_of_application(relsStream):
    """Fast path of ``FileFormatDetector.get_name_of_application``."""
    if not _bound:
        _bind()
    if _streams.length(relsStream) > 0:
        reader = _AnyXmlReader(relsStream)
        inner = _plain_inner(reader)
        if inner is None:
            return _DECLINED
        while _next_child(inner, "Properties"):
            if inner._local == "Application":
                s = _read_string(inner)
                return reader.read_string() if s is _DECLINED else s
            _ignore_plain(inner)
    return ""
