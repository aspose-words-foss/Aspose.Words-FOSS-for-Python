from __future__ import annotations
from aspose.words_foss.model.drawing.shape import Shape
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.model.drawing.horizontalrulealignment import HorizontalRuleAlignment
else:
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    HorizontalRuleAlignment = _lazy_import(globals(), 'HorizontalRuleAlignment', 'aspose.words_foss.model.drawing.horizontalrulealignment', 'HorizontalRuleAlignment')


def to_horizontal_rule(declarations: CssDeclarationCollection, horizontalRule: Shape) -> None:
    # Set shape alignment.
    margin_left = declarations["margin-left"]
    margin_right = declarations["margin-right"]
    if (margin_left is not None) and (margin_right is not None):
        if margin_left.value.equals(CssValue.auto()) and margin_right.value.equals(CssValue.auto()):
            horizontalRule.horizontal_rule.align = HorizontalRuleAlignment.Center
        elif margin_left.value.equals(CssValue.zero()) and margin_right.value.equals(CssValue.auto()):
            horizontalRule.horizontal_rule.align = HorizontalRuleAlignment.Left
        elif margin_left.value.equals(CssValue.auto()) and margin_right.value.equals(CssValue.zero()):
            horizontalRule.horizontal_rule.align = HorizontalRuleAlignment.Right