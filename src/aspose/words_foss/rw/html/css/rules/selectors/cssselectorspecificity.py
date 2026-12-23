from __future__ import annotations



class CssSelectorSpecificity:
    InlineStyleSpecificity: CssSelectorSpecificity
    PresentationalHintSpecificity: CssSelectorSpecificity

    def __init__(self, a: int, b: int, c: int) -> None:

        self.__a: int = a
        self.__b: int = b
        self.__c: int = c

    def add(self, other: CssSelectorSpecificity) -> CssSelectorSpecificity:
        return CssSelectorSpecificity(
            CssSelectorSpecificity.sum_component(self.__a, other.__a),
            CssSelectorSpecificity.sum_component(self.__b, other.__b),
            CssSelectorSpecificity.sum_component(self.__c, other.__c))

    def compare_to(self, other: CssSelectorSpecificity) -> int:
        if other is None:
            # By definition, any object compares greater than a null reference.
            # See http://msdn.microsoft.com/en-us/library/43hc6wht(v=vs.80).aspx
            return 1

        # Compare the components of the specificity from the most significant component to the least significant one.
        result = (self.__a > other.__a) - (self.__a < other.__a)
        if result != 0:
            return result
        result = (self.__b > other.__b) - (self.__b < other.__b)
        if result != 0:
            return result
        return (self.__c > other.__c) - (self.__c < other.__c)

    @staticmethod
    def sum_component(left: int, right: int) -> int:
        # Wrap around as unchecked 32-bit addition does.
        result = (left + right + 0x80000000) % 0x100000000 - 0x80000000
        # If the values are too large, the result can 'wrap around' the maximum integer value and become negative.
        return result if result >= 0 else 2147483647

    def to_string(self) -> str:
        if (self.__a != 2147483647) or (self.__b != 2147483647) or (self.__c != 2147483647):
            return str(self.__a) + "." + str(self.__b) + "." + str(self.__c)
        else:
            return "inline"

    def __str__(self) -> str:
        return self.to_string()


CssSelectorSpecificity.InlineStyleSpecificity = CssSelectorSpecificity(2147483647, 2147483647, 2147483647)
CssSelectorSpecificity.PresentationalHintSpecificity = CssSelectorSpecificity(0, 0, 0)