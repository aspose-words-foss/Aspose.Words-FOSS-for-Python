from aspose.foundation.skia.images.filters.errordiffusiondithering import ErrorDiffusionDithering


def _divide(dividend: int, divisor: int) -> int:
    # C# integer division truncates toward zero; Python's // floors.
    quotient = abs(dividend) // abs(divisor)
    if (dividend < 0) != (divisor < 0):
        return -quotient
    return quotient


def _spread(data: list[int], index: int, error: int, coefficient: int, total: int) -> None:
    # Error diffusion into one neighbor. C# throws IndexOutOfRangeException for an
    # index outside the array, and Python would count a negative index from the end.
    if not 0 <= index < len(data):
        raise IndexError("Index was outside the bounds of the array.")
    ed = data[index] + _divide(error * coefficient, total)
    ed = 0 if ed < 0 else (255 if ed > 255 else ed)
    data[index] = ed & 0xFF


class ColorErrorDiffusionToAdjacentNeighbors(ErrorDiffusionDithering):
    def __init__(self, coefficients: list[list[int]]) -> None:
        super().__init__()
        self.__coefficients: list[list[int]] = coefficients
        self.calculate_coefficients_sum()

    def calculate_coefficients_sum(self) -> None:
        self.__coefficients_sum: int = 0
        for coefficients_row in self.__coefficients:
            for coefficient in coefficients_row:
                self.__coefficients_sum += coefficient

    def diffuse(self, error: int, bytes: list[int], ptr: int) -> None:
        # Error diffusion.

        # Do error diffusion to right-standing neighbors.
        coefficients_row = self.__coefficients[0]
        for jC in range(len(coefficients_row)):
            jI = jC + 1
            if self._x + jI >= self._width:
                break
            _spread(bytes, ptr + jI, error, coefficients_row[jC], self.__coefficients_sum)

        # Do error diffusion to bottom neighbors.
        for i in range(1, len(self.__coefficients)):
            if self._y + i >= self._height:
                break

            # Move pointer to next image line.
            ptr += self._stride

            # Get coefficients of the row.
            coefficients_row = self.__coefficients[i]

            # Process the row.
            k = len(coefficients_row)
            for jC in range(k):
                jI = jC - (k >> 1)
                if self._x + jI >= self._width:
                    break
                if self._x + jI < 0:
                    continue
                _spread(bytes, ptr + jI, error, coefficients_row[jC], self.__coefficients_sum)