from __future__ import annotations
from aspose.words_foss.model.nodes.manipulation.ifieldremoverfilter import IFieldRemoverFilter
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.nodes.fieldchar import FieldChar
    from aspose.words_foss.model.fields.fieldseparatorpresence import FieldSeparatorPresence
    from aspose.words_foss.model.fields.fieldutil import get_separator_presence
else:
    FieldSeparatorPresence = _lazy_import(globals(), 'FieldSeparatorPresence', 'aspose.words_foss.model.fields.fieldseparatorpresence', 'FieldSeparatorPresence')
    get_separator_presence = _lazy_import(globals(), 'get_separator_presence', 'aspose.words_foss.model.fields.fieldutil', 'get_separator_presence')


class FieldRemoverRetainFwrFieldsFilter(IFieldRemoverFilter):
    Instance: IFieldRemoverFilter

    @classmethod
    def _static_init(cls) -> None:
        cls.Instance = cls()

    def __init__(self) -> None:
        pass

    def need_replace_field_with_result(self, fieldChar: FieldChar) -> bool:
        return get_separator_presence(fieldChar.field_type) != FieldSeparatorPresence.Never


FieldRemoverRetainFwrFieldsFilter._static_init()