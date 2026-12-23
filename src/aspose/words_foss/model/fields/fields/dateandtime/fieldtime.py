from __future__ import annotations

from aspose.words_foss.model.fields.field import Field
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.fields.expressions.constants.datetimeconstant import DateTimeConstant
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult import FieldUpdateActionApplyResult
else:
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    DateTimeConstant = _lazy_import(globals(), 'DateTimeConstant', 'aspose.words_foss.model.fields.expressions.constants.datetimeconstant', 'DateTimeConstant')
    FieldUpdateActionApplyResult = _lazy_import(globals(), 'FieldUpdateActionApplyResult', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult', 'FieldUpdateActionApplyResult')


class FieldTime(Field):
    def get_default_date_time_format(self) -> str:
        # Can't use .NET's standard specifier here as Word does not have them.
        return formatterpal.get_short_time_pattern_current()

    def update_core(self) -> FieldUpdateAction:
        return FieldUpdateActionApplyResult(
            self,
            DateTimeConstant(self.fetch_document().current_date_time_cache),
        )