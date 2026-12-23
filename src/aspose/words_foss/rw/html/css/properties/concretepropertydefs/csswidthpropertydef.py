from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.rw.html.css.properties.cssindividualsimplepropertydef import CssIndividualSimplePropertyDef
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.tables.preferredwidthtype import PreferredWidthType
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.properties.cssvaluefilter import CssValueFilter
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.csswidthstyleconverter import get_preferred_width
else:
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    CssValueFilter = _lazy_import(globals(), 'CssValueFilter', 'aspose.words_foss.rw.html.css.properties.cssvaluefilter', 'CssValueFilter')
    get_preferred_width = _lazy_import(globals(), 'get_preferred_width', 'aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.csswidthstyleconverter', 'get_preferred_width')

if TYPE_CHECKING:
    from aspose.words_foss.model.tables.cellformat import CellFormat
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.model.drawing.shape import Shape


class CssWidthPropertyDef(CssIndividualSimplePropertyDef):
    def __init__(self) -> None:
        super().__init__(
            "width",
            False,
            CssValue.auto(),
            # <length> | <percentage> | auto
            CssValueFilter.any_of(
                CssValueFilter.NonNegativeQuirkyLength,
                CssValueFilter.NonNegativePercentage,
                CssValueFilter.values(CssValue.auto()),
            ),
        )

    def to_cell_format(self, propertyValue: CssPropertyValue, cellFormat: CellFormat) -> None:

        preferred_width = get_preferred_width(propertyValue)
        if preferred_width is not None:
            cellFormat.preferred_width = preferred_width

    def to_horizontal_rule(self, propertyValue: CssPropertyValue, horizontalRuleShape: Shape) -> None:

        preferred_width = get_preferred_width(propertyValue)
        if preferred_width is None:
            return

        preferred_width_type = preferred_width.type_
        if preferred_width_type == PreferredWidthType.Auto:
            # Ignore auto value.
            pass
        elif preferred_width_type == PreferredWidthType.Percent:
            section = horizontalRuleShape.get_ancestor(NodeType.Section)
            if preferred_width.value >= 0:
                horizontalRuleShape.horizontal_rule.set_percent_safe(preferred_width.value)
                horizontalRuleShape.set_width_safe(
                    section.page_setup.content_width * horizontalRuleShape.horizontal_rule.percent / 100.0
                )
        elif preferred_width_type == PreferredWidthType.Points:
            if preferred_width.value >= 0:
                horizontalRuleShape.set_width_safe(preferred_width.value)
                horizontalRuleShape.horizontal_rule.percent = 0.0
        else:
            pass
