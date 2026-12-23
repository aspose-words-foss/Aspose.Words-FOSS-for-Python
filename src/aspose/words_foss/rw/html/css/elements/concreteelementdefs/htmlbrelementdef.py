from __future__ import annotations
from typing import overload

from aspose.words_foss.rw.html.css.elements.htmlelementdef import HtmlElementDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
    from aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration import CssSpecifiedDeclaration
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider
    from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider
else:
    CssSpecifiedDeclaration = _lazy_import(globals(), 'CssSpecifiedDeclaration', 'aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration', 'CssSpecifiedDeclaration')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')


class HtmlBRElementDef(HtmlElementDef):
    def __init__(self, applyFormattingAsMsWord: bool) -> None:
        super().__init__()
        self.__apply_formatting_as_ms_word: bool = applyFormattingAsMsWord

    @overload
    def apply_styles(self, element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    @overload
    def apply_styles(self, element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    def apply_styles(self, element: IHtmlElementProvider | IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None:
        # Presentational hints.

        # "clear" attribute
        # MS Word processes the "clear" attribute and the "clear" CSS property in a non-standard way. In order to mimic
        # this behavior, we process these values at a higher level.
        if not self.__apply_formatting_as_ms_word:
            value = element.get_attribute_value("clear", "").lower()
            if value == "left":
                cssDeclarations.add_or_replace(CssSpecifiedDeclaration("clear", CssValue.left()))
            elif value == "right":
                cssDeclarations.add_or_replace(CssSpecifiedDeclaration("clear", CssValue.right()))
            elif value in ("all", "both"):
                cssDeclarations.add_or_replace(CssSpecifiedDeclaration("clear", CssValue.both()))
            else:
                # Other 'clear' attribute values are ignored.
                pass