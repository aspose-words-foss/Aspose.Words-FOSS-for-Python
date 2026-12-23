class CssCounterScope:
    def __init__(self, initialValue: int) -> None:
        self.__value: int = initialValue

    def increment(self, incrementValue: int) -> None:
        # In modern browsers, counters are 32-bit signed integers. However, browsers behave differently when counter values
        # get too high or too low. We stick to IE behavior that doesn't allow counter values to overflow (in IE, counter
        # values don't wrap around min/max bounds).
        new_value = self.__value + incrementValue
        if new_value > 2147483647:
            new_value = 2147483647
        if new_value < -2147483648:
            new_value = -2147483648
        self.__value = new_value

    @property
    def value(self) -> int:
        return self.__value