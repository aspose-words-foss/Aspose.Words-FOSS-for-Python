from __future__ import annotations
from aspose.words_foss.model.styles.style import Style
from aspose.words_foss.model.styles.styletype import StyleType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections import dictionaryextension
    from aspose.words_foss.rw.html.css.rules.selectors.cssselector import CssSelector
    from aspose.words_foss.rw.html.css.documentstyleresolver.htmlselectorstylecachekey import HtmlSelectorStyleCacheKey
else:
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    HtmlSelectorStyleCacheKey = _lazy_import(globals(), 'HtmlSelectorStyleCacheKey', 'aspose.words_foss.rw.html.css.documentstyleresolver.htmlselectorstylecachekey', 'HtmlSelectorStyleCacheKey')


class HtmlSelectorStyleCache:
    __null_style: Style = Style.create(StyleType.Character)

    def __init__(self) -> None:
        self.__cached_styles: dict[HtmlSelectorStyleCacheKey, Style] = {}

    def add_style(self, selector: CssSelector, styleType: StyleType, style: Style) -> None:

        key = HtmlSelectorStyleCacheKey(selector, styleType)
        if style is None:
            style = HtmlSelectorStyleCache.__null_style
        self.__cached_styles[key] = style

    def get_style(self, selector: CssSelector, styleType: StyleType) -> Style:

        key = HtmlSelectorStyleCacheKey(selector, styleType)
        return dictionaryextension.get_value_or_null(self.__cached_styles, key)

    def is_null_substitute(self, style: Style) -> bool:
        return style is HtmlSelectorStyleCache.__null_style