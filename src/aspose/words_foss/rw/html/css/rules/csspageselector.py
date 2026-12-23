from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import cssescape
else:
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    cssescape = _lazy_import(globals(), 'cssescape', 'aspose.foundation.common', 'cssescape')


class CssPageSelector:
    def __init__(self, pageNames: list[str]) -> None:
        self.__page_names: list[str] = pageNames

    def has_page_names(self) -> bool:
        return (self.__page_names is not None) and (len(self.__page_names) > 0)

    def matches(self, pageName: str) -> bool:
        # According to the specification, the reserved keyword "auto" is a valid selector but it doesn't match any page.
        # This is because "auto" is the default value of the "page" CSS property.
        if stringutil.ascii_lower_case(pageName) == "auto":
            return False

        # Check if this selector matches every page.
        if self.__page_names is None:
            return True

        for accepted_page_name in self.__page_names:
            if accepted_page_name == pageName:
                return True

        return False

    def to_css(self) -> str:
        # An empty selector. Matches any page.
        if self.__page_names is None:
            return ""

        # According to the specification, the reserved keyword "auto" is a valid selector but it doesn't match any
        # page. We use it as a placeholder for selectors that we recognize but don't support.
        if len(self.__page_names) == 0:
            return "auto"

        # List of page names (CSS identifiers).
        list = StringBuilder()
        for page_name in self.__page_names:
            if list.length > 0:
                list.append(", ")
            list.append(cssescape.escape_identifier(page_name))
        return list.to_string()