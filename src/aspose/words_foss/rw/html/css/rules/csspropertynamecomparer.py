from __future__ import annotations

from dotnet.collections import IComparer
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html import htmlconstants
    from aspose.foundation.collections import dictionaryextension
    from dotnet.collections import SortedList
    from dotnet.globalization import CompareOptions
    from dotnet.globalization import CultureInfo
else:
    htmlconstants = _lazy_import(globals(), 'htmlconstants', 'aspose.words_foss.rw.html', 'htmlconstants')
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    SortedList = _lazy_import(globals(), 'SortedList', 'dotnet.collections', 'SortedList')
    CompareOptions = _lazy_import(globals(), 'CompareOptions', 'dotnet.globalization', 'CompareOptions')
    CultureInfo = _lazy_import(globals(), 'CultureInfo', 'dotnet.globalization', 'CultureInfo')


class CssPropertyNameComparer(IComparer):
    __property_order_list: SortedList[str, int]
    __css_property_order: list[str] = [
    'size', 'width', 'height', 'margin', 'margin-top', 'margin-right', 'margin-left',
    'margin-bottom', 'text-indent', 'text-align', 'page-break-before', 'page-break-inside',
    'page-break-after', 'line-height', 'widows', 'orphans', 'writing-mode', 'border',
    'border-style', 'border-width', 'border-color', 'border-top', 'border-top-style',
    'border-top-width', 'border-top-color', 'border-right', 'border-right-style',
    'border-right-width', 'border-right-color', 'border-left', 'border-left-style',
    'border-left-width', 'border-left-color', 'border-bottom', 'border-bottom-style',
    'border-bottom-width', 'border-bottom-color', 'padding', 'padding-top', 'padding-right',
    'padding-left', 'padding-bottom', 'font', 'font-family', 'font-size', 'font-weight',
    'font-style', 'font-variant', 'text-decoration', 'text-transform', 'letter-spacing',
    'vertical-align', 'color', 'background', 'background-color', 'display', 'list-style',
    'list-style-type', 'list-style-image', 'list-style-position', 'src',
]

    @classmethod
    def _static_init(cls) -> None:
        cls.__property_order_list = SortedList()
        order_index = 0
        for item in cls.__css_property_order:
            order_index += 1
            cls.__property_order_list.add(item, order_index)

    def compare(self, x: str, y: str) -> int:
        x_order_index = dictionaryextension.get_value_or_default(
            CssPropertyNameComparer.__property_order_list, x, 2147483647)
        y_order_index = dictionaryextension.get_value_or_default(
            CssPropertyNameComparer.__property_order_list, y, 2147483647)

        if (x_order_index != 2147483647) or (y_order_index != 2147483647):
            return (x_order_index > y_order_index) - (x_order_index < y_order_index)

        x_starts_with_aw_prefix = x.startswith(htmlconstants.AsposeVendorCssPrefix)
        y_starts_with_aw_prefix = y.startswith(htmlconstants.AsposeVendorCssPrefix)

        if x_starts_with_aw_prefix == y_starts_with_aw_prefix:
            return CultureInfo.invariant_culture.compare_info.compare(x, y, CompareOptions.None_)

        return -1 if x_starts_with_aw_prefix else 1


CssPropertyNameComparer._static_init()