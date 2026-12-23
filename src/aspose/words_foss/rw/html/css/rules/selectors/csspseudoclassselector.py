from aspose.words_foss.rw.html.css.rules.selectors.csssimpleselector import CssSimpleSelector
from aspose.words_foss.rw.html.css.rules.selectors.cssselectorspecificity import CssSelectorSpecificity


class CssPseudoClassSelector(CssSimpleSelector):
    __specificity: CssSelectorSpecificity = CssSelectorSpecificity(0, 1, 0)

    @property
    def specificity(self) -> CssSelectorSpecificity:
        return self.__specificity