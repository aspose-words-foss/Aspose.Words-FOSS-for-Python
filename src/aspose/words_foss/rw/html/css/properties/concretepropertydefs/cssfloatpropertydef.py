from __future__ import annotations
from aspose.words_foss.rw.html.css.properties.cssindividualsimplepropertydef import CssIndividualSimplePropertyDef
from aspose.words_foss.model.drawing.horizontalalignment import HorizontalAlignment
from aspose.words_foss.model.drawing.relativeverticalposition import RelativeVerticalPosition
from aspose.words_foss.model.drawing.shape import Shape
from aspose.words_foss.model.tables.table import Table
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.properties.cssvaluefilter import CssValueFilter
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.model.tables.tablealignment import TableAlignment
    from aspose.words_foss.model.tables.textwrapping import TextWrapping
    from aspose.words_foss.model.drawing.wraptype import WrapType
else:
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    CssValueFilter = _lazy_import(globals(), 'CssValueFilter', 'aspose.words_foss.rw.html.css.properties.cssvaluefilter', 'CssValueFilter')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    TableAlignment = _lazy_import(globals(), 'TableAlignment', 'aspose.words_foss.model.tables.tablealignment', 'TableAlignment')
    TextWrapping = _lazy_import(globals(), 'TextWrapping', 'aspose.words_foss.model.tables.textwrapping', 'TextWrapping')
    WrapType = _lazy_import(globals(), 'WrapType', 'aspose.words_foss.model.drawing.wraptype', 'WrapType')


class CssFloatPropertyDef(CssIndividualSimplePropertyDef):
    def __init__(self) -> None:
        super().__init__(
            "float",
            False,
            CssValue.none(),
            CssValueFilter.values(CssValue.left(), CssValue.right(), CssValue.none()),
        )

    def to_shape(self, propertyValue: CssPropertyValue, shape: Shape) -> None:
        if shape.is_horizontal_rule:
            return

        if propertyValue.equals(CssValue.left()):
            shape.wrap_type = WrapType.Square
            shape.set_shape_attr_internal(
                shapeattr.HorizontalAlignment, HorizontalAlignment.Left
            )
            shape.relative_vertical_position = RelativeVerticalPosition.Line
            shape.allow_overlap = False
        elif propertyValue.equals(CssValue.right()):
            shape.wrap_type = WrapType.Square
            shape.set_shape_attr_internal(
                shapeattr.HorizontalAlignment, HorizontalAlignment.Right
            )
            shape.relative_vertical_position = RelativeVerticalPosition.Line
            shape.allow_overlap = False

    def to_table(self, propertyValue: CssPropertyValue, table: Table) -> None:

        css_value = propertyValue.first_value
        if css_value.equals(CssValue.right()):
            table.alignment = TableAlignment.Right
        elif css_value.equals(CssValue.left()):
            table.alignment = TableAlignment.Left

        # WORDSNET-8410 Tables that have non-default 'float' property value should be imported as floating tables.
        table.text_wrapping = TextWrapping.Around