from __future__ import annotations

from typing import overload

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import doublepal
    from aspose.words_foss.model.progress import progresscalculator
    from aspose.words_foss.model.progress.loadingprogresscalculator import LoadingProgressCalculator
    from aspose.words_foss.model.progress.stagedata import StageData
else:
    doublepal = _lazy_import(globals(), 'doublepal', 'aspose.foundation.base', 'doublepal')
    progresscalculator = _lazy_import(globals(), 'progresscalculator', 'aspose.words_foss.model.progress', 'progresscalculator')


class DocumentLoadingArgs:
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, stageData: StageData, progressCalculator: LoadingProgressCalculator, /) -> None: ...
    @overload
    def __init__(self, estimatedProgress: float, /) -> None: ...
    def __init__(self, stageData: StageData | float = ..., progressCalculator: LoadingProgressCalculator = ..., /) -> None:
        self.__estimated_progress = 0.0
        if progressCalculator is ...:
            if stageData is not ...:
                self.__estimated_progress = doublepal.trim(stageData, progresscalculator.ProgressCalculator.Precision)
        else:
            self.__estimated_progress = doublepal.trim(
                progressCalculator.get_estimated_progress(stageData),
                progresscalculator.ProgressCalculator.Precision,
            )

    @property
    def estimated_progress(self) -> float:
        return self.__estimated_progress

    @estimated_progress.setter
    def estimated_progress(self, value: float) -> None:
        self.__estimated_progress = value


from inspect import getattr_static as _static

DocumentLoadingArgs.__init__ = _api.keywords(_static(DocumentLoadingArgs, '__init__'), False, [[], ['stageData', 'progressCalculator'], ['estimatedProgress']])
