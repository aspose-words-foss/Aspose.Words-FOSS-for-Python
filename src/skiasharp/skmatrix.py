from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

import skia


@dataclass
class SKMatrix:
    """A wrapper over skia.Matrix: a 3x3 matrix of affine (and perspective)
    transformation. The order of the nine values is that of SkiaSharp.SKMatrix.Values
    and skia.Matrix.get9():
    [scaleX, skewX, transX, skewY, scaleY, transY, persp0, persp1, persp2].

    Mutable, because in SkiaSharp this is a mutable struct and the project makes use of
    this: `MatrixPal.ToNativeMatrix` and `GetScaleTransform` create
    `new SKMatrix()` — all nine zeros — and then assign `Values`.
    Implements IEquatable<SKMatrix>: comparison from the dataclass, hash — over the nine
    values, as the C# struct does.
    """

    scale_x: float = 0.0
    skew_x: float = 0.0
    trans_x: float = 0.0
    skew_y: float = 0.0
    scale_y: float = 0.0
    trans_y: float = 0.0
    persp_0: float = 0.0
    persp_1: float = 0.0
    persp_2: float = 0.0

    @property
    def native(self) -> skia.Matrix:
        """skia.Matrix, built from the same nine values in the same order,
        so that the package's neighboring types (SKCanvas, SKPath...) can pass it
        further into Skia."""
        return skia.Matrix.MakeAll(
            self.scale_x, self.skew_x, self.trans_x,
            self.skew_y, self.scale_y, self.trans_y,
            self.persp_0, self.persp_1, self.persp_2,
        )

    def __hash__(self) -> int:
        return hash(self.values)

    @property
    def values(self):
        """All nine elements, in the order of SKMatrix.Values / get9()."""
        return (
            self.scale_x, self.skew_x, self.trans_x,
            self.skew_y, self.scale_y, self.trans_y,
            self.persp_0, self.persp_1, self.persp_2,
        )

    @values.setter
    def values(self, nine) -> None:
        """Assignment `matrix.Values = new float[]{...}`, as in MatrixPal.

        Nine values in the same order. Fewer than nine is an error: in C# an array
        of the wrong length would fail the call, and silently padding the missing values with zeros would mean
        building the wrong matrix.
        """
        nine = [float(v) for v in nine]
        if len(nine) != 9:
            raise ValueError(f"SKMatrix.Values takes 9 floats, got {len(nine)}")
        (self.scale_x, self.skew_x, self.trans_x,
         self.skew_y, self.scale_y, self.trans_y,
         self.persp_0, self.persp_1, self.persp_2) = nine

    def get_values(self, values: Optional[list] = None):
        """Counterpart of C# GetValues(float[]): if a list of length 9 is passed,
        fills it in place (as C# fills the passed array); in any
        case, returns the same nine values."""
        result = self.values
        if values is not None:
            for i, v in enumerate(result):
                values[i] = v
        return result

    @staticmethod
    def create_identity() -> "SKMatrix":
        return SKMatrix(
            scale_x=1.0, skew_x=0.0, trans_x=0.0,
            skew_y=0.0, scale_y=1.0, trans_y=0.0,
            persp_0=0.0, persp_1=0.0, persp_2=1.0,
        )

    @staticmethod
    def create_translation(x: float, y: float) -> "SKMatrix":
        return SKMatrix(
            scale_x=1.0, skew_x=0.0, trans_x=x,
            skew_y=0.0, scale_y=1.0, trans_y=y,
            persp_0=0.0, persp_1=0.0, persp_2=1.0,
        )

    @staticmethod
    def create_skew(sx: float, sy: float) -> "SKMatrix":
        return SKMatrix(
            scale_x=1.0, skew_x=sx, trans_x=0.0,
            skew_y=sy, scale_y=1.0, trans_y=0.0,
            persp_0=0.0, persp_1=0.0, persp_2=1.0,
        )

    def try_invert(self) -> Optional["SKMatrix"]:
        """Counterpart of SkiaSharp TryInvert(out SKMatrix inverse): Python has no
        output parameters, so on success the inverse
        matrix is returned, and on a singular matrix (determinant 0) — None instead of
        False."""
        a, b, c, d, e, f, g, h, i = self.values
        det = a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
        if det == 0:
            return None
        inv_det = 1.0 / det
        return SKMatrix(
            scale_x=(e * i - f * h) * inv_det,
            skew_x=(c * h - b * i) * inv_det,
            trans_x=(b * f - c * e) * inv_det,
            skew_y=(f * g - d * i) * inv_det,
            scale_y=(a * i - c * g) * inv_det,
            trans_y=(c * d - a * f) * inv_det,
            persp_0=(d * h - e * g) * inv_det,
            persp_1=(b * g - a * h) * inv_det,
            persp_2=(a * e - b * d) * inv_det,
        )

    @staticmethod
    def concat(first: "SKMatrix", second: "SKMatrix") -> "SKMatrix":
        """Counterpart of the static SkiaSharp Concat(ref SKMatrix result, first,
        second): Python has no output parameter, so it returns
        a new matrix — the product first * second (second is applied to
        the point first, then first)."""
        a1, b1, c1, d1, e1, f1, g1, h1, i1 = first.values
        a2, b2, c2, d2, e2, f2, g2, h2, i2 = second.values
        return SKMatrix(
            scale_x=a1 * a2 + b1 * d2 + c1 * g2,
            skew_x=a1 * b2 + b1 * e2 + c1 * h2,
            trans_x=a1 * c2 + b1 * f2 + c1 * i2,
            skew_y=d1 * a2 + e1 * d2 + f1 * g2,
            scale_y=d1 * b2 + e1 * e2 + f1 * h2,
            trans_y=d1 * c2 + e1 * f2 + f1 * i2,
            persp_0=g1 * a2 + h1 * d2 + i1 * g2,
            persp_1=g1 * b2 + h1 * e2 + i1 * h2,
            persp_2=g1 * c2 + h1 * f2 + i1 * i2,
        )
