from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')


def are_non_zero(element: IHtmlElementProvider) -> bool:
    return not mathutil.is_zero(get_margins(element))


def get_default_h_1_vertical_margins(element: IHtmlElementProvider) -> float:
    nesting_level = 0
    max_nesting_level = 5
    parent = element.get_parent_element()
    while (parent is not None) and (nesting_level < max_nesting_level):
        if parent.element_name in ("article", "aside", "nav", "section"):
            nesting_level += 1
        parent = parent.get_parent_element()

    return get_default_heading_vertical_margins(nesting_level)


def get_default_heading_vertical_margins(headingLevel: int) -> float:
    margins = [0.67, 0.83, 1.0, 1.33, 1.67, 2.33]
    if 0 <= headingLevel < len(margins):
        return margins[headingLevel]
    return 1.0


def get_default_list_vertical_margins(element: IHtmlElementProvider) -> float:
    is_nested = False
    parent = element.get_parent_element()
    while (parent is not None) and (not is_nested):
        if parent.element_name in ("ol", "ul", "dir", "menu"):
            is_nested = True
        parent = parent.get_parent_element()
    return 0.0 if is_nested else 1.0


def get_margins(element: IHtmlElementProvider) -> float:
    name = element.element_name
    if name == "h1":
        return get_default_h_1_vertical_margins(element)
    if name == "h2":
        return get_default_heading_vertical_margins(1)
    if name == "h3":
        return get_default_heading_vertical_margins(2)
    if name == "h4":
        return get_default_heading_vertical_margins(3)
    if name == "h5":
        return get_default_heading_vertical_margins(4)
    if name == "h6":
        return get_default_heading_vertical_margins(5)
    if name in ("dir", "menu", "ol", "ul"):
        return get_default_list_vertical_margins(element)
    if name in ("blockquote", "dl", "figure", "listing", "plaintext", "pre", "xmp"):
        return 1.0
    if name == "p":
        # Implicit (anonymous) paragraphs do not have vertical margins.
        return 0.0 if element.is_implicit else 1.0
    if name == "hr":
        return 0.5
    return 0.0