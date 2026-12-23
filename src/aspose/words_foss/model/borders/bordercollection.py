from __future__ import annotations

from typing import Iterator

from aspose.words_foss.model.borders.border import Border
from dotnet.drawing import Color
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.borders.bordertype import BorderType
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.formatting.iborderattrsource import IBorderAttrSource
    from aspose.words_foss.model.borders.linestyle import LineStyle
else:
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    BorderType = _lazy_import(globals(), 'BorderType', 'aspose.words_foss.model.borders.bordertype', 'BorderType')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


class BorderCollection:

    def __init__(self, parent: IBorderAttrSource) -> None:
        self.__parent: IBorderAttrSource = parent

    @property
    def bottom(self) -> Border:
        return self[BorderType.Bottom]

    def clear_formatting(self) -> None:
        for border in self:
            border.clear_formatting()

    @property
    def color(self) -> Color:
        return self.color_internal.to_native_color()

    @color.setter
    def color(self, value: Color) -> None:
        self.color_internal = DrColor.from_native_color(value)

    @property
    def color_internal(self) -> DrColor:
        return self[0].color_internal

    @color_internal.setter
    def color_internal(self, value: DrColor) -> None:
        for border_type in self.__parent.possible_border_keys.keys:
            if self.is_common_border(border_type):
                self[border_type].color_internal = value

    @property
    def count(self) -> int:
        return self.__parent.possible_border_keys.count

    @property
    def distance_from_text(self) -> float:
        return self[0].distance_from_text

    @distance_from_text.setter
    def distance_from_text(self, value: float) -> None:
        for border_type in self.__parent.possible_border_keys.keys:
            if self.is_common_border(border_type):
                self[border_type].distance_from_text = value

    def equals(self, brColl: BorderCollection) -> bool:
        if self is brColl:
            return True
        return (self.left.equals(brColl.left)
                and self.right.equals(brColl.right)
                and self.top.equals(brColl.top)
                and self.bottom.equals(brColl.bottom)
                and self.horizontal.equals(brColl.horizontal)
                and self.vertical.equals(brColl.vertical)
                and self.color.equals(brColl.color)
                and self.color_internal.equals(brColl.color_internal)
                and self.distance_from_text == brColl.distance_from_text
                and self.line_width == brColl.line_width
                and self.line_style == brColl.line_style
                and self.count == brColl.count
                and self.shadow == brColl.shadow
                and self.is_visible == brColl.is_visible)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, BorderCollection):
            return NotImplemented
        return self.equals(other)

    def __hash__(self) -> int:
        # The C# class has no GetHashCode of its own: it hashes by reference.
        return object.__hash__(self)

    @property
    def frame(self) -> bool:
        return self[0].frame

    @frame.setter
    def frame(self, value: bool) -> None:
        for border_type in self.__parent.possible_border_keys.keys:
            if self.is_common_border(border_type):
                self[border_type].frame = value

    def get_enumerator(self) -> Iterator[Border]:
        return BorderCollection.BordersEnumerator(self)

    def __iter__(self):
        return iter(self.get_enumerator())

    @property
    def horizontal(self) -> Border:
        return self[BorderType.Horizontal]

    @staticmethod
    def is_common_border(borderType: BorderType) -> bool:
        return borderType != BorderType.DiagonalDown and borderType != BorderType.DiagonalUp

    def is_possible(self, borderType: BorderType) -> bool:
        return self.__parent.possible_border_keys.contains_key(borderType)

    @property
    def is_visible(self) -> bool:
        for border in self:
            if border.is_visible:
                return True
        return False

    @property
    def left(self) -> Border:
        return self[BorderType.Left]

    @property
    def line_style(self) -> LineStyle:
        return self[0].line_style

    @line_style.setter
    def line_style(self, value: LineStyle) -> None:
        for border_type in self.__parent.possible_border_keys.keys:
            if self.is_common_border(border_type):
                self[border_type].line_style = value

    @property
    def line_width(self) -> float:
        return self[0].line_width

    @line_width.setter
    def line_width(self, value: float) -> None:
        for border_type in self.__parent.possible_border_keys.keys:
            if self.is_common_border(border_type):
                self[border_type].line_width = value

    @property
    def right(self) -> Border:
        return self[BorderType.Right]

    @property
    def shadow(self) -> bool:
        return self[0].shadow

    @shadow.setter
    def shadow(self, value: bool) -> None:
        for border_type in self.__parent.possible_border_keys.keys:
            if self.is_common_border(border_type):
                self[border_type].shadow = value

    @property
    def top(self) -> Border:
        return self[BorderType.Top]

    @property
    def vertical(self) -> Border:
        return self[BorderType.Vertical]

    def __getitem__(self, borderType: BorderType | int) -> Border:
        if isinstance(borderType, BorderType):
            border_type = borderType
        else:
            # An index counts the possible border types in key order.
            border_type = BorderType(self.__parent.possible_border_keys.keys[borderType])
        possible = self.__parent.possible_border_keys
        if not possible.contains_key(border_type):
            raise InvalidOperationException("The requested border is not available for this object.")
        border_key = possible[border_type]
        border = self.__parent.get_direct_border_attr(border_key)
        if border is None:
            # The border is not specified directly on this object, so an inherited one is created.
            # MemoryManagement.ExtendLifetime is the identity here: Python keeps the object alive.
            border = Border(self.__parent, border_key)
            self.__parent.set_border_attr(border_key, border)
        return border

    class BordersEnumerator:

        def __init__(self, borders: BorderCollection) -> None:
            self.__borders: BorderCollection = borders
            self.__border_index: int = -1

        @property
        def current(self) -> Border | object:
            return self.__borders[self.__border_index]

        def dispose(self) -> None:
            # Nothing to dispose.
            pass

        def move_next(self) -> bool:
            if self.__border_index >= self.__borders.count - 1:
                return False
            self.__border_index += 1
            return True

        def reset(self) -> None:
            self.__border_index = -1

        def __iter__(self) -> BorderCollection.BordersEnumerator:
            return self

        def __next__(self) -> Border:
            if self.move_next():
                return self.current
            raise StopIteration

        def __enter__(self):
            return self

        def __exit__(self, *exc):
            self.dispose()


from inspect import getattr_static as _static

BorderCollection.equals = _api.keywords(_static(BorderCollection, 'equals'), False, [['brColl']])
BorderCollection.__getitem__ = _api.keywords(_static(BorderCollection, '__getitem__'), False, [['borderType']])
BorderCollection.get_by_border_type = _api.indexer(None)
