from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.loading.htmlcontroltype import HtmlControlType
    from aspose.words_foss.model.loading.ihyperlinkprocessor import IHyperlinkProcessor
    from aspose.words_foss.model.settings.mswordversion import MsWordVersion
else:
    HtmlControlType = _lazy_import(globals(), 'HtmlControlType', 'aspose.words_foss.model.loading.htmlcontroltype', 'HtmlControlType')
    MsWordVersion = _lazy_import(globals(), 'MsWordVersion', 'aspose.words_foss.model.settings.mswordversion', 'MsWordVersion')


class HtmlReaderSettings:
    def __init__(self) -> None:
        self.SupportVml: bool = False
        self.ApplyFormattingAsMsWord: bool = False
        self.PreferredControlType: HtmlControlType = HtmlControlType(0)
        self.MswVersion: MsWordVersion = MsWordVersion.Word2019
        self.IgnoreNoscriptElements: bool = False
        self.ConvertSvgToEmf: bool = False
        self.OriginalChmFileName: str = None
        self.ParseAsXhtml: bool = False
        self.UseHtmlBlocks: bool = False
        self.SupportSelfClosingNonHtmlTags: bool = False
        self.SupportFontFaceRules: bool = False
        self.KeepUnreferencedIdBookmarks: bool = False
        self.HyperlinkProcessor: IHyperlinkProcessor = None