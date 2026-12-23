class FontLineMeasurements:
    def __init__(self, ascent: int, descent: int, lineSpacing: int) -> None:
        self.__ascent: int = ascent
        self.__descent: int = descent
        self.__line_spacing: int = lineSpacing

    @property
    def ascent(self) -> int:
        return self.__ascent

    @property
    def cell_height(self) -> int:
        return self.ascent + self.descent

    @property
    def descent(self) -> int:
        return self.__descent

    @property
    def line_spacing(self) -> int:
        return self.__line_spacing