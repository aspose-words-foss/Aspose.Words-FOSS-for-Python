from __future__ import annotations
from aspose.words_foss.rw.html.css.rules.selectors.csspseudoclassselector import CssPseudoClassSelector
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import cssescape
    from aspose.words_foss.rw.html.css.cssdocumentmode import CssDocumentMode
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    cssescape = _lazy_import(globals(), 'cssescape', 'aspose.foundation.common', 'cssescape')


class CssLangSelector(CssPseudoClassSelector):
    def __init__(self, language: str) -> None:
        super().__init__()
        self.__language: str = language

    def make_preferable_style_name(self) -> str:
        return "lang(" + self.__language + ")"

    def selects(self, element: IElementProvider, documentMode: CssDocumentMode) -> bool:
        element_language = element.get_language()

        if stringutil.equals_ignore_case(element_language, self.__language):
            return True

        language_prefix = self.__language + "-"
        element_bytes = element_language.encode("utf-16-le", "surrogatepass")
        prefix_bytes = language_prefix.encode("utf-16-le", "surrogatepass")
        if len(element_bytes) < len(prefix_bytes):
            return False
        element_language_prefix = element_bytes[:len(prefix_bytes)].decode("utf-16-le", "surrogatepass")

        return stringutil.equals_ignore_case(element_language_prefix, language_prefix)

    def to_css(self) -> str:
        return ":lang(" + cssescape.escape_identifier(self.__language) + ")"