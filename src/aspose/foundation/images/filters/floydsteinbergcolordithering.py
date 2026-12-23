from aspose.foundation.images.filters.colorerrordiffusiontoadjacentneighbors import ColorErrorDiffusionToAdjacentNeighbors


class FloydSteinbergColorDithering(ColorErrorDiffusionToAdjacentNeighbors):
    def __init__(self) -> None:
        super().__init__([[7], [3, 5, 1]])