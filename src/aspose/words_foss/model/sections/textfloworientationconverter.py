from __future__ import annotations
from aspose.words_foss.model.sections.textflow import TextFlow
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text.textorientation import TextOrientation
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    TextOrientation = _lazy_import(globals(), 'TextOrientation', 'aspose.words_foss.model.text.textorientation', 'TextOrientation')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


def from_text_flow(textFlow: TextFlow) -> TextOrientation:
    if textFlow == TextFlow.Horizontal:
        return TextOrientation.Horizontal
    if textFlow == TextFlow.HorizontalRotatedFarEast:
        return TextOrientation.HorizontalRotatedFarEast
    if textFlow == TextFlow.LrBt:
        return TextOrientation.Upward
    if textFlow == TextFlow.VNonV:
        return TextOrientation.VerticalFarEast
    if textFlow == TextFlow.Vertical:
        return TextOrientation.Downward
    if textFlow == TextFlow.VerticalRotatedFarEast:
        return TextOrientation.VerticalRotatedFarEast
    if textFlow == TextFlow.RlTb:
        return TextOrientation.Upward
    raise ArgumentOutOfRangeException("textFlow")


def from_text_orientation(textOrientation: TextOrientation) -> TextFlow:
    if textOrientation == TextOrientation.Downward:
        return TextFlow.Vertical
    if textOrientation == TextOrientation.Horizontal:
        return TextFlow.Horizontal
    if textOrientation == TextOrientation.HorizontalRotatedFarEast:
        return TextFlow.HorizontalRotatedFarEast
    if textOrientation == TextOrientation.Upward:
        return TextFlow.LrBt
    if textOrientation == TextOrientation.VerticalFarEast:
        return TextFlow.VNonV
    if textOrientation == TextOrientation.VerticalRotatedFarEast:
        return TextFlow.VerticalRotatedFarEast
    raise ArgumentOutOfRangeException("textOrientation")