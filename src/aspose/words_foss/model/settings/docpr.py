from __future__ import annotations

import copy

from aspose.words_foss.model.styles import styleindex
from aspose.foundation.base.language import Language
from aspose.words_foss.model.settings.compatibilityoptions import CompatibilityOptions
from aspose.words_foss.model.settings.documentprotection import DocumentProtection
from aspose.words_foss.model.settings.hyphenationoptions import HyphenationOptions
from aspose.words_foss.model.settings.mailmergesettings import MailMergeSettings
from aspose.words_foss.model.settings.mathproperties import MathProperties
from aspose.words_foss.model.text.outlinelevel import OutlineLevel
from aspose.words_foss.model.settings.screensize import ScreenSize
from aspose.words_foss.model.settings.stylepaneformatfiltersettings import StylePaneFormatFilterSettings
from aspose.words_foss.model.settings.stylepanesortmethod import StylePaneSortMethod
from aspose.words_foss.model.settings.themefontlanguages import ThemeFontLanguages
from aspose.words_foss.model.settings.viewoptions import ViewOptions
from aspose.words_foss.model.settings.webtarget import WebTarget
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.settings.autoformatdocumenttype import AutoFormatDocumentType
    from aspose.words_foss.model.nrx.grpfihdtdop import GrpfIhdtDop
    from aspose.words_foss.model.settings.justificationmode import JustificationMode
    from aspose.words_foss.model.settings.multiplepagestype import MultiplePagesType
    from aspose.words_foss.model.settings.proofstate import ProofState
    from aspose.words_foss.model.settings.rsidtable import RsidTable
    from aspose.words_foss.model.settings.writeprotection import WriteProtection
    from aspose.words_foss.model.settings.writingstylepr import WritingStylePr
    from aspose.words_foss.model.document.xmlnamespacecollection import XmlNamespaceCollection
    from aspose.words_foss.model.document.xmlschemareferencecollection import XmlSchemaReferenceCollection
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    AutoFormatDocumentType = _lazy_import(globals(), 'AutoFormatDocumentType', 'aspose.words_foss.model.settings.autoformatdocumenttype', 'AutoFormatDocumentType')
    GrpfIhdtDop = _lazy_import(globals(), 'GrpfIhdtDop', 'aspose.words_foss.model.nrx.grpfihdtdop', 'GrpfIhdtDop')
    JustificationMode = _lazy_import(globals(), 'JustificationMode', 'aspose.words_foss.model.settings.justificationmode', 'JustificationMode')
    MultiplePagesType = _lazy_import(globals(), 'MultiplePagesType', 'aspose.words_foss.model.settings.multiplepagestype', 'MultiplePagesType')
    ProofState = _lazy_import(globals(), 'ProofState', 'aspose.words_foss.model.settings.proofstate', 'ProofState')
    RsidTable = _lazy_import(globals(), 'RsidTable', 'aspose.words_foss.model.settings.rsidtable', 'RsidTable')
    WriteProtection = _lazy_import(globals(), 'WriteProtection', 'aspose.words_foss.model.settings.writeprotection', 'WriteProtection')
    WritingStylePr = _lazy_import(globals(), 'WritingStylePr', 'aspose.words_foss.model.settings.writingstylepr', 'WritingStylePr')
    XmlNamespaceCollection = _lazy_import(globals(), 'XmlNamespaceCollection', 'aspose.words_foss.model.document.xmlnamespacecollection', 'XmlNamespaceCollection')
    XmlSchemaReferenceCollection = _lazy_import(globals(), 'XmlSchemaReferenceCollection', 'aspose.words_foss.model.document.xmlschemareferencecollection', 'XmlSchemaReferenceCollection')


class DocPr:
    StylePaneSortMethodNames: int = 0
    StylePaneSortMethodDefault: int = 1
    StylePaneSortMethodFont: int = 2
    StylePaneSortMethodStyle: int = 3
    StylePaneSortMethodType: int = 4
    DefaultTabStopDefault: int = 720
    PixelsPerInchDefault: int = 96
    TargetScreenSizeDefault: ScreenSize = ScreenSize.Size800x600
    DrawingGridHorizontalSpacingDefault: int = 180
    DrawingGridVerticalSpacingDefault: int = 180
    DisplayHorizontalDrawingGridEveryDefault: int = 1
    DisplayVerticalDrawingGridEveryDefault: int = 1
    DrawingGridHorizontalOriginDefault: int = 1800
    DrawingGridVerticalOriginDefault: int = 1440
    ClickTypeParaStyleIstdDefault: int = styleindex.Normal
    DefaultTableStyleIstdDefault: int = styleindex.Nil

    def __init__(self) -> None:
        from aspose.words_foss.model.sections.sectpr import SectPr

        self.GrpfIhdt: GrpfIhdtDop = GrpfIhdtDop(0)
        self.RemovePersonalInformation: bool = False
        self.PrintPostScriptOverText: bool = False
        self.PrintFractionalCharacterWidth: bool = False
        self.PrintFormsData: bool = False
        self.EmbedTrueTypeFonts: bool = False
        self.EmbedSystemFonts: bool = False
        self.SaveSubsetFonts: bool = False
        self.SaveFormsData: bool = False
        self.AlignBordersAndEdges: bool = False
        self.BordersDoNotSurroundHeader: bool = False
        self.BordersDoNotSurroundFooter: bool = False
        self.GutterAtTop: bool = False
        self.ActiveWritingStyle: WritingStylePr = WritingStylePr()
        self.ProofStateSpelling: ProofState = ProofState.None_
        self.ProofStateGrammar: ProofState = ProofState.None_
        self.AttachedTemplate: str = ""
        self.LinkStyles: bool = False
        self.StyleLockQuickFormatSet: bool = False
        self.StyleLockTheme: bool = False
        self.StylePaneFormatFilterSettings: StylePaneFormatFilterSettings = StylePaneFormatFilterSettings()
        self.StylePaneSortMethod: StylePaneSortMethod = StylePaneSortMethod.Default
        self.MultiplePages: MultiplePagesType = MultiplePagesType.Default
        self.DoNotTrackFormatting: bool = False
        self.DoNotTrackMoves: bool = False
        self.DocumentType: AutoFormatDocumentType = AutoFormatDocumentType.Normal
        self.MailMergeSettings: MailMergeSettings = MailMergeSettings()
        self.TrackRevisions: bool = False
        self.ShowMarkup: bool = True
        self.ShowAnnotations: bool = True
        self.ShowInsertionsDeletions: bool = True
        self.ShowFormatting: bool = True
        self.ShowInkAnnotations: bool = True
        self.DocumentProtection: DocumentProtection = DocumentProtection()
        self.WriteProtection: WriteProtection = WriteProtection()
        self.DefaultTabStop: int = DocPr.DefaultTabStopDefault
        self.HyphenationOptions: HyphenationOptions = HyphenationOptions()
        self.ShowEnvelope: bool = False
        self.ReadingModeInkLockDown: bool = False
        self.RemoveDateAndTime: bool = False
        self.ClickTypeParaStyleIstd: int = DocPr.ClickTypeParaStyleIstdDefault
        self.DefaultTableStyleIstd: int = DocPr.DefaultTableStyleIstdDefault
        self.EvenAndOddHeaders: bool = False
        self.BookFoldPrintingSheets: int = 0
        self.DrawingGridHorizontalSpacing: int = DocPr.DrawingGridHorizontalSpacingDefault
        self.DrawingGridVerticalSpacing: int = DocPr.DrawingGridVerticalSpacingDefault
        self.DisplayHorizontalDrawingGridEvery: int = DocPr.DisplayHorizontalDrawingGridEveryDefault
        self.DisplayVerticalDrawingGridEvery: int = DocPr.DisplayVerticalDrawingGridEveryDefault
        self.UseMarginsForDrawingGridOrigin: bool = True
        self.DrawingGridHorizontalOrigin: int = DocPr.DrawingGridHorizontalOriginDefault
        self.DrawingGridVerticalOrigin: int = DocPr.DrawingGridVerticalOriginDefault
        self.DoNotShadeFormData: bool = False
        self.PunctuationKerning: bool = False
        self.CharacterSpacingType: JustificationMode = JustificationMode.Expand
        self.StrictFirstAndLastChars: bool = False
        self.NoLineBreaksLanguage: Language = Language(0)
        self.NoLineBreaksAfter: str = None
        self.NoLineBreaksBefore: str = None
        self.WebPageEncoding: str = None
        self.OptimizeForBrowser: bool = False
        self.WebTarget: WebTarget = WebTarget.None_
        self.RelyOnVml: bool = False
        self.AllowPng: bool = False
        self.DoNotRelyOnCss: bool = False
        self.DoNotSaveWebPagesAsSingleFile: bool = False
        self.DoNotOrganizeInFolder: bool = False
        self.DoNotUseLongFileNames: bool = False
        self.PixelsPerInch: int = DocPr.PixelsPerInchDefault
        self.TargetScreenSize: ScreenSize = DocPr.TargetScreenSizeDefault
        self.ValidateAgainstSchema: bool = True
        self.SaveInvalidXml: bool = False
        self.SaveXmlDataOnly: bool = False
        self.ShowXmlTags: bool = False
        self.IgnoreMixedContent: bool = False
        self.AlwaysShowPlaceholderText: bool = False
        self.DoNotUnderlineInvalidXml: bool = False
        self.UseXsltWhenSaving: bool = False
        self.SaveThroughXslt: str = None
        self.AlwaysMergeEmptyNamespace: bool = False
        self.DoNotEmbedSmartTags: bool = False
        self.SaveSmartTagsAsXml: bool = False
        self.RsidRoot: int = 0
        self.Rsids: RsidTable = RsidTable()
        self.CodePageText: int = 0
        self.FootnotePr: "SectPr" = SectPr()
        self.CompatibilityOptions: CompatibilityOptions = CompatibilityOptions()
        self.ViewOptions: ViewOptions = ViewOptions()
        self.ThemeFontLanguages: ThemeFontLanguages = ThemeFontLanguages()
        self.MathProperties: MathProperties = MathProperties()
        self.XmlNamespaces: XmlNamespaceCollection = XmlNamespaceCollection()
        self.XmlSchemaReferences: XmlSchemaReferenceCollection = XmlSchemaReferenceCollection()
        self.DoNotIncludeSubDocsInStats: bool = False
        self.HideSpellingErrors: bool = False
        self.HideGrammaticalErrors: bool = False
        self.DoNotAutoCompressPictures: bool = False
        self.UpdateFields: bool = False
        self.ForceUpgrade: bool = False
        self.ChartTrackingRefBased: bool = False
        self.DocumentSetId: str = None
        self.DiscardImageEditingData: bool = False
        self.DefaultImageDpi: int = 0
        self.DocId: str = None
        self.PreferredEditingLanguage: Language = Language(0)
        self.ShowOutlineLevels: int = int(OutlineLevel.BodyText)
        self.ShowHidden: bool = False
        self.ShowFieldResults: bool = False
        self.PrintRevisions: bool = False
        self.HtmlDoc: bool = False
        self.WidowControl: bool = True
        self.ShowGrid: bool = False
        self.HideLastVersion: bool = False
        self.HasVersions: bool = False
        self.AutoVersion: bool = False
        self.VersionsCount: int = 0
        self.NoFitText: bool = False

    def clone(self) -> DocPr:
        lhs: DocPr = copy.copy(self)
        lhs.ActiveWritingStyle = self.ActiveWritingStyle.clone()
        lhs.MailMergeSettings = self.MailMergeSettings.clone()
        lhs.DocumentProtection = self.DocumentProtection.clone()
        lhs.WriteProtection = self.WriteProtection.clone()
        lhs.FootnotePr = attrcollectionextension.clone(self.FootnotePr)
        lhs.CompatibilityOptions = self.CompatibilityOptions.clone()
        lhs.ViewOptions = self.ViewOptions.clone()
        lhs.HyphenationOptions = self.HyphenationOptions.clone()
        lhs.StylePaneFormatFilterSettings = StylePaneFormatFilterSettings(self.StylePaneFormatFilterSettings.data)
        lhs.ThemeFontLanguages = self.ThemeFontLanguages.clone()
        lhs.MathProperties = self.MathProperties.clone()
        lhs.XmlNamespaces = self.XmlNamespaces.clone()
        lhs.XmlSchemaReferences = self.XmlSchemaReferences.clone()
        return lhs

    @property
    def is_book_fold(self) -> bool:
        return (self.MultiplePages == MultiplePagesType.BookFoldPrinting) or (
            self.MultiplePages == MultiplePagesType.BookFoldPrintingReverse
        )

    @property
    def is_gutter_side(self) -> bool:
        return (
            (not self.GutterAtTop)
            or (self.MultiplePages == MultiplePagesType.MirrorMargins)
            or (self.MultiplePages == MultiplePagesType.BookFoldPrinting)
            or (self.MultiplePages == MultiplePagesType.BookFoldPrintingReverse)
            or (self.MultiplePages == MultiplePagesType.TwoPagesPerSheet)
        )

    @property
    def show_revisions(self) -> bool:
        return (
            self.ShowMarkup
            or self.ShowAnnotations
            or self.ShowInsertionsDeletions
            or self.ShowFormatting
            or self.ShowInkAnnotations
        )

    @show_revisions.setter
    def show_revisions(self, value: bool) -> None:
        self.ShowMarkup = value
        self.ShowAnnotations = value
        self.ShowInsertionsDeletions = value
        self.ShowFormatting = value
        self.ShowInkAnnotations = value

    def update_embed_font_options(self, fontInfos: "FontInfoCollection") -> None:
        self.EmbedTrueTypeFonts = fontInfos.embed_true_type_fonts
        self.EmbedSystemFonts = fontInfos.embed_system_fonts
        self.SaveSubsetFonts = fontInfos.save_subset_fonts