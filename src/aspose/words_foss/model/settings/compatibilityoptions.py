from __future__ import annotations
from aspose.words_foss.model.settings.compatibility import Compatibility
from aspose.words_foss.model.settings.compatibilityoptions_partial_part_1 import CompatibilityOptions_partial_part_1
from aspose.words_foss.model.settings.compatibilityoptions_partial_part_2 import CompatibilityOptions_partial_part_2
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.settings.customcompatibilitysettingcollection import CustomCompatibilitySettingCollection
    from aspose.words_foss.model.settings.mswordversioncore import MsWordVersionCore
else:
    CustomCompatibilitySettingCollection = _lazy_import(globals(), 'CustomCompatibilitySettingCollection', 'aspose.words_foss.model.settings.customcompatibilitysettingcollection', 'CustomCompatibilitySettingCollection')
    MsWordVersionCore = _lazy_import(globals(), 'MsWordVersionCore', 'aspose.words_foss.model.settings.mswordversioncore', 'MsWordVersionCore')


class CompatibilityOptions(CompatibilityOptions_partial_part_1, CompatibilityOptions_partial_part_2):
    __schema_uri: str = "http://schemas.microsoft.com/office/word"
    __value: str = "1"
    __preserve_on_clear_compatibility_options: list[Compatibility] = [Compatibility.UlTrailSpace]

    def __init__(self) -> None:
        self.__ms_word_version: MsWordVersionCore = MsWordVersionCore.Unspecified
        self.__custom_settings: CustomCompatibilitySettingCollection = CustomCompatibilitySettingCollection()
        self.__compatibility_options: dict[Compatibility, bool] = {}
        self.__inherited_compatibility_options: dict[Compatibility, bool] = None
        self.__is_optimized: bool = False
        self.init_inherited_compatibility_options()

    @property
    def apply_breaking_rules(self) -> bool:
        return self.get_property(Compatibility.ApplyBreakingRules)

    @apply_breaking_rules.setter
    def apply_breaking_rules(self, value: bool) -> None:
        self.set_property(Compatibility.ApplyBreakingRules, value)

    @property
    def cached_col_balance(self) -> bool:
        return self.get_property(Compatibility.CachedColBalance)

    @cached_col_balance.setter
    def cached_col_balance(self, value: bool) -> None:
        self.set_property(Compatibility.CachedColBalance, value)

    def clear(self) -> None:
        # WORDSNET-27205 Word does not clear all options while resaving to different version,
        # but rather only limited set of options. We do not preserve absolutely all options
        # for the moment, but just only a single one 'ulTrailSpace' for which customer has
        # complained about for a while.
        preserved_compatibility_options: dict[Compatibility, bool] = {}
        for compatibility_option in CompatibilityOptions.__preserve_on_clear_compatibility_options:
            if compatibility_option in self.__compatibility_options:
                preserved_compatibility_options[compatibility_option] = self.__compatibility_options[compatibility_option]

        self.__compatibility_options.clear()
        for key, value in preserved_compatibility_options.items():
            self.__compatibility_options[key] = value

        self.__custom_settings.clear()

    @property
    def conv_mail_merge_esc(self) -> bool:
        return self.get_property(Compatibility.ConvMailMergeEsc)

    @conv_mail_merge_esc.setter
    def conv_mail_merge_esc(self, value: bool) -> None:
        self.set_property(Compatibility.ConvMailMergeEsc, value)

    @property
    def custom_compatibility_settings(self) -> CustomCompatibilitySettingCollection:
        return self.__custom_settings

    @property
    def disable_open_type_font_formatting_features(self) -> bool:
        return self.get_property(Compatibility.DisableOpenTypeFontFormattingFeatures)

    @disable_open_type_font_formatting_features.setter
    def disable_open_type_font_formatting_features(self, value: bool) -> None:
        self.set_property(Compatibility.DisableOpenTypeFontFormattingFeatures, value)

    def get_property(self, key: Compatibility) -> bool:
        if key in self.__compatibility_options:
            return self.__compatibility_options[key]

        if len(self.__compatibility_options) == 0 and key in self.__inherited_compatibility_options:
            return self.__inherited_compatibility_options[key]

        return False

    def init_inherited_compatibility_options(self) -> None:
        self.__inherited_compatibility_options = {
            Compatibility.OverrideTableStyleFontSizeAndJustification: True,
            Compatibility.DisableOpenTypeFontFormattingFeatures: True,
            Compatibility.SwapInsideAndOutsideForMirrorIndentsAndRelativePositioning: True,
            Compatibility.UseWord2010TableStyleRules: True,
        }

    @property
    def line_wrap_like_word_6(self) -> bool:
        return self.get_property(Compatibility.LineWrapLikeWord6)

    @line_wrap_like_word_6.setter
    def line_wrap_like_word_6(self, value: bool) -> None:
        self.set_property(Compatibility.LineWrapLikeWord6, value)

    @property
    def mw_small_caps(self) -> bool:
        return self.get_property(Compatibility.MWSmallCaps)

    @mw_small_caps.setter
    def mw_small_caps(self, value: bool) -> None:
        self.set_property(Compatibility.MWSmallCaps, value)

    @property
    def no_column_balance(self) -> bool:
        return self.get_property(Compatibility.NoColumnBalance)

    @no_column_balance.setter
    def no_column_balance(self, value: bool) -> None:
        self.set_property(Compatibility.NoColumnBalance, value)

    @property
    def no_extra_line_spacing(self) -> bool:
        return self.get_property(Compatibility.NoExtraLineSpacing)

    @no_extra_line_spacing.setter
    def no_extra_line_spacing(self, value: bool) -> None:
        self.set_property(Compatibility.NoExtraLineSpacing, value)

    @property
    def no_leading(self) -> bool:
        return self.get_property(Compatibility.NoLeading)

    @no_leading.setter
    def no_leading(self, value: bool) -> None:
        self.set_property(Compatibility.NoLeading, value)

    @property
    def no_space_raise_lower(self) -> bool:
        return self.get_property(Compatibility.NoSpaceRaiseLower)

    @no_space_raise_lower.setter
    def no_space_raise_lower(self, value: bool) -> None:
        self.set_property(Compatibility.NoSpaceRaiseLower, value)

    @property
    def no_tab_hang_ind(self) -> bool:
        return self.get_property(Compatibility.NoTabHangInd)

    @no_tab_hang_ind.setter
    def no_tab_hang_ind(self, value: bool) -> None:
        self.set_property(Compatibility.NoTabHangInd, value)

    @property
    def override_table_style_font_size_and_justification(self) -> bool:
        return self.get_property(Compatibility.OverrideTableStyleFontSizeAndJustification)

    @override_table_style_font_size_and_justification.setter
    def override_table_style_font_size_and_justification(self, value: bool) -> None:
        self.set_property(Compatibility.OverrideTableStyleFontSizeAndJustification, value)

    @property
    def print_col_black(self) -> bool:
        return self.get_property(Compatibility.PrintColBlack)

    @print_col_black.setter
    def print_col_black(self, value: bool) -> None:
        self.set_property(Compatibility.PrintColBlack, value)

    def set_property(self, key: Compatibility, value: bool) -> None:
        self.__compatibility_options[key] = value

    @property
    def show_breaks_in_frames(self) -> bool:
        return self.get_property(Compatibility.ShowBreaksInFrames)

    @show_breaks_in_frames.setter
    def show_breaks_in_frames(self, value: bool) -> None:
        self.set_property(Compatibility.ShowBreaksInFrames, value)

    @property
    def space_for_ul(self) -> bool:
        return self.get_property(Compatibility.SpaceForUL)

    @space_for_ul.setter
    def space_for_ul(self, value: bool) -> None:
        self.set_property(Compatibility.SpaceForUL, value)

    @property
    def sub_font_by_size(self) -> bool:
        return self.get_property(Compatibility.SubFontBySize)

    @sub_font_by_size.setter
    def sub_font_by_size(self, value: bool) -> None:
        self.set_property(Compatibility.SubFontBySize, value)

    @property
    def suppress_top_spacing(self) -> bool:
        return self.get_property(Compatibility.SuppressTopSpacing)

    @suppress_top_spacing.setter
    def suppress_top_spacing(self, value: bool) -> None:
        self.set_property(Compatibility.SuppressTopSpacing, value)

    @property
    def swap_inside_and_outside_for_mirror_indents_and_relative_positioning(self) -> bool:
        return self.get_property(Compatibility.SwapInsideAndOutsideForMirrorIndentsAndRelativePositioning)

    @swap_inside_and_outside_for_mirror_indents_and_relative_positioning.setter
    def swap_inside_and_outside_for_mirror_indents_and_relative_positioning(self, value: bool) -> None:
        self.set_property(Compatibility.SwapInsideAndOutsideForMirrorIndentsAndRelativePositioning, value)

    @property
    def ul_trail_space(self) -> bool:
        return self.get_property(Compatibility.UlTrailSpace)

    @ul_trail_space.setter
    def ul_trail_space(self, value: bool) -> None:
        self.set_property(Compatibility.UlTrailSpace, value)

    @property
    def use_fe_layout(self) -> bool:
        return self.get_property(Compatibility.UseFELayout)

    @use_fe_layout.setter
    def use_fe_layout(self, value: bool) -> None:
        self.set_property(Compatibility.UseFELayout, value)

    @property
    def use_printer_metrics(self) -> bool:
        return self.get_property(Compatibility.UsePrinterMetrics)

    @use_printer_metrics.setter
    def use_printer_metrics(self, value: bool) -> None:
        self.set_property(Compatibility.UsePrinterMetrics, value)

    @property
    def use_word_2010_table_style_rules(self) -> bool:
        return self.get_property(Compatibility.UseWord2010TableStyleRules)

    @use_word_2010_table_style_rules.setter
    def use_word_2010_table_style_rules(self, value: bool) -> None:
        self.set_property(Compatibility.UseWord2010TableStyleRules, value)

    @property
    def wp_justification(self) -> bool:
        return self.get_property(Compatibility.WPJustification)

    @wp_justification.setter
    def wp_justification(self, value: bool) -> None:
        self.set_property(Compatibility.WPJustification, value)

    @property
    def wp_space_width(self) -> bool:
        return self.get_property(Compatibility.WPSpaceWidth)

    @wp_space_width.setter
    def wp_space_width(self, value: bool) -> None:
        self.set_property(Compatibility.WPSpaceWidth, value)

    @property
    def wrap_trail_spaces(self) -> bool:
        return self.get_property(Compatibility.WrapTrailSpaces)

    @wrap_trail_spaces.setter
    def wrap_trail_spaces(self, value: bool) -> None:
        self.set_property(Compatibility.WrapTrailSpaces, value)

    line_wrap_like_word6 = line_wrap_like_word_6
    use_word2010_table_style_rules = use_word_2010_table_style_rules


from inspect import getattr_static as _static

CompatibilityOptions.auto_space_like_word95 = _static(CompatibilityOptions, 'auto_space_like_word_95')
CompatibilityOptions.footnote_layout_like_ww8 = _static(CompatibilityOptions, 'footnote_layout_like_ww_8')
CompatibilityOptions.shape_layout_like_ww8 = _static(CompatibilityOptions, 'shape_layout_like_ww_8')
CompatibilityOptions.truncate_font_heights_like_wp6 = _static(CompatibilityOptions, 'truncate_font_heights_like_wp_6')
CompatibilityOptions.use_word2002_table_style_rules = _static(CompatibilityOptions, 'use_word_2002_table_style_rules')
CompatibilityOptions.use_word97_line_break_rules = _static(CompatibilityOptions, 'use_word_97_line_break_rules')
