from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.settings.compatibility import Compatibility
else:
    Compatibility = _lazy_import(globals(), 'Compatibility', 'aspose.words_foss.model.settings.compatibility', 'Compatibility')

if TYPE_CHECKING:
    from aspose.words_foss.model.settings.compatibilityoptions import CompatibilityOptions


class CompatibilityOptions_partial_part_1:
    @property
    def adjust_line_height_in_table(self) -> bool:
        return self.get_property(Compatibility.AdjustLineHeightInTable)

    @adjust_line_height_in_table.setter
    def adjust_line_height_in_table(self, value: bool) -> None:
        self.set_property(Compatibility.AdjustLineHeightInTable, value)

    @property
    def align_tables_row_by_row(self) -> bool:
        return self.get_property(Compatibility.AlignTableRowByRow)

    @align_tables_row_by_row.setter
    def align_tables_row_by_row(self, value: bool) -> None:
        self.set_property(Compatibility.AlignTableRowByRow, value)

    @property
    def allow_space_of_same_style_in_table(self) -> bool:
        return self.get_property(Compatibility.AllowSpaceOfSameStyleInTable)

    @allow_space_of_same_style_in_table.setter
    def allow_space_of_same_style_in_table(self, value: bool) -> None:
        self.set_property(Compatibility.AllowSpaceOfSameStyleInTable, value)

    @property
    def auto_space_like_word_95(self) -> bool:
        return self.get_property(Compatibility.AutoSpaceLikeWord95)

    @auto_space_like_word_95.setter
    def auto_space_like_word_95(self, value: bool) -> None:
        self.set_property(Compatibility.AutoSpaceLikeWord95, value)

    @property
    def autofit_to_first_fixed_width_cell(self) -> bool:
        return self.get_property(Compatibility.AutofitToFirstFixedWidthCell)

    @autofit_to_first_fixed_width_cell.setter
    def autofit_to_first_fixed_width_cell(self, value: bool) -> None:
        self.set_property(Compatibility.AutofitToFirstFixedWidthCell, value)

    @property
    def balance_single_byte_double_byte_width(self) -> bool:
        return self.get_property(Compatibility.BalanceSingleByteDoubleByteWidth)

    @balance_single_byte_double_byte_width.setter
    def balance_single_byte_double_byte_width(self, value: bool) -> None:
        self.set_property(Compatibility.BalanceSingleByteDoubleByteWidth, value)

    @staticmethod
    def create_word_2000_options() -> CompatibilityOptions:
        from aspose.words_foss.model.settings.compatibilityoptions import CompatibilityOptions
        result = CompatibilityOptions()
        CompatibilityOptions.init_word_2000_options(result)
        return result

    @staticmethod
    def create_word_2002_options() -> CompatibilityOptions:
        from aspose.words_foss.model.settings.compatibilityoptions import CompatibilityOptions
        result = CompatibilityOptions()
        CompatibilityOptions.init_word_2002_options(result)
        return result

    @staticmethod
    def create_word_2003_options() -> CompatibilityOptions:
        from aspose.words_foss.model.settings.compatibilityoptions import CompatibilityOptions
        result = CompatibilityOptions()
        CompatibilityOptions.init_word_2003_options(result)
        return result

    @staticmethod
    def create_word_2007_options() -> CompatibilityOptions:
        from aspose.words_foss.model.settings.compatibilityoptions import CompatibilityOptions
        return CompatibilityOptions()

    @staticmethod
    def create_word_97_options() -> CompatibilityOptions:
        from aspose.words_foss.model.settings.compatibilityoptions import CompatibilityOptions
        result = CompatibilityOptions()
        CompatibilityOptions.init_word_97_options(result)
        return result

    @property
    def display_hangul_fixed_width(self) -> bool:
        return self.get_property(Compatibility.DisplayHangulFixedWidth)

    @display_hangul_fixed_width.setter
    def display_hangul_fixed_width(self, value: bool) -> None:
        self.set_property(Compatibility.DisplayHangulFixedWidth, value)

    @property
    def do_not_autofit_constrained_tables(self) -> bool:
        return self.get_property(Compatibility.DoNotAutofitConstrainedTables)

    @do_not_autofit_constrained_tables.setter
    def do_not_autofit_constrained_tables(self, value: bool) -> None:
        self.set_property(Compatibility.DoNotAutofitConstrainedTables, value)

    @property
    def do_not_break_constrained_forced_table(self) -> bool:
        return self.get_property(Compatibility.DoNotBreakConstrainedForcedTable)

    @do_not_break_constrained_forced_table.setter
    def do_not_break_constrained_forced_table(self, value: bool) -> None:
        self.set_property(Compatibility.DoNotBreakConstrainedForcedTable, value)

    @property
    def do_not_break_wrapped_tables(self) -> bool:
        return self.get_property(Compatibility.DoNotBreakWrappedTables)

    @do_not_break_wrapped_tables.setter
    def do_not_break_wrapped_tables(self, value: bool) -> None:
        self.set_property(Compatibility.DoNotBreakWrappedTables, value)

    @property
    def do_not_expand_shift_return(self) -> bool:
        return self.get_property(Compatibility.DoNotExpandOnShiftReturn)

    @do_not_expand_shift_return.setter
    def do_not_expand_shift_return(self, value: bool) -> None:
        self.set_property(Compatibility.DoNotExpandOnShiftReturn, value)

    @property
    def do_not_leave_backslash_alone(self) -> bool:
        return self.get_property(Compatibility.DoNotLeaveBackslashAlone)

    @do_not_leave_backslash_alone.setter
    def do_not_leave_backslash_alone(self, value: bool) -> None:
        self.set_property(Compatibility.DoNotLeaveBackslashAlone, value)

    @property
    def do_not_snap_to_grid_in_cell(self) -> bool:
        return self.get_property(Compatibility.doNotSnapToGridInCell)

    @do_not_snap_to_grid_in_cell.setter
    def do_not_snap_to_grid_in_cell(self, value: bool) -> None:
        self.set_property(Compatibility.doNotSnapToGridInCell, value)

    @property
    def do_not_suppress_indentation(self) -> bool:
        return self.get_property(Compatibility.DoNotSuppressIndentation)

    @do_not_suppress_indentation.setter
    def do_not_suppress_indentation(self, value: bool) -> None:
        self.set_property(Compatibility.DoNotSuppressIndentation, value)

    @property
    def do_not_suppress_paragraph_borders(self) -> bool:
        return self.get_property(Compatibility.DoNotSuppressParagraphBorder)

    @do_not_suppress_paragraph_borders.setter
    def do_not_suppress_paragraph_borders(self, value: bool) -> None:
        self.set_property(Compatibility.DoNotSuppressParagraphBorder, value)

    @property
    def do_not_use_east_asian_break_rules(self) -> bool:
        return self.get_property(Compatibility.DoNotUseEastAsianBreakRules)

    @do_not_use_east_asian_break_rules.setter
    def do_not_use_east_asian_break_rules(self, value: bool) -> None:
        self.set_property(Compatibility.DoNotUseEastAsianBreakRules, value)

    @property
    def do_not_use_html_paragraph_auto_spacing(self) -> bool:
        return self.get_property(Compatibility.DoNotUseHtmlParagraphAutoSpacing)

    @do_not_use_html_paragraph_auto_spacing.setter
    def do_not_use_html_paragraph_auto_spacing(self, value: bool) -> None:
        self.set_property(Compatibility.DoNotUseHtmlParagraphAutoSpacing, value)

    @property
    def do_not_use_indent_as_numbering_tab_stop(self) -> bool:
        return self.get_property(Compatibility.DoNotUseIndentAsNumberingTabStop)

    @do_not_use_indent_as_numbering_tab_stop.setter
    def do_not_use_indent_as_numbering_tab_stop(self, value: bool) -> None:
        self.set_property(Compatibility.DoNotUseIndentAsNumberingTabStop, value)

    @property
    def do_not_vert_align_cell_with_sp(self) -> bool:
        return self.get_property(Compatibility.DoNotVertAlignCellWithSp)

    @do_not_vert_align_cell_with_sp.setter
    def do_not_vert_align_cell_with_sp(self, value: bool) -> None:
        self.set_property(Compatibility.DoNotVertAlignCellWithSp, value)

    @property
    def do_not_vert_align_in_txbx(self) -> bool:
        return self.get_property(Compatibility.DoNotVertAlignInTxbx)

    @do_not_vert_align_in_txbx.setter
    def do_not_vert_align_in_txbx(self, value: bool) -> None:
        self.set_property(Compatibility.DoNotVertAlignInTxbx, value)

    @property
    def do_not_wrap_text_with_punct(self) -> bool:
        return self.get_property(Compatibility.DoNotWrapTextWithPunct)

    @do_not_wrap_text_with_punct.setter
    def do_not_wrap_text_with_punct(self, value: bool) -> None:
        self.set_property(Compatibility.DoNotWrapTextWithPunct, value)

    @property
    def footnote_layout_like_ww_8(self) -> bool:
        return self.get_property(Compatibility.FootnoteLayoutLikeWW8)

    @footnote_layout_like_ww_8.setter
    def footnote_layout_like_ww_8(self, value: bool) -> None:
        self.set_property(Compatibility.FootnoteLayoutLikeWW8, value)

    @property
    def forget_last_tab_alignment(self) -> bool:
        return self.get_property(Compatibility.ForgetLastTabAlignment)

    @forget_last_tab_alignment.setter
    def forget_last_tab_alignment(self, value: bool) -> None:
        self.set_property(Compatibility.ForgetLastTabAlignment, value)

    @property
    def grow_autofit(self) -> bool:
        return self.get_property(Compatibility.GrowAutofit)

    @grow_autofit.setter
    def grow_autofit(self, value: bool) -> None:
        self.set_property(Compatibility.GrowAutofit, value)

    @staticmethod
    def init_word_2000_options(co: CompatibilityOptions) -> None:
        CompatibilityOptions_partial_part_1.init_word_2002_options(co)
        co.do_not_wrap_text_with_punct = True
        co.do_not_break_wrapped_tables = True
        co.do_not_snap_to_grid_in_cell = True
        co.do_not_use_east_asian_break_rules = True
        co.select_fld_with_first_or_last_char = True
        co.underline_tab_in_num_list = True

    @staticmethod
    def init_word_2002_options(co: CompatibilityOptions) -> None:
        CompatibilityOptions_partial_part_1.init_word_2003_options(co)
        co.grow_autofit = True
        co.use_word_2002_table_style_rules = True

    @staticmethod
    def init_word_2003_options(co: CompatibilityOptions) -> None:
        co.allow_space_of_same_style_in_table = True
        co.do_not_autofit_constrained_tables = True
        co.do_not_break_constrained_forced_table = True
        co.do_not_use_indent_as_numbering_tab_stop = True
        co.display_hangul_fixed_width = True
        co.do_not_vert_align_in_txbx = True
        co.do_not_vert_align_cell_with_sp = True
        co.split_pg_break_and_para_mark = True
        co.set_property(Compatibility.CachedColBalance, True)
        co.use_normal_style_for_list = True
        co.use_alt_kinsoku_line_break_rules = True
        co.do_not_suppress_indentation = True
        co.use_ansi_kerning_pairs = True
        co.autofit_to_first_fixed_width_cell = True

    @staticmethod
    def init_word_97_options(co: CompatibilityOptions) -> None:
        CompatibilityOptions_partial_part_1.init_word_2000_options(co)
        co.align_tables_row_by_row = True
        co.layout_table_rows_apart = True
        co.do_not_use_html_paragraph_auto_spacing = True
        co.forget_last_tab_alignment = True
        co.shape_layout_like_ww_8 = True
        co.footnote_layout_like_ww_8 = True
        co.layout_raw_table_width = True
        co.use_word_97_line_break_rules = True

    @property
    def layout_raw_table_width(self) -> bool:
        return self.get_property(Compatibility.LayoutRawTableWidth)

    @layout_raw_table_width.setter
    def layout_raw_table_width(self, value: bool) -> None:
        self.set_property(Compatibility.LayoutRawTableWidth, value)

    @property
    def layout_table_rows_apart(self) -> bool:
        return self.get_property(Compatibility.LayoutTableRowsApart)

    @layout_table_rows_apart.setter
    def layout_table_rows_apart(self, value: bool) -> None:
        self.set_property(Compatibility.LayoutTableRowsApart, value)

    @property
    def print_body_text_before_header(self) -> bool:
        return self.get_property(Compatibility.PrintBodyTextBeforeHeader)

    @print_body_text_before_header.setter
    def print_body_text_before_header(self, value: bool) -> None:
        self.set_property(Compatibility.PrintBodyTextBeforeHeader, value)

    @property
    def select_fld_with_first_or_last_char(self) -> bool:
        return self.get_property(Compatibility.SelectFldWithFirstOrLastChar)

    @select_fld_with_first_or_last_char.setter
    def select_fld_with_first_or_last_char(self, value: bool) -> None:
        self.set_property(Compatibility.SelectFldWithFirstOrLastChar, value)

    @property
    def shape_layout_like_ww_8(self) -> bool:
        return self.get_property(Compatibility.ShapeLayoutLikeWW8)

    @shape_layout_like_ww_8.setter
    def shape_layout_like_ww_8(self, value: bool) -> None:
        self.set_property(Compatibility.ShapeLayoutLikeWW8, value)

    @property
    def spacing_in_whole_points(self) -> bool:
        return self.get_property(Compatibility.SpacingInWholePoints)

    @spacing_in_whole_points.setter
    def spacing_in_whole_points(self, value: bool) -> None:
        self.set_property(Compatibility.SpacingInWholePoints, value)

    @property
    def split_pg_break_and_para_mark(self) -> bool:
        return self.get_property(Compatibility.SplitPgBreakAndParaMark)

    @split_pg_break_and_para_mark.setter
    def split_pg_break_and_para_mark(self, value: bool) -> None:
        self.set_property(Compatibility.SplitPgBreakAndParaMark, value)

    @property
    def suppress_bottom_spacing(self) -> bool:
        return self.get_property(Compatibility.SuppressBottomSpacing)

    @suppress_bottom_spacing.setter
    def suppress_bottom_spacing(self, value: bool) -> None:
        self.set_property(Compatibility.SuppressBottomSpacing, value)

    @property
    def suppress_sp_bf_after_pg_brk(self) -> bool:
        return self.get_property(Compatibility.SuppressSpBfAfterPgBrk)

    @suppress_sp_bf_after_pg_brk.setter
    def suppress_sp_bf_after_pg_brk(self, value: bool) -> None:
        self.set_property(Compatibility.SuppressSpBfAfterPgBrk, value)

    @property
    def suppress_spacing_at_top_of_page(self) -> bool:
        return self.get_property(Compatibility.SuppressTopSpacingAtTopOfPage)

    @suppress_spacing_at_top_of_page.setter
    def suppress_spacing_at_top_of_page(self, value: bool) -> None:
        self.set_property(Compatibility.SuppressTopSpacingAtTopOfPage, value)

    @property
    def suppress_top_spacing_wp(self) -> bool:
        return self.get_property(Compatibility.SuppressTopLineSpacingWP)

    @suppress_top_spacing_wp.setter
    def suppress_top_spacing_wp(self, value: bool) -> None:
        self.set_property(Compatibility.SuppressTopLineSpacingWP, value)

    @property
    def swap_borders_facing_pgs(self) -> bool:
        return self.get_property(Compatibility.SwapBordersOddFacingPgs)

    @swap_borders_facing_pgs.setter
    def swap_borders_facing_pgs(self, value: bool) -> None:
        self.set_property(Compatibility.SwapBordersOddFacingPgs, value)

    @property
    def transparent_metafiles(self) -> bool:
        return self.get_property(Compatibility.TransparentMetafiles)

    @transparent_metafiles.setter
    def transparent_metafiles(self, value: bool) -> None:
        self.set_property(Compatibility.TransparentMetafiles, value)

    @property
    def truncate_font_heights_like_wp_6(self) -> bool:
        return self.get_property(Compatibility.TruncateFontHeightLikeWP6)

    @truncate_font_heights_like_wp_6.setter
    def truncate_font_heights_like_wp_6(self, value: bool) -> None:
        self.set_property(Compatibility.TruncateFontHeightLikeWP6, value)

    @property
    def ui_compat_97_to_2003(self) -> bool:
        # RK This option is really supposed to be in DocPr, but because DocPr is not public,
        # but this property had to be made public, I've moved it here to compat options.
        return self.get_property(Compatibility.UICompat97To2003)

    @ui_compat_97_to_2003.setter
    def ui_compat_97_to_2003(self, value: bool) -> None:
        self.set_property(Compatibility.UICompat97To2003, value)

    @property
    def underline_tab_in_num_list(self) -> bool:
        return self.get_property(Compatibility.UnderlineTabInNumList)

    @underline_tab_in_num_list.setter
    def underline_tab_in_num_list(self, value: bool) -> None:
        self.set_property(Compatibility.UnderlineTabInNumList, value)

    @property
    def use_alt_kinsoku_line_break_rules(self) -> bool:
        return self.get_property(Compatibility.UseAltKinsokuLineBreakRules)

    @use_alt_kinsoku_line_break_rules.setter
    def use_alt_kinsoku_line_break_rules(self, value: bool) -> None:
        self.set_property(Compatibility.UseAltKinsokuLineBreakRules, value)

    @property
    def use_ansi_kerning_pairs(self) -> bool:
        return self.get_property(Compatibility.UseAnsiKerningPairs)

    @use_ansi_kerning_pairs.setter
    def use_ansi_kerning_pairs(self, value: bool) -> None:
        self.set_property(Compatibility.UseAnsiKerningPairs, value)

    @property
    def use_normal_style_for_list(self) -> bool:
        return self.get_property(Compatibility.UseNormalStyleForList)

    @use_normal_style_for_list.setter
    def use_normal_style_for_list(self, value: bool) -> None:
        self.set_property(Compatibility.UseNormalStyleForList, value)

    @property
    def use_single_borderfor_contiguous_cells(self) -> bool:
        return self.get_property(Compatibility.UseSingleBorderforContiguousCells)

    @use_single_borderfor_contiguous_cells.setter
    def use_single_borderfor_contiguous_cells(self, value: bool) -> None:
        self.set_property(Compatibility.UseSingleBorderforContiguousCells, value)

    @property
    def use_word_2002_table_style_rules(self) -> bool:
        return self.get_property(Compatibility.UseWord2002TableStyleRules)

    @use_word_2002_table_style_rules.setter
    def use_word_2002_table_style_rules(self, value: bool) -> None:
        self.set_property(Compatibility.UseWord2002TableStyleRules, value)

    @property
    def use_word_97_line_break_rules(self) -> bool:
        return self.get_property(Compatibility.UseWord97LineBreakRules)

    @use_word_97_line_break_rules.setter
    def use_word_97_line_break_rules(self, value: bool) -> None:
        self.set_property(Compatibility.UseWord97LineBreakRules, value)