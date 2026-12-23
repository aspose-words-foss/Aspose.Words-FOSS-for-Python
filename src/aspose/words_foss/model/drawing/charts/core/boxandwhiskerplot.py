class BoxAndWhiskerPlot:
    def __init__(self, category: str, lowerExtreme: float, lowerQuartile: float, median: float, upperQuartile: float, upperExtreme: float, mean: float, lowerOutlierCount: int, upperOutlierCount: int, values: list[float]) -> None:
        self.__category = category
        self.__lower_extreme = lowerExtreme
        self.__lower_quartile = lowerQuartile
        self.__median = median
        self.__upper_quartile = upperQuartile
        self.__upper_extreme = upperExtreme
        self.__mean = mean
        self.__lower_outlier_count = lowerOutlierCount
        self.__upper_outlier_count = upperOutlierCount
        self.__values = values

    @property
    def category(self) -> str:
        return self.__category

    @category.setter
    def category(self, value: str) -> None:
        self.__category = value

    @property
    def lower_extreme(self) -> float:
        return self.__lower_extreme

    @lower_extreme.setter
    def lower_extreme(self, value: float) -> None:
        self.__lower_extreme = value

    @property
    def lower_outlier_count(self) -> int:
        return self.__lower_outlier_count

    @lower_outlier_count.setter
    def lower_outlier_count(self, value: int) -> None:
        self.__lower_outlier_count = value

    @property
    def lower_quartile(self) -> float:
        return self.__lower_quartile

    @lower_quartile.setter
    def lower_quartile(self, value: float) -> None:
        self.__lower_quartile = value

    @property
    def mean(self) -> float:
        return self.__mean

    @mean.setter
    def mean(self, value: float) -> None:
        self.__mean = value

    @property
    def median(self) -> float:
        return self.__median

    @median.setter
    def median(self, value: float) -> None:
        self.__median = value

    @property
    def upper_extreme(self) -> float:
        return self.__upper_extreme

    @upper_extreme.setter
    def upper_extreme(self, value: float) -> None:
        self.__upper_extreme = value

    @property
    def upper_outlier_count(self) -> int:
        return self.__upper_outlier_count

    @upper_outlier_count.setter
    def upper_outlier_count(self, value: int) -> None:
        self.__upper_outlier_count = value

    @property
    def upper_quartile(self) -> float:
        return self.__upper_quartile

    @upper_quartile.setter
    def upper_quartile(self, value: float) -> None:
        self.__upper_quartile = value

    @property
    def values(self) -> list[float]:
        return self.__values

    @values.setter
    def values(self, value: list[float]) -> None:
        self.__values = value