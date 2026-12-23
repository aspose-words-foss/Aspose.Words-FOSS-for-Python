from __future__ import annotations
import copy

from aspose.words_foss.model.drawing.core.dml.path.idmlpathpart import IDmlPathPart
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.path.dmlpathparttype import DmlPathPartType
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
else:
    DmlPathPartType = _lazy_import(globals(), 'DmlPathPartType', 'aspose.words_foss.model.drawing.core.dml.path.dmlpathparttype', 'DmlPathPartType')


class DmlClose(IDmlPathPart):
    def clone(self) -> IDmlPathPart:
        return copy.copy(self)

    @property
    def path_part_type(self) -> DmlPathPartType:
        return DmlPathPartType.Close

    def write(self, builder: NrxXmlBuilder) -> None:
        builder.write_empty_element("a:close")