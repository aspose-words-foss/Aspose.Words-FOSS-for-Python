"""LDM fields a writer never reads: the bridge skips them when it builds the LDM for that writer's save.

A build-time check keeps this in step with the writers: no name below may occur in the writer's modules (LDM field
declarations excluded). The module imports only the stdlib, so the check can load it alone.
"""
from __future__ import annotations

import enum


class Writer(enum.Enum):
    """Writer an LDM is built for."""
    PDF = "pdf"
    MD = "md"


# Modules (relative to aspose/words_foss) whose code reads the LDM of each save.
_COMMON = ("light_document_model.py", "_visible_runs.py", "models.py", "foss_saving.py")
WRITER_MODULES: dict[Writer, tuple[str, ...]] = {
    Writer.PDF: ("pdf_writer",) + _COMMON,
    Writer.MD: ("md_writer.py", "md_syntax.py", "document.py") + _COMMON,
}

# why: FossBorder is not listed for PDF - paragraph_frame compares borders by model_dump_json (all fields).
UNREAD: dict[Writer, dict[str, tuple[str, ...]]] = {
    Writer.PDF: {
        "FossCellFormat": ("vertical_merge", "horizontal_merge", "grid_span"),
        "FossFont": ("hidden", "emboss", "engrave", "shadow", "emphasis_mark", "text_effect", "bold_bi",
                     "italic_bi", "no_proofing", "locale_id"),
        "FossListLevel": ("number_position", "text_position", "restart_after_level"),
        "FossPageSetup": ("paper_size", "gutter"),
        "FossParagraphFormat": ("space_before_auto", "space_after_auto", "suppress_auto_hyphens",
                                "suppress_line_numbers", "snap_to_grid", "add_space_between_far_east_and_alpha",
                                "add_space_between_far_east_and_digit", "auto_adjust_right_indent",
                                "baseline_alignment", "lines_to_drop"),
        "FossShading": ("foreground_pattern_color",),
        "FossShape": ("alternative_text", "behind_text", "allow_overlap", "is_layout_in_cell"),
        "FossStyle": ("next_paragraph_style_name", "priority", "semi_hidden", "unhide_when_used", "locked"),
    },
    Writer.MD: {
        "FossBorder": ("is_visible", "distance_from_text", "shadow"),
        "FossCellFormat": ("top_padding", "bottom_padding", "left_padding",
                           "right_padding", "shading", "wrap_text"),
        "FossCompatibilityOptions": ("do_not_use_html_paragraph_auto_spacing", "split_pg_break_and_para_mark"),
        "FossDocument": ("built_in_properties",),
        "FossFont": ("highlight_color", "all_caps", "small_caps", "hidden", "style_identifier", "shading", "emboss",
                     "engrave", "shadow", "emphasis_mark", "text_effect", "bold_bi", "italic_bi", "no_proofing",
                     "name_bi", "name_far_east", "name_ascii", "locale_id", "locale_id_bi", "locale_id_far_east"),
        "FossFrameFormat": ("height_rule", "relative_horizontal_position", "relative_vertical_position",
                            "horizontal_distance_from_text", "vertical_distance_from_text"),
        "FossListLevel": ("number_position", "text_position", "restart_after_level", "trailing_character"),
        "FossPageSetup": ("paper_size", "top_margin", "bottom_margin", "left_margin", "right_margin",
                          "header_distance", "footer_distance", "gutter", "page_width", "page_height",
                          "page_number_style", "page_starting_number", "restart_page_numbering", "section_start",
                          "different_first_page_header_footer", "odd_and_even_pages_header_footer"),
        "FossParagraphFormat": ("left_indent", "right_indent", "first_line_indent", "space_before", "space_after",
                                "space_before_auto", "space_after_auto", "line_spacing", "line_spacing_rule",
                                "keep_with_next", "page_break_before", "no_space_between_paragraphs_of_same_style",
                                "shading", "style_identifier", "keep_together", "widow_control",
                                "suppress_auto_hyphens", "suppress_line_numbers", "snap_to_grid",
                                "add_space_between_far_east_and_alpha", "add_space_between_far_east_and_digit",
                                "auto_adjust_right_indent", "baseline_alignment", "lines_to_drop",
                                "drop_cap_position"),
        "FossRowFormat": ("height_rule", "heading_format", "allow_break_across_pages"),
        "FossShading": ("background_pattern_color", "foreground_pattern_color"),
        "FossShape": ("is_inline", "fill_color", "text_box_anchor", "relative_horizontal_position",
                      "relative_vertical_position", "behind_text", "allow_overlap", "is_layout_in_cell"),
        "FossStyle": ("next_paragraph_style_name", "style_identifier", "built_in", "priority", "semi_hidden",
                      "unhide_when_used", "locked"),
        "FossTable": ("left_indent", "left_padding", "right_padding", "top_padding", "bottom_padding",
                      "text_wrapping", "description", "allow_cell_spacing", "cell_spacing", "allow_auto_fit"),
    },
}
