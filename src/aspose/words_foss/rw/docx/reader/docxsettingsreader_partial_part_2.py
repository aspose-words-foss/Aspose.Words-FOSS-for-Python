from __future__ import annotations
from aspose.words_foss.model.nrx import docxdopenum
from aspose.words_foss.model.settings.compatibilityoptions import CompatibilityOptions
from aspose.words_foss.model.settings.mathproperties import MathProperties
from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_parts
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nrx import docxenum
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
else:
    docxenum = _lazy_import(globals(), 'docxenum', 'aspose.words_foss.model.nrx', 'docxenum')


def read_compat(xmlReader: NrxXmlReader, compat: CompatibilityOptions, cInfo: OoxmlComplianceInfo) -> None:
    if _fast_paths.ENABLED:
        if _fast_parts.read_compat(xmlReader, compat, cInfo) is not _fast_paths.DECLINED:
            return
    _read_compat_port(xmlReader, compat, cInfo)

def _read_compat_port(xmlReader: NrxXmlReader, compat: CompatibilityOptions, cInfo: OoxmlComplianceInfo) -> None:
    from aspose.words_foss.rw.docx.reader import docxsettingsreader

    while xmlReader.read_child("compat"):
        name = xmlReader.local_name
        if name == "adjustLineHeightInTable":
            compat.adjust_line_height_in_table = xmlReader.read_bool_val()
        elif name == "alignTablesRowByRow":
            compat.align_tables_row_by_row = xmlReader.read_bool_val()
        elif name == "allowSpaceOfSameStyleInTable":
            compat.allow_space_of_same_style_in_table = xmlReader.read_bool_val()
        elif name == "applyBreakingRules":
            compat.apply_breaking_rules = xmlReader.read_bool_val()
        elif name == "autofitToFirstFixedWidthCell":
            compat.autofit_to_first_fixed_width_cell = xmlReader.read_bool_val()
        elif name == "autoSpaceLikeWord95":
            compat.auto_space_like_word_95 = xmlReader.read_bool_val()
        elif name == "balanceSingleByteDoubleByteWidth":
            compat.balance_single_byte_double_byte_width = xmlReader.read_bool_val()
        elif name == "cachedColBalance":
            compat.cached_col_balance = xmlReader.read_bool_val()
        elif name == "convMailMergeEsc":
            compat.conv_mail_merge_esc = xmlReader.read_bool_val()
        elif name == "displayHangulFixedWidth":
            compat.display_hangul_fixed_width = xmlReader.read_bool_val()
        elif name == "doNotAutofitConstrainedTables":
            compat.do_not_autofit_constrained_tables = xmlReader.read_bool_val()
        elif name == "doNotBreakConstrainedForcedTable":
            compat.do_not_break_constrained_forced_table = xmlReader.read_bool_val()
        elif name == "doNotBreakWrappedTables":
            compat.do_not_break_wrapped_tables = xmlReader.read_bool_val()
        elif name == "doNotExpandShiftReturn":
            compat.do_not_expand_shift_return = xmlReader.read_bool_val()
        elif name == "doNotLeaveBackslashAlone":
            compat.do_not_leave_backslash_alone = xmlReader.read_bool_val()
        elif name == "doNotSnapToGridInCell":
            compat.do_not_snap_to_grid_in_cell = xmlReader.read_bool_val()
        elif name == "doNotSuppressIndentation":
            compat.do_not_suppress_indentation = xmlReader.read_bool_val()
        elif name == "doNotSuppressParagraphBorders":
            compat.do_not_suppress_paragraph_borders = xmlReader.read_bool_val()
        elif name == "doNotUseEastAsianBreakRules":
            compat.do_not_use_east_asian_break_rules = xmlReader.read_bool_val()
        elif name == "doNotUseHTMLParagraphAutoSpacing":
            compat.do_not_use_html_paragraph_auto_spacing = xmlReader.read_bool_val()
        elif name == "doNotUseIndentAsNumberingTabStop":
            compat.do_not_use_indent_as_numbering_tab_stop = xmlReader.read_bool_val()
        elif name == "doNotVertAlignCellWithSp":
            compat.do_not_vert_align_cell_with_sp = xmlReader.read_bool_val()
        elif name == "doNotVertAlignInTxbx":
            compat.do_not_vert_align_in_txbx = xmlReader.read_bool_val()
        elif name == "doNotWrapTextWithPunct":
            compat.do_not_wrap_text_with_punct = xmlReader.read_bool_val()
        elif name == "footnoteLayoutLikeWW8":
            compat.footnote_layout_like_ww_8 = xmlReader.read_bool_val()
        elif name == "forgetLastTabAlignment":
            compat.forget_last_tab_alignment = xmlReader.read_bool_val()
        elif name == "growAutofit":
            compat.grow_autofit = xmlReader.read_bool_val()
        elif name == "layoutRawTableWidth":
            compat.layout_raw_table_width = xmlReader.read_bool_val()
        elif name == "layoutTableRowsApart":
            compat.layout_table_rows_apart = xmlReader.read_bool_val()
        elif name == "lineWrapLikeWord6":
            compat.line_wrap_like_word_6 = xmlReader.read_bool_val()
        elif name == "mwSmallCaps":
            compat.mw_small_caps = xmlReader.read_bool_val()
        elif name == "noColumnBalance":
            compat.no_column_balance = xmlReader.read_bool_val()
        elif name == "noExtraLineSpacing":
            compat.no_extra_line_spacing = xmlReader.read_bool_val()
        elif name == "noLeading":
            compat.no_leading = xmlReader.read_bool_val()
        elif name == "noSpaceRaiseLower":
            compat.no_space_raise_lower = xmlReader.read_bool_val()
        elif name == "noTabHangInd":
            compat.no_tab_hang_ind = xmlReader.read_bool_val()
        elif name == "printBodyTextBeforeHeader":
            compat.print_body_text_before_header = xmlReader.read_bool_val()
        elif name == "printColBlack":
            compat.print_col_black = xmlReader.read_bool_val()
        elif name == "selectFldWithFirstOrLastChar":
            compat.select_fld_with_first_or_last_char = xmlReader.read_bool_val()
        elif name == "shapeLayoutLikeWW8":
            compat.shape_layout_like_ww_8 = xmlReader.read_bool_val()
        elif name == "showBreaksInFrames":
            compat.show_breaks_in_frames = xmlReader.read_bool_val()
        elif name == "spaceForUL":
            compat.space_for_ul = xmlReader.read_bool_val()
        elif name == "spacingInWholePoints":
            compat.spacing_in_whole_points = xmlReader.read_bool_val()
        elif name == "splitPgBreakAndParaMark":
            compat.split_pg_break_and_para_mark = xmlReader.read_bool_val()
        elif name == "subFontBySize":
            compat.sub_font_by_size = xmlReader.read_bool_val()
        elif name == "suppressBottomSpacing":
            compat.suppress_bottom_spacing = xmlReader.read_bool_val()
        elif name == "suppressSpacingAtTopOfPage":
            compat.suppress_spacing_at_top_of_page = xmlReader.read_bool_val()
        elif name == "suppressSpBfAfterPgBrk":
            compat.suppress_sp_bf_after_pg_brk = xmlReader.read_bool_val()
        elif name == "suppressTopSpacing":
            compat.suppress_top_spacing = xmlReader.read_bool_val()
        elif name == "suppressTopSpacingWP":
            compat.suppress_top_spacing_wp = xmlReader.read_bool_val()
        elif name == "swapBordersFacingPages":
            compat.swap_borders_facing_pgs = xmlReader.read_bool_val()
        elif name == "truncateFontHeightsLikeWP6":
            compat.truncate_font_heights_like_wp_6 = xmlReader.read_bool_val()
        elif name == "ulTrailSpace":
            compat.ul_trail_space = xmlReader.read_bool_val()
        elif name == "underlineTabInNumList":
            compat.underline_tab_in_num_list = xmlReader.read_bool_val()
        elif name == "useAltKinsokuLineBreakRules":
            compat.use_alt_kinsoku_line_break_rules = xmlReader.read_bool_val()
        elif name == "useAnsiKerningPairs":
            compat.use_ansi_kerning_pairs = xmlReader.read_bool_val()
        elif name == "useFELayout":
            compat.use_fe_layout = xmlReader.read_bool_val()
        elif name == "useNormalStyleForList":
            compat.use_normal_style_for_list = xmlReader.read_bool_val()
        elif name == "usePrinterMetrics":
            compat.use_printer_metrics = xmlReader.read_bool_val()
        elif name == "useSingleBorderforContiguousCells":
            compat.use_single_borderfor_contiguous_cells = xmlReader.read_bool_val()
        elif name == "useWord2002TableStyleRules":
            compat.use_word_2002_table_style_rules = xmlReader.read_bool_val()
        elif name == "useWord97LineBreakRules":
            compat.use_word_97_line_break_rules = xmlReader.read_bool_val()
        elif name == "wpJustification":
            compat.wp_justification = xmlReader.read_bool_val()
        elif name == "wpSpaceWidth":
            compat.wp_space_width = xmlReader.read_bool_val()
        elif name == "wrapTrailSpaces":
            compat.wrap_trail_spaces = xmlReader.read_bool_val()
        elif name == "compatSetting":
            docxsettingsreader.read_custom_compatibility_setting(compat, xmlReader, cInfo)
        else:
            xmlReader.ignore_element()


def read_math_properties(xmlReader: NrxXmlReader, mathProperties: MathProperties, complianceInfo: OoxmlComplianceInfo) -> None:
    while xmlReader.read_child("mathPr"):
        name = xmlReader.local_name
        if name == "brkBin":
            mathProperties.break_on_binary = docxdopenum.docx_to_math_break_on_binary(xmlReader.read_val())
        elif name == "brkBinSub":
            mathProperties.break_on_binary_subtraction = docxdopenum.docx_to_math_break_on_binary_subtraction(xmlReader.read_val())
        elif name == "defJc":
            mathProperties.default_justification = docxenum.docx_to_math_justification(xmlReader.read_val())
        elif name == "dispDef":
            mathProperties.use_display_math_defaults = xmlReader.read_bool_val()
        elif name == "interSp":
            mathProperties.inter_equation_spacing = xmlReader.read_val_as_twips(complianceInfo)
        elif name == "intLim":
            mathProperties.integral_limit_location = docxenum.docx_to_math_limit_location(xmlReader.read_val())
        elif name == "intraSp":
            mathProperties.intra_equation_spacing = xmlReader.read_val_as_twips(complianceInfo)
        elif name == "lMargin":
            mathProperties.left_margin = xmlReader.read_val_as_twips(complianceInfo)
        elif name == "mathFont":
            mathProperties.default_font = xmlReader.read_val()
        elif name == "naryLim":
            mathProperties.nary_limit_location = docxenum.docx_to_math_limit_location(xmlReader.read_val())
        elif name == "postSp":
            mathProperties.post_paragraph_spacing = xmlReader.read_val_as_twips(complianceInfo)
        elif name == "preSp":
            mathProperties.pre_paragraph_spacing = xmlReader.read_val_as_twips(complianceInfo)
        elif name == "rMargin":
            mathProperties.right_margin = xmlReader.read_val_as_twips(complianceInfo)
        elif name == "smallFrac":
            mathProperties.is_small_fraction = xmlReader.read_bool_val()
        elif name == "wrapIndent":
            mathProperties.wrap_indent = xmlReader.read_val_as_twips(complianceInfo)
        elif name == "wrapRight":
            mathProperties.wrap_right = xmlReader.read_bool_val()
        else:
            xmlReader.ignore_element()