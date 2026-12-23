from __future__ import annotations
from dotnet.collections import IComparer
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.officecrypto.xmlattribute import XmlAttribute


class XmlAttributesComparer(IComparer):
    def compare(self, x: XmlAttribute, y: XmlAttribute) -> int:
        return x.compare_to(y)