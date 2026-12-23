from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.model.text.paragraphalignment import ParagraphAlignment
    from aspose.words_foss.model.text.paragraphformat import ParagraphFormat
else:
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    ParagraphAlignment = _lazy_import(globals(), 'ParagraphAlignment', 'aspose.words_foss.model.text.paragraphalignment', 'ParagraphAlignment')


def text_is_aligned_with_start(declarations: CssDeclarationCollection, isBlockRtl: bool) -> bool:
    text_align = declarations["text-align"]
    if text_align is None:
        return True

    value = text_align.value
    return (
        value.equals(CssValue.aw_start())
        or (not isBlockRtl and (value.equals(CssValue.left()) or value.equals(CssValue.aw_left())))
        or (isBlockRtl and (value.equals(CssValue.right()) or value.equals(CssValue.aw_right())))
    )


def to_paragraph_format(declarations: CssDeclarationCollection, isBlockRtl: bool, paragraphFormat: ParagraphFormat) -> None:
    text_align = declarations["text-align"]
    if text_align is None:
        return

    value = text_align.value
    if value.equals(CssValue.aw_start()):
        # Keep the Word's default paragraph alignment.
        pass
    elif value.equals(CssValue.left()) or value.equals(CssValue.aw_left()):
        paragraphFormat.alignment = ParagraphAlignment.Right if isBlockRtl else ParagraphAlignment.Left
    elif value.equals(CssValue.right()) or value.equals(CssValue.aw_right()):
        paragraphFormat.alignment = ParagraphAlignment.Left if isBlockRtl else ParagraphAlignment.Right
    elif value.equals(CssValue.center()) or value.equals(CssValue.aw_center()):
        paragraphFormat.alignment = ParagraphAlignment.Center
    elif value.equals(CssValue.justify()):
        paragraphFormat.alignment = ParagraphAlignment.Justify