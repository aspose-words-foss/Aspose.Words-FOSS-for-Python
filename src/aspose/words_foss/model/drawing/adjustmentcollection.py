class AdjustmentCollection:
    def __init__(self) -> None:
        self.__adjustments: list["Adjustment"] = []

    def add(self, adjustment: "Adjustment") -> None:
        self.__adjustments.append(adjustment)

    @property
    def count(self) -> int:
        return len(self.__adjustments)

    def __getitem__(self, index: int) -> "Adjustment":
        if not 0 <= index < len(self.__adjustments):
            raise IndexError(
                "Index was out of range. Must be non-negative and less than the size of the collection. (Parameter 'index')"
            )
        return self.__adjustments[index]