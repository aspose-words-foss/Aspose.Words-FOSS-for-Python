from __future__ import annotations
from aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.borders.shorthand.cssawborderedgepropertydefbase import CssAWBorderEdgePropertyDefBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html import htmlconstants
else:
    htmlconstants = _lazy_import(globals(), 'htmlconstants', 'aspose.words_foss.rw.html', 'htmlconstants')


class CssAWBorderTopPropertyDef(CssAWBorderEdgePropertyDefBase):
    def __init__(self) -> None:
        super().__init__(
            htmlconstants.AsposeBorderTop,
            htmlconstants.AsposeBorderTopWidth,
            htmlconstants.AsposeBorderTopStyle,
            htmlconstants.AsposeBorderTopColor,
        )
        # Empty constructor.