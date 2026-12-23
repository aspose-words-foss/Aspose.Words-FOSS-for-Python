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
    IHtmlElementProvider = _lazy_import(globals(), 'IHtmlElementProvider', 'aspose.words_foss.rw.html.ihtmlelementprovider', 'IHtmlElementProvider')
    ListLevel = _lazy_import(globals(), 'ListLevel', 'aspose.words_foss.model.lists.listlevel', 'ListLevel')


class HtmlULElementDef(HtmlElementDef):
    def __init__(self, applyFormattingAsMsWord: bool) -> None:
        super().__init__()
        self.__apply_formatting_as_ms_word: bool = applyFormattingAsMsWord

    @overload
    def apply_styles(self, element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    @overload
    def apply_styles(self, element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    def apply_styles(self, element: IHtmlElementProvider | IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None:
        if not isinstance(element, IHtmlElementProvider):
            HtmlElementDef.apply_styles(self, element, cssDeclarations)
            return

        # User agent (default) style.

        cssDeclarations.add_or_replace(CssSpecifiedDeclaration("display", CssValue.block()))

        # We use MS Word-specific list indent in our user agent.
        cssDeclarations.add_or_replace(CssSpecifiedDeclaration("-aw-padding-start", CssLengthValue(ListLevel.LeftIndent, CssUnit.Pt)))

        if self.__apply_formatting_as_ms_word:
            return

        nesting_level = 0
        max_nesting_level = 2
        parent = element.get_parent_element()
        while (parent is not None) and (nesting_level < max_nesting_level):
            if (parent.element_name == "ol") or \
                    (parent.element_name == "ul") or \
                    (parent.element_name == "dir") or \
                    (parent.element_name == "menu"):
                nesting_level += 1
            parent = parent.get_parent_element()

        if nesting_level == 0:
            list_style_type_value = CssValue.disc()
        elif nesting_level == 1:
            list_style_type_value = CssValue.circle()
        else:
            list_style_type_value = CssValue.square()
        cssDeclarations.add_or_replace(CssSpecifiedDeclaration("list-style-type", list_style_type_value))

        # Presentational hints.

        # "type" attribute
        type_value = element.get_attribute_value("type", "").lower()
        if type_value == "disc":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("list-style-type", CssValue.disc()))
        elif type_value == "circle":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("list-style-type", CssValue.circle()))
        elif type_value == "square":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("list-style-type", CssValue.square()))
        else:
            # Other 'type' attribute values are ignored.
            pass