from __future__ import annotations
from aspose.words_foss.rw.html.css.rules.selectors.cssselectorspecificity import CssSelectorSpecificity
from aspose.words_foss.rw.html.css.rules.selectors.csssimpleselector import CssSimpleSelector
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
    CssDocumentMode = _lazy_import(globals(), 'CssDocumentMode', 'aspose.words_foss.rw.html.css.cssdocumentmode', 'CssDocumentMode')


class CssIdSelector(CssSimpleSelector):
    __specificity: CssSelectorSpecificity = CssSelectorSpecificity(1, 0, 0)

    def __init__(self, id: str) -> None:
        super().__init__()
        self.__id: str = id

    @property
    def id(self) -> str:
        return self.__id

    def make_preferable_style_name(self) -> str:
        return self.__id

    def selects(self, element: IElementProvider, documentMode: CssDocumentMode) -> bool:
        id_attribute_value = element.get_attribute_value("id")
        if id_attribute_value is None:
            return False

        if documentMode == CssDocumentMode.Quirks:
            return stringutil.equals_ignore_case(self.__id, id_attribute_value)
        else:
            # Case-sensitive ordinal comparison.
            return self.__id == id_attribute_value

    @property
    def specificity(self) -> CssSelectorSpecificity:
        return CssIdSelector.__specificity

    def to_css(self) -> str:
        return "#" + cssescape.escape_identifier(self.__id)