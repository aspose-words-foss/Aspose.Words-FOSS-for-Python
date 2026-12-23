from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.stringconstant import StringConstant
    from aspose.words_foss.model.fields.fieldresult.textresultapplier import TextResultApplier
else:
    StringConstant = _lazy_import(globals(), 'StringConstant', 'aspose.words_foss.model.fields.expressions.constants.stringconstant', 'StringConstant')
    TextResultApplier = _lazy_import(globals(), 'TextResultApplier', 'aspose.words_foss.model.fields.fieldresult.textresultapplier', 'TextResultApplier')

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.format.resultformat.ifieldresultformatapplier import IFieldResultFormatApplier


class FieldUpdateActionFormatResult(FieldUpdateAction):
    def __init__(self, field: 'Field') -> None:
        super().__init__(field)
        self.__format_applier: 'IFieldResultFormatApplier' = (
            self.field.format.get_field_result_format_provider().get_format_applier()
        )

    def perform(self) -> None:
        # First try to format result as a number, date etc.
        # If unsuccessful, only apply general formatting.
        result = StringConstant(self.field.result)
        ok, formatting_result = self.field.format.format_result(result)

        if ok:
            result_applier = TextResultApplier(self.field, formatting_result)
            result_applier.apply_result()
        else:
            # Apply result format.
            if self.__format_applier is not None:
                self.__format_applier.apply_format(self.field.get_field_result_range())

        self.field.update_context.join_old_result_nodes()