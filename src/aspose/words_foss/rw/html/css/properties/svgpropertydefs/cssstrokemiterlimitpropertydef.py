from __future__ import annotations
from aspose.words_foss.rw.html.css.properties.cssindividualsimplepropertydef import CssIndividualSimplePropertyDef
from aspose.words_foss.rw.html.css.properties.icssvaluefilter import ICssValueFilter
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.values.cssnumbervalue import CssNumberValue
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
else:
    CssNumberValue = _lazy_import(globals(), 'CssNumberValue', 'aspose.words_foss.rw.html.css.rules.values.cssnumbervalue', 'CssNumberValue')
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')


class CssStrokeMiterlimitPropertyDef(CssIndividualSimplePropertyDef):
    def __init__(self) -> None:
        super().__init__(
            "stroke-miterlimit",
            True,
            CssNumberValue(4),
            CssStrokeMiterlimitPropertyDef.StrokeMiterlimitValueFilter())
        # Nothing to do.

    class StrokeMiterlimitValueFilter(ICssValueFilter):
        def accepts(self, value: CssValue, isInQuirksMode: bool) -> bool:
            # <miterlimit>
            return (value.value_type == CssValueType.Number) and (value.double_value >= 1)