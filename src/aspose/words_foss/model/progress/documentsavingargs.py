from __future__ import annotations
from typing import overload

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.progress import progresscalculator
    from aspose.foundation.base import doublepal
    from aspose.words_foss.model.progress.savingprogresscalculator import SavingProgressCalculator
    from aspose.words_foss.model.progress.stagedata import StageData
else:
    progresscalculator = _lazy_import(globals(), 'progresscalculator', 'aspose.words_foss.model.progress', 'progresscalculator')
    doublepal = _lazy_import(globals(), 'doublepal', 'aspose.foundation.base', 'doublepal')


class DocumentSavingArgs:
    @overload
    def __init__(self) -> None: ...

    @overload
    def __init__(self, stageData: StageData, progressCalculator: SavingProgressCalculator, /) -> None: ...

    def __init__(self, stageData: StageData = ..., progressCalculator: SavingProgressCalculator = ..., /) -> None:
        self.__estimated_progress = 0.0
        if stageData is ... and progressCalculator is ...:
            return
        self.__estimated_progress = doublepal.trim(
            progressCalculator.get_estimated_progress(stageData),
            progresscalculator.ProgressCalculator.Precision,
        )

    @property
    def estimated_progress(self) -> float:
        return self.__estimated_progress


from inspect import getattr_static as _static

DocumentSavingArgs.__init__ = _api.keywords(_static(DocumentSavingArgs, '__init__'), False, [[], ['stageData', 'progressCalculator']])
