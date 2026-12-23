from __future__ import annotations
from aspose.words_foss.rw.html.css.properties.cssindividualsimplepropertydef import CssIndividualSimplePropertyDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css import cssutil
    from aspose.words_foss.rw.html.css.properties.csscascadecontext import CssCascadeContext
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.properties.cssvaluefilter import CssValueFilter
else:
    cssutil = _lazy_import(globals(), 'cssutil', 'aspose.words_foss.rw.html.css', 'cssutil')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    CssValueFilter = _lazy_import(globals(), 'CssValueFilter', 'aspose.words_foss.rw.html.css.properties.cssvaluefilter', 'CssValueFilter')


class CssTextAlignPropertyDef(CssIndividualSimplePropertyDef):
    def __init__(self) -> None:
        super().__init__(
            "text-align",
            True,
            CssValue.aw_start(),
            # This property also accepts custom alignment values ('-aw-start', '-aw-match-parent', '-aw-left', '-aw-right',
            # and '-aw-center'), but they are used internally and are not recognized in document CSS.
            CssValueFilter.values(
                CssValue.left(),
                CssValue.right(),
                CssValue.center(),
                CssValue.justify()))

    def to_computed_value_core(self, specifiedValue: CssPropertyValue, cssContex: CssCascadeContext) -> CssPropertyValue:
        computed_value = specifiedValue
        if specifiedValue.equals(CssValue.aw_match_parent()):
            parent_text_align_declaration = cssContex.parent_element_declarations["text-align"]
            if parent_text_align_declaration is None or parent_text_align_declaration.value.equals(CssValue.aw_start()):
                parent_direction = cssutil.get_direction(cssContex.parent_element_declarations)
                computed_value = cssutil.get_effective_aw_start_value(parent_direction)
            else:
                computed_value = parent_text_align_declaration.value
        return computed_value