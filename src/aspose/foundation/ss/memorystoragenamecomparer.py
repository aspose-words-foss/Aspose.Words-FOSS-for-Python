from dotnet.collections import IComparer


def _utf16_units(s: str) -> list[int]:
    # A C# string is UTF-16: a character outside the BMP is two code units,
    # and a lone surrogate is one.
    data = s.encode("utf-16-le", "surrogatepass")
    return [int.from_bytes(data[i:i + 2], "little") for i in range(0, len(data), 2)]


def _to_upper_invariant(unit: int) -> int:
    # char.ToUpperInvariant: the simple upper case of one code unit. Python's
    # upper() may give several characters (sharp s gives SS); then title() may
    # give one (the iota-subscript letters). Otherwise the unit stays as it is.
    ch = chr(unit)
    for mapped in (ch.upper(), ch.title()):
        if len(mapped) == 1:
            return ord(mapped)
    return unit


class MemoryStorageNameComparer(IComparer):
    def compare(self, s1: str, s2: str) -> int:
        # First compare the length, the shorter string is considered smaller.
        # The length counts UTF-16 code units, as in C#.
        len1 = len(_utf16_units(s1))
        len2 = len(_utf16_units(s2))
        result = -1 if len1 < len2 else (1 if len1 > len2 else 0)
        if result == 0:
            # Now compare the name itself: case insensitive, by the upper case
            # of each code unit, as ordinal values. The upper case makes the
            # underscore greater than all the letters.
            result = self.compare_ordinal_upper_case(s1, s2)
        return result

    @staticmethod
    def compare_ordinal_upper_case(s1: str, s2: str) -> int:
        units1 = _utf16_units(s1)
        units2 = _utf16_units(s2)
        for i in range(min(len(units1), len(units2))):
            c1 = _to_upper_invariant(units1[i])
            c2 = _to_upper_invariant(units2[i])
            if c1 != c2:
                return c1 - c2
        return len(units1) - len(units2)