from __future__ import annotations

from typing import overload

from aspose.words_foss.rw.html.css.elements.htmlelementdef import HtmlElementDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
    from aspose.words_foss.rw.html.css.rules.values.csslengthvalue import CssLengthValue
    from aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration import CssSpecifiedDeclaration
    from aspose.words_foss.rw.html.css.cssunit import CssUnit
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider
    from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider
    from aspose.words_foss.model.lists.listlevel import ListLevel
else:
    CssLengthValue = _lazy_import(globals(), 'CssLengthValue', 'aspose.words_foss.rw.html.css.rules.values.csslengthvalue', 'CssLengthValue')
    CssSpecifiedDeclaration = _lazy_import(globals(), 'CssSpecifiedDeclaration', 'aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration', 'CssSpecifiedDeclaration')
    CssUnit = _lazy_import(globals(), 'CssUnit', 'aspose.words_foss.rw.html.css.cssunit', 'CssUnit')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    ListLevel = _lazy_import(globals(), 'ListLevel', 'aspose.words_foss.model.lists.listlevel', 'ListLevel')


class HtmlOLElementDef(HtmlElementDef):
    def __init__(self, applyFormattingAsMsWord: bool) -> None:
        super().__init__()
        self.__apply_formatting_as_ms_word: bool = applyFormattingAsMsWord

    @overload
    def apply_styles(self, element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    @overload
    def apply_styles(self, element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    def apply_styles(self, element: IHtmlElementProvider | IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None:
        # User agent (default) style.
        cssDeclarations.add_or_replace(CssSpecifiedDeclaration("display", CssValue.block()))

        # We use MS Word-specific list indent in our user agent.
        cssDeclarations.add_or_replace(
            CssSpecifiedDeclaration("-aw-padding-start", CssLengthValue(ListLevel.LeftIndent, CssUnit.Pt))
        )

        if self.__apply_formatting_as_ms_word:
            return

        cssDeclarations.add_or_replace(CssSpecifiedDeclaration("list-style-type", CssValue.decimal()))

        # Presentational hints.

        # "type" attribute
        value = element.get_attribute_value("type")
        if value == "1":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("list-style-type", CssValue.decimal()))
        elif value == "a":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("list-style-type", CssValue.lower_alpha()))
        elif value == "A":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("list-style-type", CssValue.upper_alpha()))
        elif value == "i":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("list-style-type", CssValue.lower_roman()))
        elif value == "I":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("list-style-type", CssValue.upper_roman()))
        else:
            # Other 'type' attribute values are ignored.
            pass