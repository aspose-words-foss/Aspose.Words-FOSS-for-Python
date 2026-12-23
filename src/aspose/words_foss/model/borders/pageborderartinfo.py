from __future__ import annotations
import math

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.borders.bordertype import BorderType
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import IndexOutOfRangeException
    from aspose.words_foss.model.borders.pageborderartelementposition import PageBorderArtElementPosition
else:
    BorderType = _lazy_import(globals(), 'BorderType', 'aspose.words_foss.model.borders.bordertype', 'BorderType')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')
    PageBorderArtElementPosition = _lazy_import(globals(), 'PageBorderArtElementPosition', 'aspose.words_foss.model.borders.pageborderartelementposition', 'PageBorderArtElementPosition')


def _single_div(a: float, b: float) -> float:
    if b == 0:
        if a == 0 or math.isnan(a):
            return math.nan
        return math.inf if a > 0 else -math.inf
    return a / b


def _element_index(elements: list, position: PageBorderArtElementPosition) -> int:
    index = int(position)
    if not 0 <= index < len(elements):
        raise IndexOutOfRangeException()
    return index


class PageBorderArtInfo:
    def __init__(self, id: int, contraction: int, hExpansion: int, vExpansion: int) -> None:
        self.__id: int = id
        self.__contraction: int = contraction
        self.__h_expansion: int = hExpansion
        self.__v_expansion: int = vExpansion
        self.__top_elements: list[list[int]] = [None] * (int(PageBorderArtElementPosition.Last) + 1)
        self.__right_element: list[int] = None
        self.__bottom_elements: list[list[int]] = [None] * (int(PageBorderArtElementPosition.Last) + 1)
        self.__left_element: list[int] = None

    def get_element(self, borderType: BorderType, elementPosition: PageBorderArtElementPosition) -> list[int]:
        if borderType == BorderType.Top:
            return self.__top_elements[_element_index(self.__top_elements, elementPosition)]
        if borderType == BorderType.Bottom:
            return self.__bottom_elements[_element_index(self.__bottom_elements, elementPosition)]
        if borderType == BorderType.Left:
            return self.__left_element
        if borderType == BorderType.Right:
            return self.__right_element
        return []

    @property
    def horizontal_expansion_contraction(self) -> float:
        return _single_div(float(self.__h_expansion), float(self.__contraction))

    @property
    def id(self) -> int:
        return self.__id

    def set_element(self, borderType: BorderType, elementPosition: PageBorderArtElementPosition, elementBytes: list[int]) -> None:
        if borderType == BorderType.Top:
            self.__top_elements[_element_index(self.__top_elements, elementPosition)] = elementBytes
        elif borderType == BorderType.Bottom:
            self.__bottom_elements[_element_index(self.__bottom_elements, elementPosition)] = elementBytes
        elif borderType == BorderType.Left:
            self.__left_element = elementBytes
        elif borderType == BorderType.Right:
            self.__right_element = elementBytes
        else:
            raise ArgumentOutOfRangeException("borderType")

    @property
    def vertical_expansion_contraction(self) -> float:
        return _single_div(float(self.__v_expansion), float(self.__contraction))