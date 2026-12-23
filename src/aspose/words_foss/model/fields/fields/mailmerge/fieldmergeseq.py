from __future__ import annotations
from aspose.words_foss.model.fields.field import Field
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult import FieldUpdateActionApplyResult
    from aspose.words_foss.model.fields.fields.mailmerge.mergefieldutil import process_unused_field
else:
    FieldUpdateActionApplyResult = _lazy_import(globals(), 'FieldUpdateActionApplyResult', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult', 'FieldUpdateActionApplyResult')
    process_unused_field = _lazy_import(globals(), 'process_unused_field', 'aspose.words_foss.model.fields.fields.mailmerge.mergefieldutil', 'process_unused_field')


class FieldMergeSeq(Field):
    def update_core(self) -> FieldUpdateAction:
        value = self.updater.data_providers.get_value(self)
        if value is None:
            return process_unused_field(self, "«Merge Sequence #»")

        return FieldUpdateActionApplyResult(self, value)