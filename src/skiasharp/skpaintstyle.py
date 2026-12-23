from __future__ import annotations

import enum

import skia


class SKPaintStyle(enum.Enum):
    """SkiaSharp.SKPaintStyle: how SKPaint fills geometry it draws.

    Each member's value equals the corresponding constant
    of skia.Paint.Style, so passing it to skia-python is an identity
    (SKPaintStyle.Fill.value is substituted directly into setStyle/compared
    with getStyle without any further conversion).
    """

    Fill = skia.Paint.Style.kFill_Style
    Stroke = skia.Paint.Style.kStroke_Style
    StrokeAndFill = skia.Paint.Style.kStrokeAndFill_Style
