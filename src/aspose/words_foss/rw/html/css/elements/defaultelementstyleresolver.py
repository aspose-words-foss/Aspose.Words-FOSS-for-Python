from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections import dictionaryextension
    from aspose.foundation.collections.generic.sortedstringlistgeneric import SortedStringListGeneric
    from aspose.foundation.common import w3cnamespaces
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
    from aspose.words_foss.rw.html.css.cssdocumentmode import CssDocumentMode
    from aspose.words_foss.rw.html.css.cssuseragentformatting import CssUserAgentFormatting
    from aspose.words_foss.rw.html.css.elements.elementdef import ElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlabbrelementdef import HtmlAbbrElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmladdresselementdef import HtmlAddressElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlaelementdef import HtmlAElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlarticleelementdef import HtmlArticleElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlasideelementdef import HtmlAsideElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlbdoelementdef import HtmlBdoElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlbelementdef import HtmlBElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlbigelementdef import HtmlBigElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlblockquoteelementdef import HtmlBlockquoteElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlbodyelementdef import HtmlBodyElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlbrelementdef import HtmlBRElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlcaptionelementdef import HtmlCaptionElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlcellelementdef import HtmlCellElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlcenterelementdef import HtmlCenterElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlciteelementdef import HtmlCiteElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlcodeelementdef import HtmlCodeElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlcolelementdef import HtmlColElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlcolgroupelementdef import HtmlColgroupElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlddelementdef import HtmlDdElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmldelelementdef import HtmlDelElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmldfnelementdef import HtmlDfnElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmldirelementdef import HtmlDirElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmldivelementdef import HtmlDivElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmldlelementdef import HtmlDlElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmldtelementdef import HtmlDtElementDef
    from aspose.words_foss.rw.html.css.elements.htmlelementdef import HtmlElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlembedelementdef import HtmlEmbedElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlemelementdef import HtmlEmElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlfigcaptionelementdef import HtmlFigcaptionElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlfigureelementdef import HtmlFigureElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlfontelementdef import HtmlFontElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlfooterelementdef import HtmlFooterElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlformelementdef import HtmlFormElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlh1elementdef import HtmlH1ElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlh2elementdef import HtmlH2ElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlh3elementdef import HtmlH3ElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlh4elementdef import HtmlH4ElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlh5elementdef import HtmlH5ElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlh6elementdef import HtmlH6ElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlheaderelementdef import HtmlHeaderElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlhgroupelementdef import HtmlHgroupElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlhrelementdef import HtmlHRElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlhtmlelementdef import HtmlHtmlElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlielementdef import HtmlIElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmliframeelementdef import HtmlIframeElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlimgelementdef import HtmlImgElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlinputelementdef import HtmlInputElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlinselementdef import HtmlInsElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlkbdelementdef import HtmlKbdElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmllegendelementdef import HtmlLegendElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmllielementdef import HtmlLIElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmllistingelementdef import HtmlListingElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlmarkelementdef import HtmlMarkElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlmarqueeelementdef import HtmlMarqueeElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlmenuelementdef import HtmlMenuElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlnavelementdef import HtmlNavElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlolelementdef import HtmlOLElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlpelementdef import HtmlPElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlplaintextelementdef import HtmlPlaintextElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlpreelementdef import HtmlPreElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlsampelementdef import HtmlSampElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlsectionelementdef import HtmlSectionElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlselectelementdef import HtmlSelectElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlselementdef import HtmlSElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlsmallelementdef import HtmlSmallElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlstrikeelementdef import HtmlStrikeElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlstrongelementdef import HtmlStrongElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlsubelementdef import HtmlSubElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlsummaryelementdef import HtmlSummaryElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlsupelementdef import HtmlSupElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmltableelementdef import HtmlTableElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmltablesectionelementdef import HtmlTableSectionElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmltextareaelementdef import HtmlTextareaElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmltrelementdef import HtmlTRElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlttelementdef import HtmlTtElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmluelementdef import HtmlUElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlulelementdef import HtmlULElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlvarelementdef import HtmlVarElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlvideoelementdef import HtmlVideoElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlxmpelementdef import HtmlXmpElementDef
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider
    from aspose.words_foss.rw.html.css.elements.svgelementdefs.svgelementdef import SvgElementDef
    from aspose.words_foss.rw.html.css.elements.concreteelementdefs.unknownelementdef import UnknownElementDef
else:
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    SortedStringListGeneric = _lazy_import(globals(), 'SortedStringListGeneric', 'aspose.foundation.collections.generic.sortedstringlistgeneric', 'SortedStringListGeneric')
    w3cnamespaces = _lazy_import(globals(), 'w3cnamespaces', 'aspose.foundation.common', 'w3cnamespaces')
    CssDeclarationCollectionBuilder = _lazy_import(globals(), 'CssDeclarationCollectionBuilder', 'aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder', 'CssDeclarationCollectionBuilder')
    HtmlAbbrElementDef = _lazy_import(globals(), 'HtmlAbbrElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlabbrelementdef', 'HtmlAbbrElementDef')
    HtmlAddressElementDef = _lazy_import(globals(), 'HtmlAddressElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmladdresselementdef', 'HtmlAddressElementDef')
    HtmlAElementDef = _lazy_import(globals(), 'HtmlAElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlaelementdef', 'HtmlAElementDef')
    HtmlArticleElementDef = _lazy_import(globals(), 'HtmlArticleElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlarticleelementdef', 'HtmlArticleElementDef')
    HtmlAsideElementDef = _lazy_import(globals(), 'HtmlAsideElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlasideelementdef', 'HtmlAsideElementDef')
    HtmlBdoElementDef = _lazy_import(globals(), 'HtmlBdoElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlbdoelementdef', 'HtmlBdoElementDef')
    HtmlBElementDef = _lazy_import(globals(), 'HtmlBElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlbelementdef', 'HtmlBElementDef')
    HtmlBigElementDef = _lazy_import(globals(), 'HtmlBigElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlbigelementdef', 'HtmlBigElementDef')
    HtmlBlockquoteElementDef = _lazy_import(globals(), 'HtmlBlockquoteElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlblockquoteelementdef', 'HtmlBlockquoteElementDef')
    HtmlBodyElementDef = _lazy_import(globals(), 'HtmlBodyElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlbodyelementdef', 'HtmlBodyElementDef')
    HtmlBRElementDef = _lazy_import(globals(), 'HtmlBRElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlbrelementdef', 'HtmlBRElementDef')
    HtmlCaptionElementDef = _lazy_import(globals(), 'HtmlCaptionElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlcaptionelementdef', 'HtmlCaptionElementDef')
    HtmlCellElementDef = _lazy_import(globals(), 'HtmlCellElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlcellelementdef', 'HtmlCellElementDef')
    HtmlCenterElementDef = _lazy_import(globals(), 'HtmlCenterElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlcenterelementdef', 'HtmlCenterElementDef')
    HtmlCiteElementDef = _lazy_import(globals(), 'HtmlCiteElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlciteelementdef', 'HtmlCiteElementDef')
    HtmlCodeElementDef = _lazy_import(globals(), 'HtmlCodeElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlcodeelementdef', 'HtmlCodeElementDef')
    HtmlColElementDef = _lazy_import(globals(), 'HtmlColElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlcolelementdef', 'HtmlColElementDef')
    HtmlColgroupElementDef = _lazy_import(globals(), 'HtmlColgroupElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlcolgroupelementdef', 'HtmlColgroupElementDef')
    HtmlDdElementDef = _lazy_import(globals(), 'HtmlDdElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlddelementdef', 'HtmlDdElementDef')
    HtmlDelElementDef = _lazy_import(globals(), 'HtmlDelElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmldelelementdef', 'HtmlDelElementDef')
    HtmlDfnElementDef = _lazy_import(globals(), 'HtmlDfnElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmldfnelementdef', 'HtmlDfnElementDef')
    HtmlDirElementDef = _lazy_import(globals(), 'HtmlDirElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmldirelementdef', 'HtmlDirElementDef')
    HtmlDivElementDef = _lazy_import(globals(), 'HtmlDivElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmldivelementdef', 'HtmlDivElementDef')
    HtmlDlElementDef = _lazy_import(globals(), 'HtmlDlElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmldlelementdef', 'HtmlDlElementDef')
    HtmlDtElementDef = _lazy_import(globals(), 'HtmlDtElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmldtelementdef', 'HtmlDtElementDef')
    HtmlEmbedElementDef = _lazy_import(globals(), 'HtmlEmbedElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlembedelementdef', 'HtmlEmbedElementDef')
    HtmlEmElementDef = _lazy_import(globals(), 'HtmlEmElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlemelementdef', 'HtmlEmElementDef')
    HtmlFigcaptionElementDef = _lazy_import(globals(), 'HtmlFigcaptionElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlfigcaptionelementdef', 'HtmlFigcaptionElementDef')
    HtmlFigureElementDef = _lazy_import(globals(), 'HtmlFigureElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlfigureelementdef', 'HtmlFigureElementDef')
    HtmlFontElementDef = _lazy_import(globals(), 'HtmlFontElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlfontelementdef', 'HtmlFontElementDef')
    HtmlFooterElementDef = _lazy_import(globals(), 'HtmlFooterElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlfooterelementdef', 'HtmlFooterElementDef')
    HtmlFormElementDef = _lazy_import(globals(), 'HtmlFormElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlformelementdef', 'HtmlFormElementDef')
    HtmlH1ElementDef = _lazy_import(globals(), 'HtmlH1ElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlh1elementdef', 'HtmlH1ElementDef')
    HtmlH2ElementDef = _lazy_import(globals(), 'HtmlH2ElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlh2elementdef', 'HtmlH2ElementDef')
    HtmlH3ElementDef = _lazy_import(globals(), 'HtmlH3ElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlh3elementdef', 'HtmlH3ElementDef')
    HtmlH4ElementDef = _lazy_import(globals(), 'HtmlH4ElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlh4elementdef', 'HtmlH4ElementDef')
    HtmlH5ElementDef = _lazy_import(globals(), 'HtmlH5ElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlh5elementdef', 'HtmlH5ElementDef')
    HtmlH6ElementDef = _lazy_import(globals(), 'HtmlH6ElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlh6elementdef', 'HtmlH6ElementDef')
    HtmlHeaderElementDef = _lazy_import(globals(), 'HtmlHeaderElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlheaderelementdef', 'HtmlHeaderElementDef')
    HtmlHgroupElementDef = _lazy_import(globals(), 'HtmlHgroupElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlhgroupelementdef', 'HtmlHgroupElementDef')
    HtmlHRElementDef = _lazy_import(globals(), 'HtmlHRElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlhrelementdef', 'HtmlHRElementDef')
    HtmlHtmlElementDef = _lazy_import(globals(), 'HtmlHtmlElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlhtmlelementdef', 'HtmlHtmlElementDef')
    HtmlIElementDef = _lazy_import(globals(), 'HtmlIElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlielementdef', 'HtmlIElementDef')
    HtmlIframeElementDef = _lazy_import(globals(), 'HtmlIframeElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmliframeelementdef', 'HtmlIframeElementDef')
    HtmlImgElementDef = _lazy_import(globals(), 'HtmlImgElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlimgelementdef', 'HtmlImgElementDef')
    HtmlInputElementDef = _lazy_import(globals(), 'HtmlInputElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlinputelementdef', 'HtmlInputElementDef')
    HtmlInsElementDef = _lazy_import(globals(), 'HtmlInsElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlinselementdef', 'HtmlInsElementDef')
    HtmlKbdElementDef = _lazy_import(globals(), 'HtmlKbdElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlkbdelementdef', 'HtmlKbdElementDef')
    HtmlLegendElementDef = _lazy_import(globals(), 'HtmlLegendElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmllegendelementdef', 'HtmlLegendElementDef')
    HtmlLIElementDef = _lazy_import(globals(), 'HtmlLIElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmllielementdef', 'HtmlLIElementDef')
    HtmlListingElementDef = _lazy_import(globals(), 'HtmlListingElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmllistingelementdef', 'HtmlListingElementDef')
    HtmlMarkElementDef = _lazy_import(globals(), 'HtmlMarkElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlmarkelementdef', 'HtmlMarkElementDef')
    HtmlMarqueeElementDef = _lazy_import(globals(), 'HtmlMarqueeElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlmarqueeelementdef', 'HtmlMarqueeElementDef')
    HtmlMenuElementDef = _lazy_import(globals(), 'HtmlMenuElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlmenuelementdef', 'HtmlMenuElementDef')
    HtmlNavElementDef = _lazy_import(globals(), 'HtmlNavElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlnavelementdef', 'HtmlNavElementDef')
    HtmlOLElementDef = _lazy_import(globals(), 'HtmlOLElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlolelementdef', 'HtmlOLElementDef')
    HtmlPElementDef = _lazy_import(globals(), 'HtmlPElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlpelementdef', 'HtmlPElementDef')
    HtmlPlaintextElementDef = _lazy_import(globals(), 'HtmlPlaintextElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlplaintextelementdef', 'HtmlPlaintextElementDef')
    HtmlPreElementDef = _lazy_import(globals(), 'HtmlPreElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlpreelementdef', 'HtmlPreElementDef')
    HtmlSampElementDef = _lazy_import(globals(), 'HtmlSampElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlsampelementdef', 'HtmlSampElementDef')
    HtmlSectionElementDef = _lazy_import(globals(), 'HtmlSectionElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlsectionelementdef', 'HtmlSectionElementDef')
    HtmlSelectElementDef = _lazy_import(globals(), 'HtmlSelectElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlselectelementdef', 'HtmlSelectElementDef')
    HtmlSElementDef = _lazy_import(globals(), 'HtmlSElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlselementdef', 'HtmlSElementDef')
    HtmlSmallElementDef = _lazy_import(globals(), 'HtmlSmallElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlsmallelementdef', 'HtmlSmallElementDef')
    HtmlStrikeElementDef = _lazy_import(globals(), 'HtmlStrikeElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlstrikeelementdef', 'HtmlStrikeElementDef')
    HtmlStrongElementDef = _lazy_import(globals(), 'HtmlStrongElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlstrongelementdef', 'HtmlStrongElementDef')
    HtmlSubElementDef = _lazy_import(globals(), 'HtmlSubElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlsubelementdef', 'HtmlSubElementDef')
    HtmlSummaryElementDef = _lazy_import(globals(), 'HtmlSummaryElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlsummaryelementdef', 'HtmlSummaryElementDef')
    HtmlSupElementDef = _lazy_import(globals(), 'HtmlSupElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlsupelementdef', 'HtmlSupElementDef')
    HtmlTableElementDef = _lazy_import(globals(), 'HtmlTableElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmltableelementdef', 'HtmlTableElementDef')
    HtmlTableSectionElementDef = _lazy_import(globals(), 'HtmlTableSectionElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmltablesectionelementdef', 'HtmlTableSectionElementDef')
    HtmlTextareaElementDef = _lazy_import(globals(), 'HtmlTextareaElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmltextareaelementdef', 'HtmlTextareaElementDef')
    HtmlTRElementDef = _lazy_import(globals(), 'HtmlTRElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmltrelementdef', 'HtmlTRElementDef')
    HtmlTtElementDef = _lazy_import(globals(), 'HtmlTtElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlttelementdef', 'HtmlTtElementDef')
    HtmlUElementDef = _lazy_import(globals(), 'HtmlUElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmluelementdef', 'HtmlUElementDef')
    HtmlULElementDef = _lazy_import(globals(), 'HtmlULElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlulelementdef', 'HtmlULElementDef')
    HtmlVarElementDef = _lazy_import(globals(), 'HtmlVarElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlvarelementdef', 'HtmlVarElementDef')
    HtmlVideoElementDef = _lazy_import(globals(), 'HtmlVideoElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlvideoelementdef', 'HtmlVideoElementDef')
    HtmlXmpElementDef = _lazy_import(globals(), 'HtmlXmpElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.htmlxmpelementdef', 'HtmlXmpElementDef')
    SvgElementDef = _lazy_import(globals(), 'SvgElementDef', 'aspose.words_foss.rw.html.css.elements.svgelementdefs.svgelementdef', 'SvgElementDef')
    UnknownElementDef = _lazy_import(globals(), 'UnknownElementDef', 'aspose.words_foss.rw.html.css.elements.concreteelementdefs.unknownelementdef', 'UnknownElementDef')


class DefaultElementStyleResolver:
    def __init__(self, documentMode: CssDocumentMode, omittedFormatting: CssUserAgentFormatting, applyFormattingAsMsWord: bool) -> None:
        self.__document_mode: CssDocumentMode = documentMode
        self.__omitted_formatting: CssUserAgentFormatting = omittedFormatting
        self.__apply_formatting_as_ms_word: bool = applyFormattingAsMsWord
        self.__unknown_element_def: UnknownElementDef = None
        self.__html_element_defs: SortedStringListGeneric[HtmlElementDef] = None
        self.__svg_element_def: SvgElementDef = None

    def fill_element_defs(self) -> None:
        if self.__html_element_defs is not None:
            return

        self.__html_element_defs = SortedStringListGeneric(False)
        self.__html_element_defs.add("a", HtmlAElementDef(self.__apply_formatting_as_ms_word))
        self.__html_element_defs.add("abbr", HtmlAbbrElementDef())
        self.__html_element_defs.add("address", HtmlAddressElementDef())
        self.__html_element_defs.add("article", HtmlArticleElementDef())
        self.__html_element_defs.add("aside", HtmlAsideElementDef())
        self.__html_element_defs.add("applet", HtmlEmbedElementDef())
        self.__html_element_defs.add("b", HtmlBElementDef())
        self.__html_element_defs.add("big", HtmlBigElementDef())
        self.__html_element_defs.add("bdo", HtmlBdoElementDef())
        self.__html_element_defs.add("blockquote", HtmlBlockquoteElementDef(self.__apply_formatting_as_ms_word))
        self.__html_element_defs.add("body", HtmlBodyElementDef())
        self.__html_element_defs.add("br", HtmlBRElementDef(self.__apply_formatting_as_ms_word))
        self.__html_element_defs.add("caption", HtmlCaptionElementDef())
        self.__html_element_defs.add("center", HtmlCenterElementDef())
        self.__html_element_defs.add("cite", HtmlCiteElementDef())
        self.__html_element_defs.add("code", HtmlCodeElementDef())
        self.__html_element_defs.add("col", HtmlColElementDef())
        self.__html_element_defs.add("colgroup", HtmlColgroupElementDef())
        self.__html_element_defs.add("del", HtmlDelElementDef())
        self.__html_element_defs.add("dfn", HtmlDfnElementDef())
        self.__html_element_defs.add("dir", HtmlDirElementDef())
        self.__html_element_defs.add("div", HtmlDivElementDef())
        self.__html_element_defs.add("dd", HtmlDdElementDef())
        self.__html_element_defs.add("dl", HtmlDlElementDef())
        self.__html_element_defs.add("dt", HtmlDtElementDef())
        self.__html_element_defs.add("em", HtmlEmElementDef())
        self.__html_element_defs.add("embed", HtmlEmbedElementDef())
        self.__html_element_defs.add("figcaption", HtmlFigcaptionElementDef())
        self.__html_element_defs.add("figure", HtmlFigureElementDef())
        self.__html_element_defs.add("font", HtmlFontElementDef())
        self.__html_element_defs.add("footer", HtmlFooterElementDef())
        self.__html_element_defs.add("form", HtmlFormElementDef(self.__document_mode))
        self.__html_element_defs.add("h1", HtmlH1ElementDef(self.__apply_formatting_as_ms_word))
        self.__html_element_defs.add("h2", HtmlH2ElementDef(self.__apply_formatting_as_ms_word))
        self.__html_element_defs.add("h3", HtmlH3ElementDef(self.__apply_formatting_as_ms_word))
        self.__html_element_defs.add("h4", HtmlH4ElementDef(self.__apply_formatting_as_ms_word))
        self.__html_element_defs.add("h5", HtmlH5ElementDef(self.__apply_formatting_as_ms_word))
        self.__html_element_defs.add("h6", HtmlH6ElementDef(self.__apply_formatting_as_ms_word))
        self.__html_element_defs.add("header", HtmlHeaderElementDef())
        self.__html_element_defs.add("hgroup", HtmlHgroupElementDef())
        self.__html_element_defs.add("hr", HtmlHRElementDef())
        self.__html_element_defs.add("html", HtmlHtmlElementDef())
        self.__html_element_defs.add("i", HtmlIElementDef())
        self.__html_element_defs.add("iframe", HtmlIframeElementDef())
        self.__html_element_defs.add("img", HtmlImgElementDef(self.__document_mode))
        self.__html_element_defs.add("input", HtmlInputElementDef(self.__document_mode))
        self.__html_element_defs.add("ins", HtmlInsElementDef())
        self.__html_element_defs.add("kbd", HtmlKbdElementDef())
        self.__html_element_defs.add("legend", HtmlLegendElementDef())
        self.__html_element_defs.add("li", HtmlLIElementDef(self.__apply_formatting_as_ms_word))
        self.__html_element_defs.add("listing", HtmlListingElementDef())
        self.__html_element_defs.add("mark", HtmlMarkElementDef())
        self.__html_element_defs.add("marquee", HtmlMarqueeElementDef())
        self.__html_element_defs.add("menu", HtmlMenuElementDef())
        self.__html_element_defs.add("nav", HtmlNavElementDef())
        self.__html_element_defs.add("object", HtmlImgElementDef(self.__document_mode))
        self.__html_element_defs.add("ol", HtmlOLElementDef(self.__apply_formatting_as_ms_word))
        self.__html_element_defs.add("p", HtmlPElementDef())
        self.__html_element_defs.add("plaintext", HtmlPlaintextElementDef())
        self.__html_element_defs.add("pre", HtmlPreElementDef())
        self.__html_element_defs.add("s", HtmlSElementDef())
        self.__html_element_defs.add("samp", HtmlSampElementDef())
        self.__html_element_defs.add("section", HtmlSectionElementDef())
        self.__html_element_defs.add("select", HtmlSelectElementDef())
        self.__html_element_defs.add("small", HtmlSmallElementDef())
        self.__html_element_defs.add("strike", HtmlStrikeElementDef())
        self.__html_element_defs.add("strong", HtmlStrongElementDef())
        self.__html_element_defs.add("sub", HtmlSubElementDef(self.__apply_formatting_as_ms_word))
        self.__html_element_defs.add("summary", HtmlSummaryElementDef())
        self.__html_element_defs.add("sup", HtmlSupElementDef(self.__apply_formatting_as_ms_word))
        self.__html_element_defs.add("table", HtmlTableElementDef(self.__document_mode))
        self.__html_element_defs.add("tbody", HtmlTableSectionElementDef())
        self.__html_element_defs.add("td", HtmlCellElementDef(self.__document_mode))
        self.__html_element_defs.add("textarea", HtmlTextareaElementDef())
        self.__html_element_defs.add("tfoot", HtmlTableSectionElementDef())
        self.__html_element_defs.add("th", HtmlCellElementDef(self.__document_mode))
        self.__html_element_defs.add("thead", HtmlTableSectionElementDef())
        self.__html_element_defs.add("tr", HtmlTRElementDef())
        self.__html_element_defs.add("tt", HtmlTtElementDef())
        self.__html_element_defs.add("u", HtmlUElementDef())
        self.__html_element_defs.add("ul", HtmlULElementDef(self.__apply_formatting_as_ms_word))
        self.__html_element_defs.add("var", HtmlVarElementDef())
        self.__html_element_defs.add("video", HtmlVideoElementDef())
        self.__html_element_defs.add("xmp", HtmlXmpElementDef())

        self.__unknown_element_def = UnknownElementDef()

        self.__svg_element_def = SvgElementDef()

    def get_declarations(self, element: IElementProvider) -> CssDeclarationCollection:
        self.fill_element_defs()

        result = CssDeclarationCollectionBuilder()

        if element.element_namespace == w3cnamespaces.Svg:
            self.__svg_element_def.apply_default_css(element, result, self.__omitted_formatting)
        else:
            self.get_html_element_def(element).apply_default_css(element, result, self.__omitted_formatting)

        return result.get_declarations()

    def get_html_element_def(self, element: IElementProvider) -> ElementDef:
        element_def = dictionaryextension.get_value_or_null(self.__html_element_defs, element.element_name)
        return element_def if element_def is not None else self.__unknown_element_def