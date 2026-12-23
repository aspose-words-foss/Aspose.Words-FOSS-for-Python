from __future__ import annotations

from aspose.words_foss.model.nrx.docxnamespace import DocxNamespace
from aspose.words_foss.model.nrx.docxnamespaces import DocxNamespaces
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.base import uriutil
    from aspose.words_foss.model.drawing.core.dml.dmlextension import DmlExtension
    from aspose.words_foss.rw.dml.writer.idmlshapewritercontext import IDmlShapeWriterContext
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    uriutil = _lazy_import(globals(), 'uriutil', 'aspose.foundation.base', 'uriutil')


def write_hlink(elementName: str, targetId: str, targetFrame: str, tooltip: str, extList: StringToObjDictionary[DmlExtension], writer: IDmlShapeWriterContext) -> None:
    # WORDSNET-23935 Hyperlink maximum length, determined experimentally.
    hyperlink_target_max_length = 2235

    if targetId is None:
        return

    is_iso_strict = writer.compliance == OoxmlComplianceCore.IsoStrict

    builder = writer.builder
    builder.start_element(elementName)
    builder.write_attribute("xmlns:a", DocxNamespaces.get_namespace(DocxNamespace.DrawingMLMain, is_iso_strict))
    # Escaping some characters in Href may cause the string to be extended beyond the maximum value.
    escaped = uriutil.escape_href(uriutil.unescape_href(targetId))
    if sum(2 if ord(ch) > 0xFFFF else 1 for ch in escaped) > hyperlink_target_max_length:
        targetId = ""
    # WORDSNET-5640 hLinkAddress can be empty per spec.
    hyperlink_target = writer.add_hyperlink_relationship(targetId) if stringutil.has_chars(targetId) else ""
    builder.write_attribute_string("r:id", hyperlink_target)
    builder.write_attribute("xmlns:r", DocxNamespaces.get_namespace(DocxNamespace.Relationships, is_iso_strict))
    builder.write_attribute("tgtFrame", targetFrame)
    builder.write_attribute("tooltip", tooltip)
    from aspose.words_foss.rw.dml.writer import dmlextensionlistwriter
    dmlextensionlistwriter.write(extList, writer)
    builder.end_element()