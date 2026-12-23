from __future__ import annotations
import math
import struct
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.drawing import drmatrix
    from aspose.foundation.base import imageconstants
    from aspose.foundation.base import stringutil
    from aspose.foundation.drawing.drmatrix import DrMatrix
    from dotnet.drawing import PointF
    from skiasharp import SKMatrix
    from skiasharp import SKPath
else:
    drmatrix = _lazy_import(globals(), 'drmatrix', 'aspose.foundation.drawing', 'drmatrix')
    imageconstants = _lazy_import(globals(), 'imageconstants', 'aspose.foundation.base', 'imageconstants')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    DrMatrix = _lazy_import(globals(), 'DrMatrix', 'aspose.foundation.drawing.drmatrix', 'DrMatrix')
    PointF = _lazy_import(globals(), 'PointF', 'dotnet.drawing', 'PointF')
    SKMatrix = _lazy_import(globals(), 'SKMatrix', 'skiasharp', 'SKMatrix')


def _float_div(a: float, b: float) -> float:
    # C# float division by zero gives an infinity or NaN; Python raises.
    if b != 0:
        return a / b
    if a == 0 or a != a:
        return math.nan
    return math.copysign(math.inf, a) * math.copysign(1.0, b)


def _f32_hex(value: float) -> str:
    # BitConverter.GetBytes(float): the four little-endian bytes of a single.
    try:
        data = struct.pack("<f", value)
    except OverflowError:
        data = struct.pack("<f", math.copysign(math.inf, value))
    return stringutil.bytes_to_hex(list(data), 0, 4, True)


class MatrixPal:
    def __init__(self, matrix: SKMatrix) -> None:
        self.__matrix: SKMatrix = matrix

    @staticmethod
    def create_inverse(transform: SKMatrix) -> SKMatrix:
        ok, inverse = transform.try_invert()
        if ok:
            return inverse
        return transform

    @staticmethod
    def create_transformed_shape(transform: SKMatrix, glyphShape: SKPath) -> SKPath:
        glyphShape.transform(transform)
        return glyphShape

    @staticmethod
    def double_are_equal(value1: float, value2: float, precision: float) -> bool:
        return abs(value1 - value2) < precision

    @staticmethod
    def from_native_matrix(matrix: SKMatrix) -> DrMatrix:
        return drmatrix.DrMatrix(
            matrix.scale_x, matrix.skew_y, matrix.skew_x,
            matrix.scale_y, matrix.trans_x, matrix.trans_y)

    @staticmethod
    def get_compensatory_scale_transform(at: SKMatrix) -> SKMatrix:
        values: list[float] = [0.0] * 9
        at.get_values(values)
        sX = at.scale_x
        sY = at.scale_y
        shX = at.skew_x
        shY = at.skew_y
        tX = at.trans_x
        tY = at.trans_y
        m00 = 1.0
        m01 = _float_div(shX, sY)
        m02 = tX
        m10 = _float_div(shY, sX)
        m11 = 1.0
        m12 = tY
        m = SKMatrix()
        m.values = [m00, m01, m02, m10, m11, m12, 0.0, 0.0, 1.0]
        return m

    @staticmethod
    def get_scale_transform(at: SKMatrix) -> SKMatrix:
        values: list[float] = [0.0] * 9
        at.get_values(values)
        sX = at.scale_x
        sY = at.scale_y
        m = SKMatrix()
        m.values = [sX, 0.0, 0.0, 0.0, sY, 0.0, 0.0, 0.0, 1.0]
        return m

    @staticmethod
    def get_shear_instance(sx: float, sy: float) -> SKMatrix:
        return SKMatrix.create_skew(sx, sy)

    @staticmethod
    def identity() -> SKMatrix:
        return SKMatrix.create_identity()

    @staticmethod
    def is_default_scale_transform(at: SKMatrix) -> bool:
        sx = at.scale_x
        sy = at.scale_y
        shx = at.skew_x
        shy = at.skew_y
        precision = 1e-6
        # A C# float constant: StandardResolution / 72f in single precision.
        default_scale = struct.unpack(
            "<f", struct.pack("<f", imageconstants.StandardResolution / 72.0))[0]
        eq = MatrixPal.double_are_equal
        standard = (
            (eq(sx, default_scale, precision) or eq(sx, -default_scale, precision))
            and (eq(sy, default_scale, precision) or eq(sy, -default_scale, precision))
            and eq(shx, 0.0, precision)
            and eq(shy, 0.0, precision)
        )
        rotated = (
            eq(sx, 0.0, precision)
            and eq(sy, 0.0, precision)
            and (eq(shx, default_scale, precision) or eq(shx, -default_scale, precision))
            and (eq(shy, default_scale, precision) or eq(shy, -default_scale, precision))
        )
        return standard or rotated

    @staticmethod
    def is_uniform_scale_transform(t: SKMatrix, refScale: list[float]) -> bool:
        sx = t.scale_x
        sy = t.scale_y
        shx = t.skew_x
        shy = t.skew_y
        precision = 1e-6
        eq = MatrixPal.double_are_equal
        standard = (
            (eq(sx, sy, precision) or eq(sx, -sy, precision))
            and eq(shx, 0.0, precision)
            and eq(shy, 0.0, precision)
        )
        if standard:
            refScale[0] = abs(sx)
            return True
        rotated = (
            eq(sx, 0.0, precision)
            and eq(sy, 0.0, precision)
            and (eq(shx, shy, precision) or eq(shx, -shy, precision))
        )
        if rotated:
            refScale[0] = abs(shx)
            return True
        return False

    @property
    def native_matrix(self) -> SKMatrix:
        return self.__matrix

    @property
    def scale_x(self) -> float:
        return self.__matrix.scale_x

    @property
    def scale_y(self) -> float:
        return self.__matrix.scale_y

    @property
    def shear_x(self) -> float:
        return self.__matrix.skew_x

    @property
    def shear_y(self) -> float:
        return self.__matrix.skew_y

    @staticmethod
    def to_native_matrix(drMatrix: DrMatrix) -> SKMatrix:
        matrix = SKMatrix()
        matrix.values = [
            drMatrix.m_11, drMatrix.m_21, drMatrix.m_31,
            drMatrix.m_12, drMatrix.m_22, drMatrix.m_32,
            0.0, 0.0, 1.0,
        ]
        return matrix

    @overload
    @staticmethod
    def to_raw_string(drMatrix: DrMatrix, /) -> str: ...
    @overload
    @staticmethod
    def to_raw_string(point: PointF, /) -> str: ...
    @overload
    @staticmethod
    def to_raw_string(value: float, /) -> str: ...
    @staticmethod
    def to_raw_string(drMatrix: DrMatrix | PointF | float, /) -> str:
        # C# has a float and a double overload here; a Python float is both,
        # so the single-precision (4-byte) form is written.
        if isinstance(drMatrix, DrMatrix):
            parts = (drMatrix.m_11, drMatrix.m_12, drMatrix.m_21,
                     drMatrix.m_22, drMatrix.m_31, drMatrix.m_32)
            return ", ".join(_f32_hex(v) for v in parts)
        if isinstance(drMatrix, PointF):
            return f"{_f32_hex(drMatrix.x)}, {_f32_hex(drMatrix.y)}"
        return _f32_hex(drMatrix)

    @staticmethod
    def translate(originTransform: SKMatrix, x: float, y: float) -> None:
        trans = SKMatrix.create_translation(x, y)
        originTransform = SKMatrix.concat(originTransform, originTransform, trans)

    @property
    def translate_x(self) -> float:
        return self.__matrix.trans_x

    @property
    def translate_y(self) -> float:
        return self.__matrix.trans_y