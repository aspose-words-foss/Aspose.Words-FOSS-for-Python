from aspose.words_foss.model.progress.progresscalculator import ProgressCalculator
from aspose.words_foss.model.progress.savingstagetype import SavingStageType


class SavingProgressCalculator(ProgressCalculator):
    def __init__(self) -> None:
        super().__init__()
        # Enum.GetValues(typeof(SavingStageType)): the enum's values in declaration order.
        self._available_stages = [int(stage) for stage in SavingStageType]

        # Sum of values must be 100%.
        self._stage_percentage_map[int(SavingStageType.Processing)] = 30.0
        self._stage_percentage_map[int(SavingStageType.Saving)] = 70.0