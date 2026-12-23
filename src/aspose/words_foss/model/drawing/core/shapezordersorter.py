from __future__ import annotations
import functools
from typing import Generic, TypeVar

from dotnet.collections import IComparer
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.ishape import IShape

T = TypeVar("T")


class ShapeZOrderSorter(IComparer, Generic[T]):
    def __init__(self, originalOrder: list[IShape]) -> None:
        self.__original_order: list[IShape] = originalOrder

    def compare(self, x: T, y: T) -> int:
        zorder1 = x.z_order_i_shape
        zorder2 = y.z_order_i_shape

        result = (zorder1 > zorder2) - (zorder1 < zorder2)

        # In case of equal z-order shapes should be sorted by their appearance.
        if result == 0:
            index1 = next(
                (i for i, v in enumerate(self.__original_order) if v == x), -1
            )
            index2 = next(
                (i for i, v in enumerate(self.__original_order) if v == y), -1
            )

            result = (index1 > index2) - (index1 < index2)

        return result

    @staticmethod
    def sort(zOrderList: list[T]) -> None:
        original_order_clone: list[IShape] = []
        for shape in zOrderList:
            original_order_clone.append(shape)
        comparer = ShapeZOrderSorter(original_order_clone)
        zOrderList.sort(key=functools.cmp_to_key(comparer.compare))