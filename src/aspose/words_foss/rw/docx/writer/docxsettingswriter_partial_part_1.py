from __future__ import annotations
from aspose.words_foss.model.settings.compatibilityoptions import CompatibilityOptions
from aspose.words_foss.model.settings.documentprotection import DocumentProtection
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from aspose.words_foss.model.settings.viewoptions import ViewOptions
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.rw.nrx.writer.docxbuilder import DocxBuilder
    from aspose.words_foss.model.nrx.docxdopenum import protection_type_to_docx
    from aspose.words_foss.model.nrx.docxdopenum import zoom_type_to_docx
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
    from aspose.words_foss.model.settings.passwordhash import PasswordHash
    from aspose.words_foss.model.document.protectiontype import ProtectionType
    from aspose.words_foss.model.settings.writeprotection import WriteProtection
    from aspose.words_foss.model.settings.zoomtype import ZoomType
else:
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    protection_type_to_docx = _lazy_import(globals(), 'protection_type_to_docx', 'aspose.words_foss.model.nrx.docxdopenum', 'protection_type_to_docx')
    zoom_type_to_docx = _lazy_import(globals(), 'zoom_type_to_docx', 'aspose.words_foss.model.nrx.docxdopenum', 'zoom_type_to_docx')
    PasswordHash = _lazy_import(globals(), 'PasswordHash', 'aspose.words_foss.model.settings.passwordhash', 'PasswordHash')
    ProtectionType = _lazy_import(globals(), 'ProtectionType', 'aspose.words_foss.model.document.protectiontype', 'ProtectionType')
    ZoomType = _lazy_import(globals(), 'ZoomType', 'aspose.words_foss.model.settings.zoomtype', 'ZoomType')


def write_clr_scheme_mapping(builder: DocxBuilder) -> None:
    # Write the same default values as MS Word does.
    # Valid values of attributes are listed in 2.18.12 section in DOCX spec.
    builder.start_element("w:clrSchemeMapping")

    builder.write_attribute("w:bg1", "light1")
    builder.write_attribute("w:t1", "dark1")
    builder.write_attribute("w:bg2", "light2")
    builder.write_attribute("w:t2", "dark2")
    builder.write_attribute("w:accent1", "accent1")
    builder.write_attribute("w:accent2", "accent2")
    builder.write_attribute("w:accent3", "accent3")
    builder.write_attribute("w:accent4", "accent4")
    builder.write_attribute("w:accent5", "accent5")
    builder.write_attribute("w:accent6", "accent6")
    builder.write_attribute("w:hyperlink", "hyperlink")
    builder.write_attribute("w:followedHyperlink", "followedHyperlink")

    builder.end_element()


def write_compat(co: CompatibilityOptions, builder: NrxXmlBuilder, compliance: OoxmlComplianceCore) -> None:
    builder.start_element("w:compat")

    if compliance == OoxmlComplianceCore.IsoStrict:
        builder.write_val_if_true("w:spaceForUL", co.space_for_ul)
        builder.write_val_if_true("w:balanceSingleByteDoubleByteWidth", co.balance_single_byte_double_byte_width)
        builder.write_val_if_true("w:doNotLeaveBackslashAlone", co.do_not_leave_backslash_alone)
        builder.write_val_if_true("w:ulTrailSpace", co.ul_trail_space)
        builder.write_val_if_true("w:doNotExpandShiftReturn", co.do_not_expand_shift_return)
        builder.write_val_if_true("w:adjustLineHeightInTable", co.adjust_line_height_in_table)
        builder.write_val_if_true("w:applyBreakingRules", co.apply_breaking_rules)
    else:
        builder.write_val_if_true("w:useSingleBorderforContiguousCells", co.use_single_borderfor_contiguous_cells)
        builder.write_val_if_true("w:wpJustification", co.wp_justification)
        builder.write_val_if_true("w:noTabHangInd", co.no_tab_hang_ind)
        builder.write_val_if_true("w:noLeading", co.no_leading)
        builder.write_val_if_true("w:spaceForUL", co.space_for_ul)
        builder.write_val_if_true("w:noColumnBalance", co.no_column_balance)
        builder.write_val_if_true("w:balanceSingleByteDoubleByteWidth", co.balance_single_byte_double_byte_width)
        builder.write_val_if_true("w:noExtraLineSpacing", co.no_extra_line_spacing)
        builder.write_val_if_true("w:doNotLeaveBackslashAlone", co.do_not_leave_backslash_alone)
        builder.write_val_if_true("w:ulTrailSpace", co.ul_trail_space)
        builder.write_val_if_true("w:doNotExpandShiftReturn", co.do_not_expand_shift_return)
        builder.write_val_if_true("w:spacingInWholePoints", co.spacing_in_whole_points)
        builder.write_val_if_true("w:lineWrapLikeWord6", co.line_wrap_like_word_6)
        builder.write_val_if_true("w:printBodyTextBeforeHeader", co.print_body_text_before_header)
        builder.write_val_if_true("w:printColBlack", co.print_col_black)
        builder.write_val_if_true("w:showBreaksInFrames", co.show_breaks_in_frames)
        builder.write_val_if_true("w:subFontBySize", co.sub_font_by_size)
        builder.write_val_if_true("w:suppressBottomSpacing", co.suppress_bottom_spacing)
        builder.write_val_if_true("w:suppressTopSpacing", co.suppress_top_spacing)
        builder.write_val_if_true("w:suppressSpacingAtTopOfPage", co.suppress_spacing_at_top_of_page)
        builder.write_val_if_true("w:suppressTopSpacingWP", co.suppress_top_spacing_wp)
        builder.write_val_if_true("w:suppressSpBfAfterPgBrk", co.suppress_sp_bf_after_pg_brk)
        builder.write_val_if_true("w:swapBordersFacingPages", co.swap_borders_facing_pgs)
        builder.write_val_if_true("w:convMailMergeEsc", co.conv_mail_merge_esc)
        builder.write_val_if_true("w:truncateFontHeightsLikeWP6", co.truncate_font_heights_like_wp_6)
        builder.write_val_if_true("w:mwSmallCaps", co.mw_small_caps)
        builder.write_val_if_true("w:usePrinterMetrics", co.use_printer_metrics)
        builder.write_val_if_true("w:doNotSuppressParagraphBorders", co.do_not_suppress_paragraph_borders)
        builder.write_val_if_true("w:wrapTrailSpaces", co.wrap_trail_spaces)
        builder.write_val_if_true("w:footnoteLayoutLikeWW8", co.footnote_layout_like_ww_8)
        builder.write_val_if_true("w:shapeLayoutLikeWW8", co.shape_layout_like_ww_8)
        builder.write_val_if_true("w:alignTablesRowByRow", co.align_tables_row_by_row)
        builder.write_val_if_true("w:forgetLastTabAlignment", co.forget_last_tab_alignment)
        builder.write_val_if_true("w:adjustLineHeightInTable", co.adjust_line_height_in_table)
        builder.write_val_if_true("w:autoSpaceLikeWord95", co.auto_space_like_word_95)
        builder.write_val_if_true("w:noSpaceRaiseLower", co.no_space_raise_lower)
        builder.write_val_if_true("w:doNotUseHTMLParagraphAutoSpacing", co.do_not_use_html_paragraph_auto_spacing)
        builder.write_val_if_true("w:layoutRawTableWidth", co.layout_raw_table_width)
        builder.write_val_if_true("w:layoutTableRowsApart", co.layout_table_rows_apart)
        builder.write_val_if_true("w:useWord97LineBreakRules", co.use_word_97_line_break_rules)
        builder.write_val_if_true("w:doNotBreakWrappedTables", co.do_not_break_wrapped_tables)
        builder.write_val_if_true("w:doNotSnapToGridInCell", co.do_not_snap_to_grid_in_cell)
        builder.write_val_if_true("w:selectFldWithFirstOrLastChar", co.select_fld_with_first_or_last_char)
        builder.write_val_if_true("w:applyBreakingRules", co.apply_breaking_rules)
        builder.write_val_if_true("w:doNotWrapTextWithPunct", co.do_not_wrap_text_with_punct)
        builder.write_val_if_true("w:doNotUseEastAsianBreakRules", co.do_not_use_east_asian_break_rules)
        builder.write_val_if_true("w:useWord2002TableStyleRules", co.use_word_2002_table_style_rules)
        builder.write_val_if_true("w:growAutofit", co.grow_autofit)
        builder.write_val_if_true("w:useFELayout", co.use_fe_layout)
        builder.write_val_if_true("w:useNormalStyleForList", co.use_normal_style_for_list)
        builder.write_val_if_true("w:doNotUseIndentAsNumberingTabStop", co.do_not_use_indent_as_numbering_tab_stop)
        builder.write_val_if_true("w:useAltKinsokuLineBreakRules", co.use_alt_kinsoku_line_break_rules)
        builder.write_val_if_true("w:allowSpaceOfSameStyleInTable", co.allow_space_of_same_style_in_table)
        builder.write_val_if_true("w:doNotSuppressIndentation", co.do_not_suppress_indentation)
        builder.write_val_if_true("w:doNotAutofitConstrainedTables", co.do_not_autofit_constrained_tables)
        builder.write_val_if_true("w:autofitToFirstFixedWidthCell", co.autofit_to_first_fixed_width_cell)
        builder.write_val_if_true("w:underlineTabInNumList", co.underline_tab_in_num_list)
        builder.write_val_if_true("w:displayHangulFixedWidth", co.display_hangul_fixed_width)
        builder.write_val_if_true("w:splitPgBreakAndParaMark", co.split_pg_break_and_para_mark)
        builder.write_val_if_true("w:doNotVertAlignCellWithSp", co.do_not_vert_align_cell_with_sp)
        builder.write_val_if_true("w:doNotBreakConstrainedForcedTable", co.do_not_break_constrained_forced_table)
        builder.write_val_if_true("w:doNotVertAlignInTxbx", co.do_not_vert_align_in_txbx)
        builder.write_val_if_true("w:useAnsiKerningPairs", co.use_ansi_kerning_pairs)
        builder.write_val_if_true("w:cachedColBalance", co.cached_col_balance)
        builder.write_val_if_true("w:wpSpaceWidth", co.wp_space_width)

    write_custom_compat_settings(co, compliance, builder)

    builder.end_element()  # w:compat


def write_custom_compat_settings(co: CompatibilityOptions, compliance: OoxmlComplianceCore, builder: NrxXmlBuilder) -> None:
    from aspose.words_foss.rw.docx.writer import docxsettingswriter

    if co.custom_compatibility_settings.count != 0 and compliance != OoxmlComplianceCore.Ecma376:
        settings = co.custom_compatibility_settings
        for i_setting in range(settings.count):
            # WORDSNET-4777 It's essential to write "w" namespace prefix. Otherwise Word2010 shows "Compatibility mode" warning.
            builder.start_element("w:compatSetting")  # w:compatSetting
            builder.write_attribute("w:name", settings[i_setting].name)
            builder.write_attribute("w:uri", settings[i_setting].uri)
            builder.write_attribute(docxsettingswriter.__val, settings[i_setting].value)
            builder.end_element()


def write_document_protection(prot: DocumentProtection, builder: DocxBuilder) -> None:
    if prot.edit == ProtectionType.NoProtection and not prot.formatting:
        return

    builder.start_element("w:documentProtection")

    if prot.edit != ProtectionType.NoProtection:
        builder.write_attribute("w:edit", protection_type_to_docx(prot.edit))

    builder.write_attribute_if_true("w:formatting", prot.formatting)
    # WORDSNET-4700 Write enforcement attribute always in case of omitted attribute Word enforces protection in spite of OOXML spec.
    builder.write_attribute("w:enforcement", prot.enforcement)

    prot.update_docx_hash()
    write_password_hash_attrs(prot.password_hash, builder)

    builder.end_element()  # w:documentProtection


def write_password_hash_attrs(hash: PasswordHash, builder: DocxBuilder) -> None:
    if hash.is_empty:
        return

    is_iso_strict = builder.ooxml_compliance == OoxmlComplianceCore.IsoStrict

    if is_iso_strict:
        builder.write_attribute("w:algorithmName", PasswordHash.crypt_algorithm_name_from_sid(hash.CryptAlgorithmSid))
    else:
        crypt_provider_type = (
            "rsaAES"
            if (
                hash.CryptAlgorithmSid == PasswordHash.crypt_algorithm_sid_from_algorithm_name("SHA-512")
                # WORDSNET-21134 SHA-256 is also used for AES encryption.
                or hash.CryptAlgorithmSid == PasswordHash.crypt_algorithm_sid_from_algorithm_name("SHA-256")
            )
            else "rsaFull"
        )

        builder.write_attribute("w:cryptProviderType", crypt_provider_type)
        builder.write_attribute("w:cryptAlgorithmClass", "hash")
        builder.write_attribute("w:cryptAlgorithmType", "typeAny")
        builder.write_attribute("w:cryptAlgorithmSid", hash.CryptAlgorithmSid)

    builder.write_attribute("w:spinCount" if is_iso_strict else "w:cryptSpinCount", hash.CryptSpinCount)
    builder.write_attribute("w:hashValue" if is_iso_strict else "w:hash", hash.Hash)
    builder.write_attribute("w:saltValue" if is_iso_strict else "w:salt", hash.Salt)


def write_write_protection(writeProt: WriteProtection, builder: DocxBuilder) -> None:
    if writeProt.read_only_recommended or writeProt.is_write_protected:
        builder.start_element("w:writeProtection")

        builder.write_attribute_if_true("w:recommended", writeProt.read_only_recommended)

        writeProt.update_docx_hash()
        write_password_hash_attrs(writeProt.password_hash, builder)

        builder.end_element()  # w:writeProtection


def write_zoom(viewOptions: ViewOptions, builder: NrxXmlBuilder, compliance: OoxmlComplianceCore) -> None:
    from aspose.words_foss.rw.docx.writer import docxsettingswriter

    builder.start_element("w:zoom")

    if viewOptions.zoom_type != ZoomType.None_:
        builder.write_attribute(docxsettingswriter.__val, zoom_type_to_docx(viewOptions.zoom_type))

    percent = formatterpal.int_to_xml(viewOptions.zoom_percent)
    if compliance == OoxmlComplianceCore.IsoStrict:
        percent += "%"
    builder.write_attribute("w:percent", percent)

    builder.end_element()  # w:zoom