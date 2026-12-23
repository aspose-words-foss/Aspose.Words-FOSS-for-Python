from __future__ import annotations
import typing
from typing import Generic, TypeVar, TYPE_CHECKING, overload

from aspose.foundation.base import debug
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import doublepal
    from dotnet.encoding import streams
    from aspose.words_foss.model.progress.progresscalculator import ProgressCalculator
    from aspose.words_foss.model.progress.stagedata import StageData
else:
    doublepal = _lazy_import(globals(), 'doublepal', 'aspose.foundation.base', 'doublepal')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    ProgressCalculator = _lazy_import(globals(), 'ProgressCalculator', 'aspose.words_foss.model.progress.progresscalculator', 'ProgressCalculator')
    StageData = _lazy_import(globals(), 'StageData', 'aspose.words_foss.model.progress.stagedata', 'StageData')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.document import Document
    from aspose.words_foss.model.document.documentbase import DocumentBase

CallbackType = TypeVar("CallbackType")
ArgsType = TypeVar("ArgsType")


class ProgressProcessorBase(Generic[CallbackType, ArgsType]):
    __overall_key: int = 0
    __completed_progress_percentages: float = 100.0

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, docBase: "DocumentBase", callback: CallbackType, stageType: int, /) -> None: ...
    def __init__(self, docBase: "DocumentBase" = ..., callback: CallbackType = ..., stageType: int = ..., /) -> None:
        self._doc: "Document" = None
        self._callback: CallbackType = None
        self.__stage_type: int = 0
        self.__progress_by_stages: dict[int, float] = {}
        if docBase is ...:
            return
        from aspose.words_foss.model.document.document import Document
        doc = docBase if isinstance(docBase, Document) else None
        if doc is None:
            return
        self._doc = doc
        self.__stage_type = stageType
        self._callback = callback

    def add_or_update_progress_to_map(self, stageType: int, progress: float) -> None:
        self.__progress_by_stages[stageType] = progress

    def execute_callback(self, args: ArgsType) -> None:
        raise NotImplementedError

    @overload
    def get_actual_stage_data(self, processedNodesCount: int, totalNodesCount: int, progressCalculator: ProgressCalculator, /) -> StageData: ...
    @overload
    def get_actual_stage_data(self, stream: typing.IO[bytes], progressCalculator: ProgressCalculator, complete: bool, /) -> StageData: ...
    def get_actual_stage_data(self, processedNodesCount: int | typing.IO[bytes], totalNodesCount: int | ProgressCalculator, progressCalculator: ProgressCalculator | bool, /) -> StageData:
        if isinstance(processedNodesCount, int):
            progress_calculator = progressCalculator
            current_stage_index = progress_calculator.get_stage_index(self.__stage_type)
            prev_progress = self.get_prev_progress(self.__stage_type, current_stage_index, progress_calculator)
            current_stage_progress = self.get_stage_progress(processedNodesCount, totalNodesCount, prev_progress)
        else:
            progress_calculator = totalNodesCount
            if progressCalculator:
                current_stage_progress = self.__completed_progress_percentages
            else:
                current_stage_progress = self.get_stage_progress(processedNodesCount)
        stage_data = self.get_actual_stage_data_core(current_stage_progress, progress_calculator)
        return stage_data

    def get_actual_stage_data_core(self, stageProgress: float, progressCalculator: ProgressCalculator) -> StageData:
        # 1. Create stage data.
        stage_index = progressCalculator.get_stage_index(self.__stage_type)

        stage_data = StageData(self.__stage_type, stageProgress)

        # 2. Ignore notification when rounded overall progress is not changed.
        # It is necessary to avoid insignificant progress notifications.
        overall_progress = progressCalculator.get_estimated_progress(stage_data)
        prev_overall_progress = self.get_prev_progress(self.__overall_key, stage_index, progressCalculator)

        precision = ProgressCalculator.Precision
        rounded_progress = doublepal.trim(overall_progress, precision)
        prev_rounded_progress = doublepal.trim(prev_overall_progress, precision)

        if prev_rounded_progress >= rounded_progress:
            return None

        # 3. Update progress map (for current stage and overall value).
        self.add_or_update_progress_to_map(self.__stage_type, stageProgress)
        self.add_or_update_progress_to_map(self.__overall_key, overall_progress)

        return stage_data

    def get_prev_progress(self, stageType: int, stageIndex: int, progressCalculator: ProgressCalculator) -> float:
        prev_progress = 0.0
        if stageType in self.__progress_by_stages:
            prev_progress = self.__progress_by_stages[stageType]
        elif stageType == self.__overall_key and stageIndex > 0:
            # Looks like the processor did not update data about overall progress yet.
            # I.e. it is first notification on the current stage.
            prev_stage_type = progressCalculator.get_prev_stage_type(stageIndex)
            prev_progress = progressCalculator.get_estimated_progress(
                StageData(prev_stage_type, self.__completed_progress_percentages))

        return prev_progress

    @overload
    @staticmethod
    def get_stage_progress(stream: typing.IO[bytes], /) -> float: ...
    @overload
    @staticmethod
    def get_stage_progress(processedNodesCount: int, totalNodesCount: int, prevProgress: float, /) -> float: ...
    @staticmethod
    def get_stage_progress(stream: typing.IO[bytes] | int, totalNodesCount: int = ..., prevProgress: float = ..., /) -> float:
        if isinstance(stream, int):
            processed_nodes_count = stream

            # Do not allow exceed 100% for a progress.
            if processed_nodes_count >= totalNodesCount:
                return ProgressProcessorBase.__completed_progress_percentages

            percentages = float(processed_nodes_count) / totalNodesCount * 100.0

            # Do not rollback a progress.
            percentages = max(percentages, prevProgress)

            return percentages


        length = streams.length(stream)
        if length == 0:
            return ProgressProcessorBase.__completed_progress_percentages

        percentages = float(stream.tell()) / length * 100.0
        return percentages

    @property
    def has_callback(self) -> bool:
        return self._callback is not None

    def is_progress_supported(self) -> bool:
        # Filter glossary documents.
        if self._doc is None:
            return False

        return True