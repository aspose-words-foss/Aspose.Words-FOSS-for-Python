from __future__ import annotations
from aspose.words_foss.rw.html.css.rules.selectors.csssimpleselector import CssSimpleSelector
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import cssescape
    from aspose.words_foss.rw.html.css.cssdocumentmode import CssDocumentMode
    from aspose.words_foss.rw.html.css.rules.selectors.cssselectorspecificity import CssSelectorSpecificity
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    cssescape = _lazy_import(globals(), 'cssescape', 'aspose.foundation.common', 'cssescape')
    CssDocumentMode = _lazy_import(globals(), 'CssDocumentMode', 'aspose.words_foss.rw.html.css.cssdocumentmode', 'CssDocumentMode')
    CssSelectorSpecificity = _lazy_import(globals(), 'CssSelectorSpecificity', 'aspose.words_foss.rw.html.css.rules.selectors.cssselectorspecificity', 'CssSelectorSpecificity')


class CssClassSelector(CssSimpleSelector):
    __specificity: CssSelectorSpecificity

    def __init__(self, className: str) -> None:
        super().__init__()
        self.__class_name: str = className

    @classmethod
    def _static_init(cls) -> None:
        cls.__specificity = CssSelectorSpecificity(0, 1, 0)

    @property
    def class_name(self) -> str:
        return self.__class_name

    def make_preferable_style_name(self) -> str:
        return self.__class_name

    def selects(self, element: IElementProvider, documentMode: CssDocumentMode) -> bool:
        classes = element.get_classes()
        if len(classes) == 0:
            return False
        for className in classes:
            if documentMode == CssDocumentMode.Quirks:
                if stringutil.equals_ignore_case(className, self.__class_name):
                    return True
            else:
                if className == self.__class_name:
                    return True
        return False

    @property
    def specificity(self) -> CssSelectorSpecificity:
        return CssClassSelector.__specificity

    def to_css(self) -> str:
        return "." + cssescape.escape_identifier(self.__class_name)


CssClassSelector._static_init()