from __future__ import annotations
from aspose.words_foss.rw.html.css.properties.cssshorthand14propertydefbase import CssShorthand14PropertyDefBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html import htmlconstants
else:
    htmlconstants = _lazy_import(globals(), 'htmlconstants', 'aspose.words_foss.rw.html', 'htmlconstants')


class CssAWBorderWidthPropertyDef(CssShorthand14PropertyDefBase):
    def __init__(self) -> None:
        super().__init__(
            htmlconstants.AsposeBorderWidth,
            htmlconstants.AsposeBorderTopWidth,
            htmlconstants.AsposeBorderRightWidth,
            htmlconstants.AsposeBorderBottomWidth,
            htmlconstants.AsposeBorderLeftWidth,
        )
        # Empty constructor.