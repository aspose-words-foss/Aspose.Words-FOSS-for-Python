from __future__ import annotations
from typing import Iterator

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.drawing.core.dml.fills.dmlgradientfill import DmlGradientFill
    from aspose.words_foss.model.drawing.gradientstop import GradientStop
    from aspose.words_foss.model.drawing.core.dml.themes.ithemeprovider import IThemeProvider
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    GradientStop = _lazy_import(globals(), 'GradientStop', 'aspose.words_foss.model.drawing.gradientstop', 'GradientStop')


class GradientStopCollection:
    __value_out_of_range: str = "The specified value is out of range."

    def __init__(self, parentFill: DmlGradientFill, themeProvider: IThemeProvider) -> None:
        argumentutil.check_not_null(parentFill, "ParentFill")
        self.__gradient_stops: list[GradientStop] | None = None
        self.__theme_provider: IThemeProvider = themeProvider
        self.__parent_fill: DmlGradientFill = parentFill

    def add(self, gradientStop: GradientStop) -> GradientStop:
        return self.insert(self.count, gradientStop)

    @property
    def count(self) -> int:
        return len(self.__parent_fill.gradient_stops)

    def get_enumerator(self) -> Iterator[GradientStop]:
        return iter(self.gradient_stops)

    def __iter__(self) -> Iterator[GradientStop]:
        return iter(self.get_enumerator())

    @property
    def gradient_stops(self) -> list[GradientStop]:
        if self.__gradient_stops is None:
            self.__gradient_stops = []
            for dml_gradient_stop in self.__parent_fill.gradient_stops:
                self.__gradient_stops.append(GradientStop(dml_gradient_stop, self.__theme_provider, self))
        return self.__gradient_stops

    def insert(self, index: int, gradientStop: GradientStop) -> GradientStop:
        argumentutil.check_not_null(gradientStop, "GradientStop")

        if (index < 0) or (index > self.count):
            raise ArgumentOutOfRangeException("index", self.__value_out_of_range)

        if gradientStop.parent_collection is not None:
            raise InvalidOperationException("The gradient stop belongs to some collection already.")

        # Add to facade.
        self.gradient_stops.insert(index, gradientStop)
        gradientStop.parent_collection = self
        # Add to internal.
        self.__parent_fill.gradient_stops.insert(index, gradientStop.dml_gradient_stop)

        return gradientStop

    @property
    def parent_fill(self) -> DmlGradientFill:
        return self.__parent_fill

    def remove(self, gradientStop: GradientStop) -> bool:
        if gradientStop not in self.gradient_stops:
            return False

        self.gradient_stops.remove(gradientStop)
        gradientStop.parent_collection = None
        parent_stops = self.__parent_fill.gradient_stops
        dml_gradient_stop = gradientStop.dml_gradient_stop
        if dml_gradient_stop not in parent_stops:
            return False
        parent_stops.remove(dml_gradient_stop)
        return True

    def remove_at(self, index: int) -> GradientStop:
        if self.count <= 2:
            raise InvalidOperationException("There can not be less than two gradient stops in gradient fill.")

        if (index < 0) or (index >= self.count):
            raise ArgumentOutOfRangeException("index", self.__value_out_of_range)

        gradient_stop = self.gradient_stops[index]
        gradient_stop.parent_collection = None
        # Remove facade.
        del self.gradient_stops[index]
        # Remove from inner collection.
        del self.__parent_fill.gradient_stops[index]

        return gradient_stop

    def __getitem__(self, index: int) -> GradientStop:
        if (index < 0) or (index >= self.count):
            raise ArgumentOutOfRangeException("index", self.__value_out_of_range)

        gradient_stop = self.gradient_stops[index]

        # Keep facade and internal gradient stops synchronized.
        if gradient_stop.dml_gradient_stop is not self.__parent_fill.gradient_stops[index]:
            self.gradient_stops[index] = GradientStop(
                self.__parent_fill.gradient_stops[index], self.__theme_provider, self)

        return gradient_stop

    def __setitem__(self, index: int, value: GradientStop) -> None:
        argumentutil.check_not_null(value, "GradientStop")
        if (index < 0) or (index >= self.count):
            raise ArgumentOutOfRangeException("index", self.__value_out_of_range)

        # If the value we are going to set already belongs to some collection,
        # then we cannot reapply this to another collection or even set to another index in the same collection.
        if value.parent_collection is not None:
            if value.parent_collection is not self:
                raise InvalidOperationException("The gradient stop belongs to another collection already.")

            if self.gradient_stops[index] is not value:
                raise InvalidOperationException("The gradient stop is set to another index already.")

            return

        self.gradient_stops[index] = value
        value.parent_collection = self

        # Keep facade and internal gradient stops synchronized.
        self.__parent_fill.gradient_stops[index] = value.dml_gradient_stop


from inspect import getattr_static as _static

GradientStopCollection.__init__ = _api.keywords(_static(GradientStopCollection, '__init__'), False, [['parentFill', 'themeProvider']])
GradientStopCollection.add = _api.keywords(_static(GradientStopCollection, 'add'), False, [['gradientStop']])
GradientStopCollection.insert = _api.keywords(_static(GradientStopCollection, 'insert'), False, [['index', 'gradientStop']])
GradientStopCollection.remove = _api.keywords(_static(GradientStopCollection, 'remove'), False, [['gradientStop']])
