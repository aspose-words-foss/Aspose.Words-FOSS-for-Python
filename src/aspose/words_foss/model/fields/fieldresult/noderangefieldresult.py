from __future__ import annotations
from aspose.words_foss.model.fields.fieldresult.ifieldresult import IFieldResult
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.nodes.manipulation.nodetextcollector import NodeTextCollector
    from aspose.words_foss.model.fields.expressions.constants.stringconstant import StringConstant
else:
    NodeTextCollector = _lazy_import(globals(), 'NodeTextCollector', 'aspose.words_foss.model.nodes.manipulation.nodetextcollector', 'NodeTextCollector')
    StringConstant = _lazy_import(globals(), 'StringConstant', 'aspose.words_foss.model.fields.expressions.constants.stringconstant', 'StringConstant')


class NodeRangeFieldResult(IFieldResult):
    def __init__(self, nodeRange: NodeRange) -> None:
        self.__node_range: NodeRange = nodeRange

    def get_field_result_range(self) -> NodeRange:
        return self.__node_range

    def get_field_result_value(self) -> Constant:
        return StringConstant(NodeTextCollector.get_text(self.__node_range, True))