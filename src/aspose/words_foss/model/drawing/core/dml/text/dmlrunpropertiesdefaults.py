from __future__ import annotations

from aspose.foundation.base.language import Language
from aspose.words_foss.model.drawing.core.dml.common.dmlhierarchicalpropertybag import DmlHierarchicalPropertyBag
from aspose.words_foss.model.text.underline import Underline
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.text.dmlcapitalization import DmlCapitalization
    from aspose.words_foss.model.drawing.core.dml.outlines.dmloutline import DmlOutline
    from aspose.words_foss.model.drawing.core.dml.text.dmlrunpropertiesids import DmlRunPropertiesIds
    from aspose.words_foss.model.drawing.core.dml.common.dmltextpoints import DmlTextPoints
    from aspose.words_foss.model.drawing.core.dml.text.dmltextstrike import DmlTextStrike
else:
    DmlCapitalization = _lazy_import(globals(), 'DmlCapitalization', 'aspose.words_foss.model.drawing.core.dml.text.dmlcapitalization', 'DmlCapitalization')
    DmlOutline = _lazy_import(globals(), 'DmlOutline', 'aspose.words_foss.model.drawing.core.dml.outlines.dmloutline', 'DmlOutline')
    DmlRunPropertiesIds = _lazy_import(globals(), 'DmlRunPropertiesIds', 'aspose.words_foss.model.drawing.core.dml.text.dmlrunpropertiesids', 'DmlRunPropertiesIds')
    DmlTextPoints = _lazy_import(globals(), 'DmlTextPoints', 'aspose.words_foss.model.drawing.core.dml.common.dmltextpoints', 'DmlTextPoints')
    DmlTextStrike = _lazy_import(globals(), 'DmlTextStrike', 'aspose.words_foss.model.drawing.core.dml.text.dmltextstrike', 'DmlTextStrike')


class DmlRunPropertiesDefaults(DmlHierarchicalPropertyBag):
    __instance: DmlRunPropertiesDefaults

    def __init__(self) -> None:
        super().__init__()
        self.set_property(int(DmlRunPropertiesIds.AlternativeLanguage), Language.LanguageNotSet)
        self.set_property(int(DmlRunPropertiesIds.Bold), False)
        self.set_property(int(DmlRunPropertiesIds.Baseline), 0.0)
        self.set_property(int(DmlRunPropertiesIds.BookmarkLinkTarget), "")
        self.set_property(int(DmlRunPropertiesIds.Capitalization), DmlCapitalization.None_)
        self.set_property(int(DmlRunPropertiesIds.IsDirty), False)
        self.set_property(int(DmlRunPropertiesIds.HasSpellingError), False)
        self.set_property(int(DmlRunPropertiesIds.Italics), False)
        self.set_property(int(DmlRunPropertiesIds.Kerning), DmlTextPoints())
        self.set_property(int(DmlRunPropertiesIds.Kumimoji), False)
        self.set_property(int(DmlRunPropertiesIds.Language), Language.LanguageNotSet)
        self.set_property(int(DmlRunPropertiesIds.NoProofing), False)
        self.set_property(int(DmlRunPropertiesIds.NormalizeHeights), False)

        # In Office, the smtClean attribute of the rPr, defRpr and endParaRPr elements has a default value of true.
        self.set_property(int(DmlRunPropertiesIds.SmartTagsClean), True)
        self.set_property(int(DmlRunPropertiesIds.SmartTagID), -2147483648)
        self.set_property(int(DmlRunPropertiesIds.Spacing), DmlTextPoints())
        self.set_property(int(DmlRunPropertiesIds.Strikethrough), DmlTextStrike.No)

        # Office uses a default value of 1800 for this attribute.
        self.set_property(int(DmlRunPropertiesIds.FontSize), DmlTextPoints(1800))
        self.set_property(int(DmlRunPropertiesIds.Underline), Underline.None_)
        self.set_property(int(DmlRunPropertiesIds.Fill), None)
        self.set_property(int(DmlRunPropertiesIds.Outline), DmlOutline())
        self.set_property(int(DmlRunPropertiesIds.HighlightColor), None)
        self.set_property(int(DmlRunPropertiesIds.LatinFont), None)
        self.set_property(int(DmlRunPropertiesIds.EastAsianFont), None)
        self.set_property(int(DmlRunPropertiesIds.SymbolFont), None)
        self.set_property(int(DmlRunPropertiesIds.ComplexScriptFont), None)
        self.set_property(int(DmlRunPropertiesIds.HlinkClick), None)
        self.set_property(int(DmlRunPropertiesIds.HlinkHover), None)

        self.set_property(int(DmlRunPropertiesIds.UnderlineFill), None)
        self.set_property(int(DmlRunPropertiesIds.UnderlineFillTx), False)
        self.set_property(int(DmlRunPropertiesIds.UnderlineStroke), DmlOutline())
        self.set_property(int(DmlRunPropertiesIds.UnderlineStrokeTx), False)
        self.set_property(int(DmlRunPropertiesIds.RightToLeftFlowDirection), False)

        self.set_property(int(DmlRunPropertiesIds.Extensions), None)

    @staticmethod
    def instance() -> DmlRunPropertiesDefaults:
        return DmlRunPropertiesDefaults.__instance

    @classmethod
    def _static_init(cls) -> None:
        cls.__instance = cls()


DmlRunPropertiesDefaults._static_init()