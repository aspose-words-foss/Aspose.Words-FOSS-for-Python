class StageData:
    def __init__(self, stageType: int, progress: float) -> None:
        self.__stage_type = stageType
        self.__estimated_progress = progress

    @property
    def estimated_progress(self) -> float:
        return self.__estimated_progress

    @property
    def stage_type(self) -> int:
        return self.__stage_type