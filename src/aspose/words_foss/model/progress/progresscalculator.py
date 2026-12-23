from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from aspose.words_foss.model.progress.stagedata import StageData
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')


class ProgressCalculator:
    Precision: int = 2

    def __init__(self) -> None:
        self._available_stages: list[int] = None
        self._stage_percentage_map: dict[int, float] = {}

    def get_estimated_progress(self, currentStage: StageData) -> float:
        total_progress = 0.0

        for i in range(self.stages_count):
            next_stage_type = self._available_stages[i]
            next_stage_weight = self._stage_percentage_map[next_stage_type]

            if next_stage_type == currentStage.stage_type:
                # Map progress to current stage weight.
                total_progress += currentStage.estimated_progress * next_stage_weight / 100.0
                break

            # Next stage already completed.
            total_progress += next_stage_weight

        return total_progress

    def get_prev_stage_type(self, currentStageIndex: int) -> int:
        if currentStageIndex <= 0:
            raise ArgumentException("Progress stage has not previous stages.")

        if currentStageIndex > len(self._available_stages) - 1:
            raise ArgumentException("There is not a progress stage with specified index.")

        return self._available_stages[currentStageIndex - 1]

    def get_stage_index(self, currentStageType: int) -> int:
        for i in range(len(self._available_stages)):
            if currentStageType == self._available_stages[i]:
                return i

        # Not found.
        return -1

    @property
    def stages_count(self) -> int:
        return len(self._available_stages)