from __future__ import annotations
from aspose.words_foss.model.drawing.shape import Shape
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
else:
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')


def to_horizontal_rule(declarations: CssDeclarationCollection, horizontalRule: Shape) -> None:
    # Detect noshade property.
    background_color = declarations["background-color"]
    border_top_color = declarations["border-top-color"]
    border_right_color = declarations["border-right-color"]
    border_bottom_color = declarations["border-bottom-color"]
    border_left_color = declarations["border-left-color"]
    if (background_color is not None and border_top_color is not None and border_right_color is not None
            and border_bottom_color is not None and border_left_color is not None
            and background_color.value.equals(border_top_color.value)
            and background_color.value.equals(border_right_color.value)
            and background_color.value.equals(border_bottom_color.value)
            and background_color.value.equals(border_left_color.value)):
        horizontalRule.horizontal_rule.no_shade = True

    border_top_style_declaration = declarations["border-top-style"]
    border_right_style_declaration = declarations["border-right-style"]
    border_bottom_style_declaration = declarations["border-bottom-style"]
    border_left_style_declaration = declarations["border-left-style"]
    if (border_top_style_declaration is not None and border_top_style_declaration.value.equals(CssValue.none())
            and border_right_style_declaration is not None and border_right_style_declaration.value.equals(CssValue.none())
            and border_bottom_style_declaration is not None and border_bottom_style_declaration.value.equals(CssValue.none())
            and border_left_style_declaration is not None and border_left_style_declaration.value.equals(CssValue.none())):
        horizontalRule.horizontal_rule.no_shade = True