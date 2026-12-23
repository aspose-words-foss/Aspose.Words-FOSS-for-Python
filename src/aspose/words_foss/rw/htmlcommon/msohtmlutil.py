from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import arrayutil
else:
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')

__elements_supported_by_ms_word: list[str] = [
    'a', 'acronym', 'address', 'applet', 'area', 'b', 'base', 'basefont', 'bdo', 'big',
    'blockquote', 'body', 'br', 'caption', 'cite', 'code', 'dd', 'del', 'dfn', 'dir', 'div', 'dl',
    'dt', 'em', 'font', 'form', 'frame', 'frameset', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'head',
    'hr', 'html', 'i', 'iframe', 'img', 'input', 'ins', 'isindex', 'kbd', 'label', 'legend', 'li',
    'link', 'listing', 'map', 'marquee', 'menu', 'meta', 'nobr', 'noframes', 'object', 'ol',
    'option', 'p', 'param', 'pre', 'q', 'rb', 'rp', 'rt', 'ruby', 's', 'samp', 'script', 'select',
    'small', 'span', 'strike', 'strong', 'style', 'sub', 'sup', 'table', 'tbody', 'td', 'textarea',
    'tfoot', 'th', 'thead', 'title', 'tr', 'tt', 'u', 'ul', 'var', 'wbr', 'xml', 'xmp',
]


def is_element_supported_by_ms_word(tag: str) -> bool:
    return arrayutil.binary_search(__elements_supported_by_ms_word, tag) >= 0