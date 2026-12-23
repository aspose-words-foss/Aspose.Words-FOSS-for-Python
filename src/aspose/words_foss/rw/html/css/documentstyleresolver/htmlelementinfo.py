from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules import cssdeclarationcollection
    from aspose.words_foss.rw.html.css import htmlelementpart
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.cssdirection import CssDirection
    from aspose.words_foss.rw.html.css.cssdisplaytype import CssDisplayType
    from aspose.words_foss.rw.html.css.htmlelementdisplaystate import HtmlElementDisplayState
    from aspose.words_foss.rw.html.css.htmlelementpart import HtmlElementPart
    from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider
    from aspose.words_foss.rw.html.css.documentstyleresolver.pseudoelement.pseudoelementcontent import PseudoElementContent
    from aspose.words_foss.model.drawing.sized import SizeD
else:
    cssdeclarationcollection = _lazy_import(globals(), 'cssdeclarationcollection', 'aspose.words_foss.rw.html.css.rules', 'cssdeclarationcollection')
    htmlelementpart = _lazy_import(globals(), 'htmlelementpart', 'aspose.words_foss.rw.html.css', 'htmlelementpart')
    CssDirection = _lazy_import(globals(), 'CssDirection', 'aspose.words_foss.rw.html.css.cssdirection', 'CssDirection')
    CssDisplayType = _lazy_import(globals(), 'CssDisplayType', 'aspose.words_foss.rw.html.css.cssdisplaytype', 'CssDisplayType')
    HtmlElementDisplayState = _lazy_import(globals(), 'HtmlElementDisplayState', 'aspose.words_foss.rw.html.css.htmlelementdisplaystate', 'HtmlElementDisplayState')
    SizeD = _lazy_import(globals(), 'SizeD', 'aspose.words_foss.model.drawing.sized', 'SizeD')


class HtmlElementInfo(ABC):
    def __init__(self, element: IHtmlElementProvider, declarations: CssDeclarationCollection) -> None:
        self.ParentBlockElement: HtmlElementInfo = None
        self.IsBlockLevelElement: bool = False
        self.BlockLevelDirection: CssDirection = CssDirection(0)
        self.InlineLevelDirection: CssDirection = CssDirection(0)
        self.DisplayState: HtmlElementDisplayState = HtmlElementDisplayState(0)
        self.DisplayType: CssDisplayType = CssDisplayType(0)
        self.HasChildren: bool = False
        self.EffectiveSize: SizeD = SizeD()
        declarations.debug_check_all_computed()
        self.Element: IHtmlElementProvider = element
        self.__declarations: CssDeclarationCollection = declarations

    @property
    @abstractmethod
    def after_pseudo_element_declarations(self) -> CssDeclarationCollection:
        raise NotImplementedError

    @property
    @abstractmethod
    def before_pseudo_element_declarations(self) -> CssDeclarationCollection:
        raise NotImplementedError

    @property
    def declarations(self) -> CssDeclarationCollection:
        return self.get_declarations(htmlelementpart.HtmlElementPart.Element)

    @property
    @abstractmethod
    def generated_content(self) -> PseudoElementContent:
        raise NotImplementedError

    def get_declarations(self, part: HtmlElementPart) -> CssDeclarationCollection:
        if part == htmlelementpart.HtmlElementPart.Element:
            return self.__declarations
        if part == htmlelementpart.HtmlElementPart.Before:
            return self.before_pseudo_element_declarations
        if part == htmlelementpart.HtmlElementPart.After:
            return self.after_pseudo_element_declarations
        return cssdeclarationcollection.CssDeclarationCollection.Empty

    @property
    @abstractmethod
    def part(self) -> HtmlElementPart:
        raise NotImplementedError