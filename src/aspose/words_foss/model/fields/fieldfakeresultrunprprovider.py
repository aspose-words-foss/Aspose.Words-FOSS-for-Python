from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.fields.ifieldrunprprovider import IFieldRunPrProvider
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting.runprexpandflags import RunPrExpandFlags
else:
    RunPrExpandFlags = _lazy_import(globals(), 'RunPrExpandFlags', 'aspose.words_foss.model.formatting.runprexpandflags', 'RunPrExpandFlags')

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.text.runpr import RunPr


class FieldFakeResultRunPrProvider(IFieldRunPrProvider):
    def __init__(self, field: Field) -> None:
        self.__field: Field = field

    def get_run_pr(self) -> RunPr:
        # Fake result run properties should be fully expanded since they are to be applied to runs
        # which do not belong to the model.
        return self.__field.start.get_expanded_run_pr(RunPrExpandFlags.Layout)