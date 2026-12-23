from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes import nodeutil
    from aspose.words_foss.model.nodes.manipulation.nodejoinmode import NodeJoinMode
    from aspose.words_foss.model.fields.unlinkfieldreplacelistener import UnlinkFieldReplaceListener
else:
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')
    NodeJoinMode = _lazy_import(globals(), 'NodeJoinMode', 'aspose.words_foss.model.nodes.manipulation.nodejoinmode', 'NodeJoinMode')
    UnlinkFieldReplaceListener = _lazy_import(globals(), 'UnlinkFieldReplaceListener', 'aspose.words_foss.model.fields.unlinkfieldreplacelistener', 'UnlinkFieldReplaceListener')

if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.node import Node


class Field_partial_part_2:
    @property
    def has_result(self) -> bool:
        result_range = self.get_field_result_range()
        if result_range.is_void:
            return False
        for node in result_range:
            if result_range.start.node is node or result_range.end.node is node:
                continue
            if nodeutil.get_length(node) > 0:
                return True
        return False

    def remove(self) -> Node:
        from aspose.words_foss.model.fields.fieldreplacer import FieldReplacer
        return FieldReplacer.remove(self)

    def unlink(self) -> bool:
        if not self.is_unlinkable:
            return False
        from aspose.words_foss.model.fields.fieldunlinker import FieldUnlinker
        FieldUnlinker.unlink_field(self)
        return True

    def unlink_core(self) -> None:
        if not self.is_unlinkable:
            return
        from aspose.words_foss.model.fields.fieldreplacer import FieldReplacer
        FieldReplacer.replace_with_result(
            self, UnlinkFieldReplaceListener(self), NodeJoinMode.JoinToNextSibling
        )