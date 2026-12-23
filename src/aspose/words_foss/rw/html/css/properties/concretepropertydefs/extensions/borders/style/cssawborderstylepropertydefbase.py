from __future__ import annotations
from aspose.words_foss.rw.html.css.properties.cssindividualsimplepropertydef import CssIndividualSimplePropertyDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.properties.cssvaluefilter import CssValueFilter
else:
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    CssValueFilter = _lazy_import(globals(), 'CssValueFilter', 'aspose.words_foss.rw.html.css.properties.cssvaluefilter', 'CssValueFilter')


class CssAWBorderStylePropertyDefBase(CssIndividualSimplePropertyDef):
    def __init__(self, name: str) -> None:
        # Empty constructor. Everything is set up by the base class.
        super().__init__(
            name,
            False,
            CssValue.none(),
            # nil |
            # single | thick | double | hairline | dot | dash-large-gap |
            # dot-dash | dot-dot-dash | triple | thin-thick-small-gap | thick-thin-small-gap |
            # thin-thick-thin-small-gap | thin-thick-medium-gap | thick-thin-medium-gap |
            # thin-thick-thin-medium-gap | thin-thick-large-gap | thick-thin-large-gap |
            # thin-thick-thin-large-gap | wave | double-wave | dash-small-gap | dash-dot-stroker |
            # emboss3d | engrave3d | outset
            CssValueFilter.values(
                CssValue.nil(),
                CssValue.single(),
                CssValue.thick(),
                CssValue.double_id(),
                CssValue.hairline(),
                CssValue.dot(),
                CssValue.dash_large_gap(),
                CssValue.dot_dash(),
                CssValue.dot_dot_dash(),
                CssValue.triple(),
                CssValue.thin_thick_small_gap(),
                CssValue.thick_thin_small_gap(),
                CssValue.thin_thick_thin_small_gap(),
                CssValue.thin_thick_medium_gap(),
                CssValue.thick_thin_medium_gap(),
                CssValue.thin_thick_thin_medium_gap(),
                CssValue.thin_thick_large_gap(),
                CssValue.thick_thin_large_gap(),
                CssValue.thin_thick_thin_large_gap(),
                CssValue.wave(),
                CssValue.double_wave(),
                CssValue.dash_small_gap(),
                CssValue.dash_dot_stroker(),
                CssValue.emboss_3_d(),
                CssValue.engrave_3_d(),
                CssValue.outset(),
                CssValue.inset(),
            ),
        )