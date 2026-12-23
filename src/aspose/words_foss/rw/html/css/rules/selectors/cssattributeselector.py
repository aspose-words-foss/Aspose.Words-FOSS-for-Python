from __future__ import annotations
from aspose.words_foss.rw.html.css.rules.selectors.cssselectorspecificity import CssSelectorSpecificity
from aspose.words_foss.rw.html.css.rules.selectors.csssimpleselector import CssSimpleSelector
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import cssescape
    from aspose.words_foss.rw.html.css.rules.namespaces.cssnamespace import CssNamespace
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    cssescape = _lazy_import(globals(), 'cssescape', 'aspose.foundation.common', 'cssescape')
    CssNamespace = _lazy_import(globals(), 'CssNamespace', 'aspose.words_foss.rw.html.css.rules.namespaces.cssnamespace', 'CssNamespace')


class CssAttributeSelector(CssSimpleSelector):
    __specificity: CssSelectorSpecificity = CssSelectorSpecificity(0, 1, 0)

    def __init__(self, attributeNamespace: CssNamespace, attributeLocalName: str, selectorOperator: str, value: str) -> None:
        super().__init__()
        # If the "operator" parameter is specified, the "value" parameter must must be non-null but it may be an empty
        # string. If "operator" is empty, "value" must be null.

        self.attribute_namespace = attributeNamespace
        self.attribute_local_name = attributeLocalName
        self.__selector_operator: str = selectorOperator
        self.value = value

    @property
    def attribute_local_name(self) -> str:
        return self.__attribute_local_name

    @attribute_local_name.setter
    def attribute_local_name(self, value: str) -> None:
        self.__attribute_local_name = value

    @property
    def attribute_namespace(self) -> CssNamespace:
        return self.__attribute_namespace

    @attribute_namespace.setter
    def attribute_namespace(self, value: CssNamespace) -> None:
        self.__attribute_namespace = value

    def make_preferable_style_name(self) -> str:
        if stringutil.has_chars(self.__selector_operator):
            return self.attribute_local_name + self.__selector_operator + self.value
        return self.attribute_local_name

    @property
    def specificity(self) -> CssSelectorSpecificity:
        return self.__specificity

    def to_css(self) -> str:
        escaped_name = cssescape.escape_identifier(self.attribute_local_name)
        prefixed_name = self.attribute_namespace.get_prefixed_name(escaped_name, CssNamespace.Empty.name)

        if stringutil.has_chars(self.__selector_operator):
            escaped_value = cssescape.escape_double_quoted_string(self.value)
            return "[" + prefixed_name + self.__selector_operator + "\"" + escaped_value + "\"]"
        else:
            return "[" + prefixed_name + "]"

    @property
    def value(self) -> str:
        return self.__value

    @value.setter
    def value(self, value: str) -> None:
        self.__value = value