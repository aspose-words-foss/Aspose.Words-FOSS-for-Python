from aspose.words_foss.rw.html.css.properties.cssshorthand14propertydefbase import CssShorthand14PropertyDefBase
from aspose.words_foss.rw.html.htmlconstants import AsposeBorderBottomStyle, AsposeBorderLeftStyle, AsposeBorderRightStyle, AsposeBorderStyle, AsposeBorderTopStyle


class CssAWBorderStylePropertyDef(CssShorthand14PropertyDefBase):
    def __init__(self) -> None:
        # Empty constructor.
        super().__init__(
            AsposeBorderStyle,
            AsposeBorderTopStyle,
            AsposeBorderRightStyle,
            AsposeBorderBottomStyle,
            AsposeBorderLeftStyle,
        )