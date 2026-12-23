from __future__ import annotations

from aspose.words_foss.model.drawing.core.dml.common.dmlangle import DmlAngle
from aspose.words_foss.model.drawing.core.dml.common.dmlhierarchicalpropertybag import DmlHierarchicalPropertyBag
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.text.dmltextanchoringtype import DmlTextAnchoringType
    from aspose.words_foss.model.drawing.core.dml.text.dmltextbodypropertiesdefaultsids import DmlTextBodyPropertiesDefaultsIds
    from aspose.words_foss.model.drawing.core.dml.text.dmltextcolumnorder import DmlTextColumnOrder
    from aspose.words_foss.model.drawing.core.dml.text.dmltexthorizontaloverflowtype import DmlTextHorizontalOverflowType
    from aspose.words_foss.model.drawing.core.dml.text.dmltextverticaloverflowtype import DmlTextVerticalOverflowType
    from aspose.words_foss.model.drawing.shapetextorientation import ShapeTextOrientation
    from aspose.words_foss.model.drawing.textboxwrapmode import TextBoxWrapMode
else:
    DmlTextAnchoringType = _lazy_import(globals(), 'DmlTextAnchoringType', 'aspose.words_foss.model.drawing.core.dml.text.dmltextanchoringtype', 'DmlTextAnchoringType')
    DmlTextBodyPropertiesDefaultsIds = _lazy_import(globals(), 'DmlTextBodyPropertiesDefaultsIds', 'aspose.words_foss.model.drawing.core.dml.text.dmltextbodypropertiesdefaultsids', 'DmlTextBodyPropertiesDefaultsIds')
    DmlTextColumnOrder = _lazy_import(globals(), 'DmlTextColumnOrder', 'aspose.words_foss.model.drawing.core.dml.text.dmltextcolumnorder', 'DmlTextColumnOrder')
    DmlTextHorizontalOverflowType = _lazy_import(globals(), 'DmlTextHorizontalOverflowType', 'aspose.words_foss.model.drawing.core.dml.text.dmltexthorizontaloverflowtype', 'DmlTextHorizontalOverflowType')
    DmlTextVerticalOverflowType = _lazy_import(globals(), 'DmlTextVerticalOverflowType', 'aspose.words_foss.model.drawing.core.dml.text.dmltextverticaloverflowtype', 'DmlTextVerticalOverflowType')
    ShapeTextOrientation = _lazy_import(globals(), 'ShapeTextOrientation', 'aspose.words_foss.model.drawing.shapetextorientation', 'ShapeTextOrientation')
    TextBoxWrapMode = _lazy_import(globals(), 'TextBoxWrapMode', 'aspose.words_foss.model.drawing.textboxwrapmode', 'TextBoxWrapMode')


class DmlTextBodyPropertiesDefaults(DmlHierarchicalPropertyBag):
    LeftInset: int = 91440
    TopInset: int = 45720
    RightInset: int = 91440
    BottomInset: int = 45720
    __instance: DmlTextBodyPropertiesDefaults

    def __init__(self) -> None:
        super().__init__()
        self.set_property(int(DmlTextBodyPropertiesDefaultsIds.Anchor), DmlTextAnchoringType.Top)
        self.set_property(int(DmlTextBodyPropertiesDefaultsIds.AnchorCenter), False)
        self.set_property(int(DmlTextBodyPropertiesDefaultsIds.AreFirstAndLastParagraphsUseSpacing), False)
        self.set_property(int(DmlTextBodyPropertiesDefaultsIds.ColumnNumber), 1)
        self.set_property(int(DmlTextBodyPropertiesDefaultsIds.ColumnOrder), DmlTextColumnOrder.LeftToRight)
        self.set_property(int(DmlTextBodyPropertiesDefaultsIds.ForceAntiAlias), False)
        self.set_property(int(DmlTextBodyPropertiesDefaultsIds.FromWordArt), False)
        self.set_property(int(DmlTextBodyPropertiesDefaultsIds.IsTextUpright), False)
        self.set_property(int(DmlTextBodyPropertiesDefaultsIds.Rotation), DmlAngle())
        self.set_property(int(DmlTextBodyPropertiesDefaultsIds.HasDefaultRotation), False)
        self.set_property(int(DmlTextBodyPropertiesDefaultsIds.SpaceBetweenColumns), 0)
        self.set_property(int(DmlTextBodyPropertiesDefaultsIds.TextHorizontalOverflow), DmlTextHorizontalOverflowType.Overflow)
        self.set_property(int(DmlTextBodyPropertiesDefaultsIds.TextVerticalOverflow), DmlTextVerticalOverflowType.Overflow)
        self.set_property(int(DmlTextBodyPropertiesDefaultsIds.TextOrientation), ShapeTextOrientation.Horizontal)
        self.set_property(int(DmlTextBodyPropertiesDefaultsIds.TextWrappingType), TextBoxWrapMode.Square)
        self.set_property(int(DmlTextBodyPropertiesDefaultsIds.UseCompatibleLineSpacing), False)
        self.set_property(int(DmlTextBodyPropertiesDefaultsIds.LeftInset), DmlTextBodyPropertiesDefaults.LeftInset)
        self.set_property(int(DmlTextBodyPropertiesDefaultsIds.TopInset), DmlTextBodyPropertiesDefaults.TopInset)
        self.set_property(int(DmlTextBodyPropertiesDefaultsIds.RightInset), DmlTextBodyPropertiesDefaults.RightInset)
        self.set_property(int(DmlTextBodyPropertiesDefaultsIds.BottomInset), DmlTextBodyPropertiesDefaults.BottomInset)

    @classmethod
    def _static_init(cls) -> None:
        DmlTextBodyPropertiesDefaults.__instance = DmlTextBodyPropertiesDefaults()

    @staticmethod
    def instance() -> DmlTextBodyPropertiesDefaults:
        return DmlTextBodyPropertiesDefaults.__instance


DmlTextBodyPropertiesDefaults._static_init()