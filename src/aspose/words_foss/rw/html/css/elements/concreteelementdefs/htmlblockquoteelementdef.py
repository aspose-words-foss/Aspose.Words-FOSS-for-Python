from __future__ import annotations

from typing import overload

from aspose.words_foss.rw.html.css.elements.htmlelementdef import HtmlElementDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
    from aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration import CssSpecifiedDeclaration
    from aspose.words_foss.rw.html.css.rules.values.csslengthvalue import CssLengthValue
    from aspose.words_foss.rw.html.css.cssunit import CssUnit
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider
else:
    CssDeclarationCollectionBuilder = _lazy_import(globals(), 'CssDeclarationCollectionBuilder', 'aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder', 'CssDeclarationCollectionBuilder')
    CssSpecifiedDeclaration = _lazy_import(globals(), 'CssSpecifiedDeclaration', 'aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration', 'CssSpecifiedDeclaration')
    CssLengthValue = _lazy_import(globals(), 'CssLengthValue', 'aspose.words_foss.rw.html.css.rules.values.csslengthvalue', 'CssLengthValue')
    CssUnit = _lazy_import(globals(), 'CssUnit', 'aspose.words_foss.rw.html.css.cssunit', 'CssUnit')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    IHtmlElementProvider = _lazy_import(globals(), 'IHtmlElementProvider', 'aspose.words_foss.rw.html.ihtmlelementprovider', 'IHtmlElementProvider')


class HtmlBlockquoteElementDef(HtmlElementDef):
    def __init__(self, applyFormattingAsMsWord: bool) -> None:
        super().__init__()

        default_style_builder = CssDeclarationCollectionBuilder()

        default_style_builder.add(CssSpecifiedDeclaration("display", CssValue.block()))

        if applyFormattingAsMsWord:
            # MS Word uses the following default margins for `blockquote` elements.

            horizontal_margin = CssLengthValue(36.0, CssUnit.Pt)
            default_style_builder.add(CssSpecifiedDeclaration("margin-left", horizontal_margin))
            default_style_builder.add(CssSpecifiedDeclaration("margin-right", horizontal_margin))

            vertical_margin = CssLengthValue(5.0, CssUnit.Pt)
            default_style_builder.add(CssSpecifiedDeclaration("margin-top", vertical_margin))
            default_style_builder.add(CssSpecifiedDeclaration("margin-bottom", vertical_margin))
        else:
            # Default margins as specified by the HTML standard.
            margin = CssLengthValue(40.0, CssUnit.Px)
            default_style_builder.add(CssSpecifiedDeclaration("margin-left", margin))
            default_style_builder.add(CssSpecifiedDeclaration("margin-right", margin))

        self.__default_declarations: CssDeclarationCollection = default_style_builder.get_declarations()

    @overload
    def apply_styles(self, element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    @overload
    def apply_styles(self, element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    def apply_styles(self, element: IHtmlElementProvider | IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None:
        if not isinstance(element, IHtmlElementProvider):
            HtmlElementDef.apply_styles(self, element, cssDeclarations)
            return
        cssDeclarations.add_or_replace(self.__default_declarations)