from aspose.foundation.numbering import groupsplitter
from dotnet.encoding import StringBuilder
from dotnet.exceptions import IndexOutOfRangeException

__digits: str = "๐๑๒๓๔๕๖๗๘๙"


def to_thai_arabic(value: int) -> str:
    groups: list[int] = groupsplitter.split_to_groups(value, 1)
    sb: StringBuilder = StringBuilder()

    for rank in range(len(groups) - 1, -1, -1):
        group_value: int = groups[rank]
        # a string index outside 0..len-1 raises IndexOutOfRangeException in C#;
        # a negative index must not wrap around in Python
        if not (0 <= group_value < len(__digits)):
            raise IndexOutOfRangeException()
        sb.append(__digits[group_value])

    return sb.to_string()