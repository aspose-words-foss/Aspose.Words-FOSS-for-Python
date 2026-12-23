from __future__ import annotations
from aspose.foundation.drawing.drmatrix_partial_part_1 import DrMatrix_partial_part_1

import math
import struct
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.foundation.skia.system.drawing.drawing2d.matrixorder import MatrixOrder
    from dotnet.exceptions import InvalidOperationException
    from dotnet.globalization import NumberFormatting
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    MatrixOrder = _lazy_import(globals(), 'MatrixOrder', 'aspose.foundation.skia.system.drawing.drawing2d.matrixorder', 'MatrixOrder')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    NumberFormatting = _lazy_import(globals(), 'NumberFormatting', 'dotnet.globalization', 'NumberFormatting')


class DrMatrix(DrMatrix_partial_part_1):
    TypeIdentity: int = 0
    TypeTranslation: int = 1
    TypeUniformScale: int = 2
    TypeGeneralScale: int = 4
    TypeMaskScale: int = (TypeUniformScale | TypeGeneralScale)
    TypeFlip: int = 64
    TypeQuadrantRotation: int = 8
    TypeGeneralRotation: int = 16
    TypeMaskRotation: int = (TypeQuadrantRotation | TypeGeneralRotation)
    TypeGeneralTransform: int = 32

    __type_unknown: int = -1
    __apply_identity: int = 0
    __apply_translate: int = 1
    __apply_scale: int = 2
    __apply_shear: int = 4
    __rot_90_conversion: list[int] = [4, 5, 4, 5, 2, 3, 6, 7]

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, M11: float, M12: float, M21: float, M22: float, M31: float, M32: float, /) -> None: ...
    def __init__(self, M11: float = ..., M12: float = ..., M21: float = ..., M22: float = ..., M31: float = ..., M32: float = ..., /) -> None:
        self.__locked = False
        self.__matrix_elem_00 = 0.0
        self.__matrix_elem_10 = 0.0
        self.__matrix_elem_01 = 0.0
        self.__matrix_elem_11 = 0.0
        self.__matrix_elem_02 = 0.0
        self.__matrix_elem_12 = 0.0
        self.__state = 0
        self.__type = 0
        if M11 is ...:
            self.me_00 = 1.0
            self.me_11 = 1.0
        else:
            def _to_float32(value: float) -> float:
                # The C# parameters are float: each value is a 32-bit float.
                try:
                    return struct.unpack("<f", struct.pack("<f", value))[0]
                except OverflowError:
                    return math.copysign(math.inf, value)

            self.me_00 = _to_float32(M11)
            self.me_10 = _to_float32(M12)
            self.me_01 = _to_float32(M21)
            self.me_11 = _to_float32(M22)
            self.me_02 = _to_float32(M31)
            self.me_12 = _to_float32(M32)
            self.update_state()

    def __str__(self) -> str:
        return self.to_string()

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    def append_rotate_180(self) -> None:
        self.me_00 = -self.me_00
        self.me_01 = -self.me_01
        self.me_10 = -self.me_10
        self.me_11 = -self.me_11
        self.me_02 = -self.me_02
        self.me_12 = -self.me_12
        self.update_state()

    def append_rotate_270(self) -> None:
        m = self.me_00
        self.me_00 = self.me_10
        self.me_10 = -m
        m = self.me_01
        self.me_01 = self.me_11
        self.me_11 = -m
        m = self.me_02
        self.me_02 = self.me_12
        self.me_12 = -m
        self.update_state()

    def append_rotate_90(self) -> None:
        m = self.me_00
        self.me_00 = -self.me_10
        self.me_10 = m
        m = self.me_01
        self.me_01 = -self.me_11
        self.me_11 = m
        m = self.me_02
        self.me_02 = -self.me_12
        self.me_12 = m
        self.update_state()

    @property
    def determinant(self) -> float:
        return self.me_00 * self.me_11 - self.me_01 * self.me_10

    @staticmethod
    def equals_ignore_translation(a: DrMatrix, b: DrMatrix) -> bool:
        if a is b:
            return True
        if a is None:
            return False
        if b is None:
            return False
        return (
            mathutil.are_equal(a.me_00, b.me_00) and
            mathutil.are_equal(a.me_10, b.me_10) and
            mathutil.are_equal(a.me_01, b.me_01) and
            mathutil.are_equal(a.me_11, b.me_11)
        )

    def get_elements(self) -> list[float]:
        return [self.me_00, self.me_10, self.me_01, self.me_11, self.me_02, self.me_12]

    def get_hash_code(self) -> int:
        def single_bits(v: float) -> int:
            bits = struct.unpack("<i", struct.pack("<f", v))[0]
            if math.isnan(v) or v == 0.0:
                bits &= 0x7F800000
            return bits

        def wrap64(x: int) -> int:
            return ((x + (1 << 63)) & 0xFFFFFFFFFFFFFFFF) - (1 << 63)

        def wrap32(x: int) -> int:
            return ((x + (1 << 31)) & 0xFFFFFFFF) - (1 << 31)

        bits = single_bits(self.me_00)
        bits = wrap64(bits * 31 + single_bits(self.me_01))
        bits = wrap64(bits * 31 + single_bits(self.me_02))
        bits = wrap64(bits * 31 + single_bits(self.me_10))
        bits = wrap64(bits * 31 + single_bits(self.me_11))
        bits = wrap64(bits * 31 + single_bits(self.me_12))
        return wrap32(bits) ^ wrap32(bits >> 32)

    @property
    def has_shear(self) -> bool:
        return (self.me_10 != 0) or (self.me_01 != 0)

    @property
    def has_zero_determinant(self) -> bool:
        return mathutil.is_zero(self.determinant)

    @property
    def is_identity(self) -> bool:
        return (self.me_00 == 1.0) and (self.me_10 == 0.0) and (self.me_01 == 0.0) and (self.me_11 == 1.0) and (self.me_02 == 0.0) and (self.me_12 == 0.0)

    def lock(self) -> None:
        self.locked = True

    @property
    def locked(self) -> bool:
        return self.__locked

    @locked.setter
    def locked(self, value: bool) -> None:
        self.__locked = value

    @property
    def m_31(self) -> float:
        return self.me_02

    @property
    def me_00(self) -> float:
        return self.__matrix_elem_00

    @me_00.setter
    def me_00(self, value: float) -> None:
        self.throw_if_locked()
        self.__matrix_elem_00 = value

    @property
    def me_01(self) -> float:
        return self.__matrix_elem_01

    @me_01.setter
    def me_01(self, value: float) -> None:
        self.throw_if_locked()
        # The C# field is float: every value it holds is a 32-bit float.
        try:
            value = struct.unpack("<f", struct.pack("<f", value))[0]
        except OverflowError:
            value = math.copysign(math.inf, value)
        self.__matrix_elem_01 = value

    @property
    def me_02(self) -> float:
        return self.__matrix_elem_02

    @me_02.setter
    def me_02(self, value: float) -> None:
        self.throw_if_locked()
        # The C# field is float: every value it holds is a 32-bit float.
        try:
            value = struct.unpack("<f", struct.pack("<f", value))[0]
        except OverflowError:
            value = math.copysign(math.inf, value)
        self.__matrix_elem_02 = value

    @property
    def me_10(self) -> float:
        return self.__matrix_elem_10

    @me_10.setter
    def me_10(self, value: float) -> None:
        self.throw_if_locked()
        # The C# field is float: every value it holds is a 32-bit float.
        try:
            value = struct.unpack("<f", struct.pack("<f", value))[0]
        except OverflowError:
            value = math.copysign(math.inf, value)
        self.__matrix_elem_10 = value

    @property
    def me_11(self) -> float:
        return self.__matrix_elem_11

    @me_11.setter
    def me_11(self, value: float) -> None:
        self.throw_if_locked()
        self.__matrix_elem_11 = value

    @property
    def me_12(self) -> float:
        return self.__matrix_elem_12

    @me_12.setter
    def me_12(self, value: float) -> None:
        self.throw_if_locked()
        self.__matrix_elem_12 = value

    def prepend_rotate(self, angle: float) -> None:
        if angle == 0.0:
            return
        if angle == 90.0 or angle == -270.0:
            self.rotate_90()
        elif angle == -90.0 or angle == 270.0:
            self.rotate_270()
        elif angle == 180.0 or angle == -180.0:
            self.rotate_180()
        else:
            radians = mathutil.degrees_to_radians(angle)
            sin = math.sin(radians)
            cos = math.cos(radians)
            if cos != 1.0:
                def _to_float32(value: float) -> float:
                    # The C# casts to float: each value is rounded to a 32-bit float.
                    try:
                        return struct.unpack("<f", struct.pack("<f", value))[0]
                    except OverflowError:
                        return math.copysign(math.inf, value)

                m0 = self.me_00
                m1 = self.me_01
                self.me_00 = _to_float32(cos * m0 + sin * m1)
                self.me_01 = _to_float32(-sin * m0 + cos * m1)
                m0 = self.me_10
                m1 = self.me_11
                self.me_10 = _to_float32(cos * m0 + sin * m1)
                self.me_11 = _to_float32(-sin * m0 + cos * m1)
                self.update_state()

    def prepend_scale(self, sx: float, sy: float) -> None:
        state = self.__state
        sh = self.__apply_shear
        sc = self.__apply_scale
        tr = self.__apply_translate
        idn = self.__apply_identity
        unknown = self.__type_unknown

        # added to delete fall-throw from switch
        if (state & sc) != 0:
            self.me_00 *= sx
            self.me_11 *= sy

        if state in (sh | sc | tr, sh | sc, sh | tr, sh):
            self.me_01 *= sy
            self.me_10 *= sx
            if self.me_01 == 0.0 and self.me_10 == 0.0:
                state &= tr
                if self.me_00 == 1.0 and self.me_11 == 1.0:
                    self.__type = (self.TypeIdentity if state == idn
                                   else self.TypeTranslation)
                else:
                    state |= sc
                    self.__type = unknown
                self.__state = state
            return
        elif state in (sc | tr, sc):
            if self.me_00 == 1.0 and self.me_11 == 1.0:
                state &= tr
                self.__state = state
                self.__type = (self.TypeIdentity if state == idn
                               else self.TypeTranslation)
            else:
                self.__type = unknown
            return
        elif state in (tr, idn):
            self.me_00 = sx
            self.me_11 = sy
            if sx != 1.0 or sy != 1.0:
                self.__state = state | sc
                self.__type = unknown
            return
        else:
            self.state_error()

    def reset(self) -> None:
        self.me_00 = 1.0
        self.me_11 = 1.0
        self.me_10 = 0.0
        self.me_01 = 0.0
        self.me_02 = 0.0
        self.me_12 = 0.0
        self.__state = self.__apply_identity
        self.__type = self.TypeIdentity

    def rotate(self, angle: float, order: MatrixOrder) -> None:
        def _to_float32(value: float) -> float:
            # The C# casts to float: each value is rounded to a 32-bit float.
            try:
                return struct.unpack("<f", struct.pack("<f", value))[0]
            except OverflowError:
                return math.copysign(math.inf, value)

        angle = _to_float32(mathutil.normalize_angle(angle))
        if mathutil.is_zero(angle):
            return

        if order == MatrixOrder.Prepend:
            self.prepend_rotate(angle)
            return

        # MatrixOrder.Append
        if angle == 90.0 or angle == -270.0:
            self.append_rotate_90()
        elif angle == -90.0 or angle == 270.0:
            self.append_rotate_270()
        elif angle == 180.0 or angle == -180.0:
            self.append_rotate_180()
        else:
            radians = mathutil.degrees_to_radians(angle)
            sin = math.sin(radians)
            cos = math.cos(radians)
            if cos != 1.0:
                m0 = self.me_00
                m1 = self.me_10
                self.me_00 = _to_float32(cos * m0 - sin * m1)
                self.me_10 = _to_float32(sin * m0 + cos * m1)
                m0 = self.me_01
                m1 = self.me_11
                self.me_01 = _to_float32(cos * m0 - sin * m1)
                self.me_11 = _to_float32(sin * m0 + cos * m1)
                m0 = self.me_02
                m1 = self.me_12
                self.me_02 = _to_float32(cos * m0 - sin * m1)
                self.me_12 = _to_float32(sin * m0 + cos * m1)
                self.update_state()

    def rotate_180(self) -> None:
        self.me_00 = -self.me_00
        self.me_11 = -self.me_11
        state = self.__state
        if (state & self.__apply_shear) != 0:
            # If there was a shear, then this rotation has no
            # effect on the state.
            self.me_01 = -self.me_01
            self.me_10 = -self.me_10
        else:
            # No shear means the SCALE state may toggle when
            # m00 and m11 are negated.
            if self.me_00 == 1.0 and self.me_11 == 1.0:
                self.__state = state & ~self.__apply_scale
            else:
                self.__state = state | self.__apply_scale
        self.__type = self.__type_unknown

    def rotate_270(self) -> None:
        m = self.me_00
        self.me_00 = -self.me_01
        self.me_01 = m
        m = self.me_10
        self.me_10 = -self.me_11
        self.me_11 = m
        sh = self.__apply_shear
        sc = self.__apply_scale
        state = self.__rot_90_conversion[self.__state]
        if (state & (sh | sc)) == sc and self.me_00 == 1.0 and self.me_11 == 1.0:
            state -= sc
        self.__state = state
        self.__type = self.__type_unknown

    def rotate_90(self) -> None:
        m = self.me_00
        self.me_00 = self.me_01
        self.me_01 = -m
        m = self.me_10
        self.me_10 = self.me_11
        self.me_11 = -m
        sh = self.__apply_shear
        sc = self.__apply_scale
        state = self.__rot_90_conversion[self.__state]
        if (state & (sh | sc)) == sc and self.me_00 == 1.0 and self.me_11 == 1.0:
            state -= sc
        self.__state = state
        self.__type = self.__type_unknown

    @overload
    def scale(self, scaleFactor: float, order: MatrixOrder, /) -> None: ...
    @overload
    def scale(self, scaleX: float, scaleY: float, order: MatrixOrder, /) -> None: ...
    def scale(self, scaleFactor: float, order: MatrixOrder | float, order_3: MatrixOrder = ..., /) -> None:
        if order_3 is ...:
            scale_x = scaleFactor
            scale_y = scaleFactor
            order_value = order
        else:
            scale_x = scaleFactor
            scale_y = order
            order_value = order_3

        if order_value == MatrixOrder.Prepend:
            self.prepend_scale(scale_x, scale_y)
            return

        # MatrixOrder.Append
        # Only these two existing states need a new state
        if self.__state == self.__apply_translate or self.__state == self.__apply_identity:
            self.__state = self.__state | self.__apply_scale

        if (self.__state & self.__apply_shear) != 0:
            self.me_01 *= scale_x
            self.me_10 *= scale_y
            if (self.__state & self.__apply_scale) != 0:
                self.me_00 *= scale_x
                self.me_11 *= scale_y
        else:
            self.me_00 *= scale_x
            self.me_11 *= scale_y

        if (self.__state & self.__apply_translate) != 0:
            self.me_02 *= scale_x
            self.me_12 *= scale_y

        self.__type = self.__type_unknown
        return

    @staticmethod
    def state_error() -> None:
        raise InvalidOperationException("Missing case in transform state switch.")

    def throw_if_locked(self) -> None:
        if self.locked:
            raise InvalidOperationException("Locked matrix cannot be changed.")

    def to_string(self) -> str:
        return ", ".join(
            NumberFormatting.single(v, None, None)
            for v in (self.me_00, self.me_10, self.me_01, self.me_11, self.me_02, self.me_12)
        )

    def update_state(self) -> None:
        if self.me_01 == 0.0 and self.me_10 == 0.0:
            if self.me_00 == 1.0 and self.me_11 == 1.0:
                if self.me_02 == 0.0 and self.me_12 == 0.0:
                    self.__state = self.__apply_identity
                    self.__type = self.TypeIdentity
                else:
                    self.__state = self.__apply_translate
                    self.__type = self.TypeTranslation
            else:
                if self.me_02 == 0.0 and self.me_12 == 0.0:
                    self.__state = self.__apply_scale
                else:
                    self.__state = self.__apply_scale | self.__apply_translate
                self.__type = self.__type_unknown
        else:
            if self.me_00 == 0.0 and self.me_11 == 0.0:
                if self.me_02 == 0.0 and self.me_12 == 0.0:
                    self.__state = self.__apply_shear
                else:
                    self.__state = self.__apply_shear | self.__apply_translate
                self.__type = self.__type_unknown
            else:
                if self.me_02 == 0.0 and self.me_12 == 0.0:
                    self.__state = self.__apply_shear | self.__apply_scale
                else:
                    self.__state = self.__apply_shear | self.__apply_scale | self.__apply_translate
                self.__type = self.__type_unknown