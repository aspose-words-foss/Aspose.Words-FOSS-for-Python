from __future__ import annotations
from aspose.words_foss.model.document.saveformat import SaveFormat
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.fonts.fontinfo import FontInfo
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')


def write_alt_name(fontInfo: FontInfo, builder: NrxXmlBuilder, sf: SaveFormat) -> None:

    if stringutil.has_chars(fontInfo.alt_name):
        # Use a containment test rather than an index search, so the result
        # does not depend on the platform's string search behaviour.
        alt_name = fontInfo.alt_name
        if "\0" in alt_name:
            alt_name = alt_name[:alt_name.index("\0")]

        builder.write_val("w:altName", alt_name)