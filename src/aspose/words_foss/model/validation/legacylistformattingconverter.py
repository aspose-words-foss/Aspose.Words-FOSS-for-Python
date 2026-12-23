from __future__ import annotations
from aspose.words_foss.model.text.paragraph import Paragraph
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.skia.system.drawing.fontstyle import FontStyle
    from aspose.words_foss.model.lists.listtrailingcharacter import ListTrailingCharacter
    from aspose.words_foss.model.text.tabstop import TabStop
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    FontStyle = _lazy_import(globals(), 'FontStyle', 'aspose.foundation.skia.system.drawing.fontstyle', 'FontStyle')
    ListTrailingCharacter = _lazy_import(globals(), 'ListTrailingCharacter', 'aspose.words_foss.model.lists.listtrailingcharacter', 'ListTrailingCharacter')
    TabStop = _lazy_import(globals(), 'TabStop', 'aspose.words_foss.model.text.tabstop', 'TabStop')


def calculate_legacy_tab(para: Paragraph) -> TabStop:
    if not para.is_list_item:
        return None

    level = para.list_level
    if not level.legacy:
        return None

    # Legacy formatting overrides the normal formatting. Its only purpose is the
    # distance between the list label and the paragraph text. The trailing
    # character of the label then acts like a tab.
    left_of_list_label = para.paragraph_format.left_indent + para.paragraph_format.first_line_indent
    calculated_legacy_space = 0.0

    if level.legacy_indent != 0 or level.legacy_space != 0:
        if level.legacy_space != 0:
            calculated_legacy_space = get_legacy_space(para)

        left_of_text = left_of_list_label + max(
            convertutilcore.twip_to_point(level.legacy_indent),
            calculated_legacy_space,
        )
    else:
        # This seems to be what MS Word is doing in TestListNasty5.
        left_of_text = para.paragraph_format.left_indent

    # WORDSNET-7995: a tab stop cannot be used when the text starts before the label.
    trailing_character = (
        ListTrailingCharacter.Nothing
        if left_of_text <= left_of_list_label
        else ListTrailingCharacter.Tab
    )

    return TabStop.create_legacy_tab_stop(left_of_text, trailing_character)


def get_legacy_space(para: Paragraph) -> float:
    list_label = para.list_label
    level = para.list_level

    # Get the font to measure the label string.
    font = para.document.font_provider.fetch_dr_font(
        list_label.font.name,
        float(list_label.font.size),
        FontStyle.Regular,
    )
    label_string_width = font.get_text_width_points(list_label.label_string_original)

    return convertutilcore.twip_to_point(level.legacy_space) + label_string_width