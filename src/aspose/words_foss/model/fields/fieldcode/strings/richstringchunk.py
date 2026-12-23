class RichStringChunk:
    def __init__(self, value: str, runPr: "RunPr") -> None:
        self.__value = value
        self.__run_pr = runPr

    @property
    def run_pr(self) -> "RunPr":
        return self.__run_pr

    @property
    def value(self) -> str:
        return self.__value