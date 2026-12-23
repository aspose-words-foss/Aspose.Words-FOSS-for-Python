from __future__ import annotations
from aspose.words_foss.model.fields.field import Field
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fields.numbering.fieldnumutil import FieldNumUtil
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
else:
    FieldNumUtil = _lazy_import(globals(), 'FieldNumUtil', 'aspose.words_foss.model.fields.fields.numbering.fieldnumutil', 'FieldNumUtil')


class FieldAutoNumOut(Field):
    def get_fake_result(self) -> NodeRange:
        return FieldNumUtil.get_fake_result_node_range(self)