from __future__ import annotations
from aspose.words_foss.model.fields.field import Field
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
    from aspose.words_foss.model.fields.fields.mailmerge import mergefieldutil
else:
    mergefieldutil = _lazy_import(globals(), 'mergefieldutil', 'aspose.words_foss.model.fields.fields.mailmerge', 'mergefieldutil')


class FieldNext(Field):
    def update_core(self) -> FieldUpdateAction:
        return mergefieldutil.update_rule_field(self, "«Next Record»")