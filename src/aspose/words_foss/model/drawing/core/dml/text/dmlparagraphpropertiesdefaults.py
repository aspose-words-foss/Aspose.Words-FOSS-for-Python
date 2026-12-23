from __future__ import annotations

from aspose.words_foss.model.drawing.core.dml.common.dmlhierarchicalpropertybag import DmlHierarchicalPropertyBag
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.text.dmlfontalignment import DmlFontAlignment
    from aspose.words_foss.model.drawing.core.dml.text.dmlparagraphpropertiesids import DmlParagraphPropertiesIds
    from aspose.words_foss.model.drawing.core.dml.text.dmlpercentagetextspacing import DmlPercentageTextSpacing
    from aspose.words_foss.model.drawing.core.dml.text.dmlpointstextspacing import DmlPointsTextSpacing
    from aspose.words_foss.model.text.paragraphalignment import ParagraphAlignment
else:
    DmlFontAlignment = _lazy_import(globals(), 'DmlFontAlignment', 'aspose.words_foss.model.drawing.core.dml.text.dmlfontalignment', 'DmlFontAlignment')
    DmlParagraphPropertiesIds = _lazy_import(globals(), 'DmlParagraphPropertiesIds', 'aspose.words_foss.model.drawing.core.dml.text.dmlparagraphpropertiesids', 'DmlParagraphPropertiesIds')
    DmlPercentageTextSpacing = _lazy_import(globals(), 'DmlPercentageTextSpacing', 'aspose.words_foss.model.drawing.core.dml.text.dmlpercentagetextspacing', 'DmlPercentageTextSpacing')
    DmlPointsTextSpacing = _lazy_import(globals(), 'DmlPointsTextSpacing', 'aspose.words_foss.model.drawing.core.dml.text.dmlpointstextspacing', 'DmlPointsTextSpacing')
    ParagraphAlignment = _lazy_import(globals(), 'ParagraphAlignment', 'aspose.words_foss.model.text.paragraphalignment', 'ParagraphAlignment')


class DmlParagraphPropertiesDefaults(DmlHierarchicalPropertyBag):
    __instance: DmlParagraphPropertiesDefaults

    def __init__(self) -> None:
        super().__init__()
        # WORDSNET-8939 Left alignment should be default for paragraphs in drawing parts.
        # Looks like in charts it is ParagraphAlignment.Center by default. In DmlChartTxPr, default
        # value is changed on creation of DML paragraphs.
        self.set_property(int(DmlParagraphPropertiesIds.Level), 0)
        self.set_property(int(DmlParagraphPropertiesIds.Alignment), ParagraphAlignment.Left)
        self.set_property(int(DmlParagraphPropertiesIds.DefaultTabSize), 914400)
        # Office uses a default value of 914400 EMUs.
        self.set_property(int(DmlParagraphPropertiesIds.IsEastAsianLineBreakAllowed), True)
        self.set_property(int(DmlParagraphPropertiesIds.FontAlignment), DmlFontAlignment.Baseline)
        self.set_property(int(DmlParagraphPropertiesIds.IsHangingPunctuationAllowed), False)
        # Office uses a default value of 1, or true, for the hangingPunct attribute.
        self.set_property(int(DmlParagraphPropertiesIds.TextIdentation), 0)
        # Office uses a default value of 0 for the indent attribute.
        self.set_property(int(DmlParagraphPropertiesIds.IsLatinLineBreakAllowed), False)
        # Office uses a default value of 0, or false, for the latinLnBrk attribute.
        self.set_property(int(DmlParagraphPropertiesIds.LeftMargin), 0)
        # Office uses a default value of 0 for the marL attribute.
        self.set_property(int(DmlParagraphPropertiesIds.RightMargin), 0)
        self.set_property(int(DmlParagraphPropertiesIds.RightToLeftFlowDirection), False)
        self.set_property(int(DmlParagraphPropertiesIds.LineSpacing), DmlPercentageTextSpacing())  # Default is 100%
        self.set_property(int(DmlParagraphPropertiesIds.SpaceAfter), DmlPointsTextSpacing())  # No after text spacing
        self.set_property(int(DmlParagraphPropertiesIds.SpaceBefore), DmlPointsTextSpacing())  # No before text spacing

        self.set_property(int(DmlParagraphPropertiesIds.Extensions), None)

    @staticmethod
    def instance() -> DmlParagraphPropertiesDefaults:
        return DmlParagraphPropertiesDefaults.__instance

    @classmethod
    def _static_init(cls) -> None:
        cls.__instance = cls()


DmlParagraphPropertiesDefaults._static_init()