from __future__ import annotations
from aspose.words_foss.model.drawing.shape import Shape
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.words_foss.rw.html.css import cssutil
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    cssutil = _lazy_import(globals(), 'cssutil', 'aspose.words_foss.rw.html.css', 'cssutil')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')


def to_horizontal_rule(declarations: CssDeclarationCollection, horizontalRule: Shape) -> None:
    height = 0.0
    height_declaration = declarations["height"]
    if height_declaration is not None:
        height = cssutil.length_to_point(height_declaration.value)
        if mathutil.is_min_value(height):
            height = 0.0

    # Correct shape height with HTML borders.
    border_top_style_declaration = declarations["border-top-style"]
    border_bottom_style_declaration = declarations["border-bottom-style"]

    border_top_width_pt = 0.0
    border_bottom_width_pt = 0.0
    if border_top_style_declaration is not None and not border_top_style_declaration.value.equals(CssValue.none()):
        border_top_width_declaration = declarations["border-top-width"]
        if border_top_width_declaration is not None:
            border_top_width_pt = cssutil.get_border_line_width(border_top_width_declaration.value)
    if border_bottom_style_declaration is not None and not border_bottom_style_declaration.value.equals(CssValue.none()):
        border_bottom_width_declaration = declarations["border-bottom-width"]
        if border_bottom_width_declaration is not None:
            border_bottom_width_pt = cssutil.get_border_line_width(border_bottom_width_declaration.value)
    horizontalRule.set_height_safe(height + border_top_width_pt + border_bottom_width_pt)