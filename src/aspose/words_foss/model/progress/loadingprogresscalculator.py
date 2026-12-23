from aspose.words_foss.model.progress.loadingstagetype import LoadingStageType
from aspose.words_foss.model.progress.progresscalculator import ProgressCalculator


class LoadingProgressCalculator(ProgressCalculator):
    def __init__(self) -> None:
        super().__init__()
        self._available_stages = sorted(int(stage) for stage in LoadingStageType)

        # Sum of values must be 100%.
        self._stage_percentage_map[int(LoadingStageType.Reading)] = 70.0
        self._stage_percentage_map[int(LoadingStageType.Processing)] = 30.0