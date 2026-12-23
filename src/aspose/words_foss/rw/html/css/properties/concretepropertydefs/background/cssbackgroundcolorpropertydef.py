from __future__ import annotations
from aspose.words_foss.rw.html.css.properties.cssindividualsimplepropertydef import CssIndividualSimplePropertyDef
from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.borders.shading import Shading
from aspose.words_foss.model.drawing.shape import Shape
from aspose.words_foss.model.tables.table import Table
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import cellattr
    from aspose.words_foss.model.tables.cellformat import CellFormat
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.properties.cssvaluefilter import CssValueFilter
    from aspose.words_foss.model.borders.textureindex import TextureIndex
else:
    cellattr = _lazy_import(globals(), 'cellattr', 'aspose.words_foss.model.formatting', 'cellattr')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    CssValueFilter = _lazy_import(globals(), 'CssValueFilter', 'aspose.words_foss.rw.html.css.properties.cssvaluefilter', 'CssValueFilter')
    TextureIndex = _lazy_import(globals(), 'TextureIndex', 'aspose.words_foss.model.borders.textureindex', 'TextureIndex')


class CssBackgroundColorPropertyDef(CssIndividualSimplePropertyDef):
    def __init__(self) -> None:
        super().__init__(
            "background-color",
            False,
            CssValue.transparent(),
            # <color> | transparent
            CssValueFilter.any_of(
                CssValueFilter.Color,
                CssValueFilter.value(CssValue.transparent())))

    def to_cell_format(self, propertyValue: CssPropertyValue, cellFormat: CellFormat) -> None:

        css_value = propertyValue.first_value
        self.to_shading(css_value, cellFormat.shading)

    def to_document(self, propertyValue: CssPropertyValue, document: Document) -> None:
        color = propertyValue.parse_as_color()
        if color is not None:
            document.page_color = color.to_native_color()

    def to_horizontal_rule(self, propertyValue: CssPropertyValue, horizontalRuleShape: Shape) -> None:
        color = propertyValue.parse_as_color()
        if color is not None:
            horizontalRuleShape.fill_core.color_internal = color

    @staticmethod
    def to_shading(cssValue: CssValue, shading: Shading) -> None:
        color = cssValue.parse_as_color()
        if color is not None:
            # Plain background color corresponds to BackgroundPatternColor and TextureNone in the model.
            shading.texture = TextureIndex.TextureNone
            shading.background_pattern_color_internal = color

    def to_table(self, propertyValue: CssPropertyValue, table: Table) -> None:

        css_value = propertyValue.first_value
        shading = Shading()
        self.to_shading(css_value, shading)
        if shading.is_visible:
            # Word applies shading to every row and every cell.
            for row in table.rows:
                row.table_pr.shading = shading.clone()

                for cell in row.cells:
                    # Preserve cell shading processed before.
                    if not cell.cell_pr.contains(cellattr.Shading):
                        cell.cell_pr.shading = shading.clone()