from enum import IntEnum


class CalendarAlgorithmType(IntEnum):
    Unknown = 0
    SolarCalendar = 1
    LunarCalendar = 2
    LunisolarCalendar = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
