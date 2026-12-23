from __future__ import annotations

import math
import struct
from typing import TYPE_CHECKING, overload

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from dotnet.drawing import PointF
    from dotnet.drawing import RectangleF
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import InvalidOperationException
    from aspose.foundation.skia.system.drawing.drawing2d.matrixorder import MatrixOrder
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    PointF = _lazy_import(globals(), 'PointF', 'dotnet.drawing', 'PointF')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    MatrixOrder = _lazy_import(globals(), 'MatrixOrder', 'aspose.foundation.skia.system.drawing.drawing2d.matrixorder', 'MatrixOrder')

if TYPE_CHECKING:
    from aspose.foundation.drawing.drmatrix import DrMatrix
    from aspose.foundation.collections.auto.pointflist import PointFList


def _f32(value: float) -> float:
    return struct.unpack("f", struct.pack("f", value))[0]


class DrMatrix_partial_part_1:
    def clone(self) -> DrMatrix:
        from aspose.foundation.drawing.drmatrix import DrMatrix

        clone = DrMatrix()
        clone.me_00 = self.me_00
        clone.me_10 = self.me_10
        clone.me_01 = self.me_01
        clone.me_11 = self.me_11
        clone.me_02 = self.me_02
        clone.me_12 = self.me_12
        clone._DrMatrix__state = self._DrMatrix__state
        clone._DrMatrix__type = self._DrMatrix__type
        return clone

    def create_inverse_matrix(self) -> DrMatrix:
        from aspose.foundation.drawing.drmatrix import DrMatrix

        if self.has_zero_determinant:
            raise InvalidOperationException(
                "Can't inverse the matrix, because its determinant is zero."
            )
        det = self.determinant
        im00 = self.me_11 / det
        im10 = -self.me_10 / det
        im01 = -self.me_01 / det
        im11 = self.me_00 / det
        im02 = (self.me_01 * self.me_12 - self.me_02 * self.me_11) / det
        im12 = (-self.me_00 * self.me_12 + self.me_10 * self.me_02) / det
        return DrMatrix(
            _f32(im00), _f32(im10), _f32(im01), _f32(im11), _f32(im02), _f32(im12)
        )

    @staticmethod
    def create_stretch_and_shear_matrix(
        srcRect: RectangleF, dstParallelogram: list[PointF]
    ) -> DrMatrix:
        from aspose.foundation.drawing.drmatrix import DrMatrix

        if dstParallelogram is None:
            raise ArgumentNullException("dstParallelogram")
        if len(dstParallelogram) != 3:
            raise ArgumentException(
                "Parallelogram points array should contain 3 points."
            )

        dst_top_left = dstParallelogram[0]
        dst_top_right = dstParallelogram[1]
        dst_bottom_left = dstParallelogram[2]

        m00 = _f32(_f32(dst_top_right.x - dst_top_left.x) / srcRect.width)
        m10 = _f32(_f32(dst_top_right.y - dst_top_left.y) / srcRect.width)
        m01 = _f32(_f32(dst_bottom_left.x - dst_top_left.x) / srcRect.height)
        m11 = _f32(_f32(dst_bottom_left.y - dst_top_left.y) / srcRect.height)
        m02 = dst_top_left.x - _f32(
            _f32(m00 * srcRect.left) + _f32(m01 * srcRect.top)
        )
        m12 = dst_top_left.y - _f32(
            _f32(m10 * srcRect.left) + _f32(m11 * srcRect.top)
        )

        return DrMatrix(m00, m10, m01, m11, m02, m12)

    @staticmethod
    def create_stretch_matrix(from_: RectangleF, to: RectangleF) -> DrMatrix:
        from aspose.foundation.drawing.drmatrix import DrMatrix

        matrix = DrMatrix()
        from_center_x = _f32(from_.x + _f32(from_.width / 2.0))
        from_center_y = _f32(from_.y + _f32(from_.height / 2.0))
        matrix.translate(-from_center_x, -from_center_y, MatrixOrder.Prepend)
        sx = _f32(to.width / from_.width)
        sy = _f32(to.height / from_.height)
        matrix.scale(sx, sy, MatrixOrder.Append)
        to_center_x = _f32(to.x + _f32(to.width / 2.0))
        to_center_y = _f32(to.y + _f32(to.height / 2.0))
        matrix.translate(to_center_x, to_center_y, MatrixOrder.Append)
        return matrix

    @overload
    def decompose_matrix(self) -> list[float]: ...
    @overload
    def decompose_matrix(self, coefficients: list[float], /) -> None: ...
    def decompose_matrix(self, coefficients: list[float] = ..., /) -> list[float] | None:
        if coefficients is ...:
            result = [0.0] * 6
            self.decompose_matrix(result)
            return result

        if self.has_zero_determinant:
            raise InvalidOperationException(
                "Can't decompose the matrix, because its determinant is zero."
            )
        det = self.determinant

        if mathutil.are_equal(self.m_22, 0):
            r = 90.0
            sy = -self.m_21
            sx = self.m_12
            hx = -self.m_11 / self.m_12
        else:
            r_rad = math.atan(-self.m_21 / self.m_22)
            sy = self.m_22 / math.cos(r_rad)
            r = mathutil.radians_to_degrees(r_rad)
            sx = det / sy
            hx = (self.m_11 * self.m_21 + self.m_12 * self.m_22) / det

        coefficients[0] = _f32(sx)
        coefficients[1] = _f32(sy)
        coefficients[2] = _f32(hx)
        coefficients[3] = _f32(r)
        coefficients[4] = self.m_31
        coefficients[5] = self.m_32
        return None

    def decompose_matrix_tshr(self) -> list[float]:
        components = self.decompose_matrix()

        determinant = self.determinant
        components[4] = _f32((self.m_22 * self.m_31 - self.m_21 * self.m_32) / determinant)
        components[5] = _f32((self.m_11 * self.m_32 - self.m_12 * self.m_31) / determinant)
        return components

    @overload
    def equals(self, obj: object, /) -> bool: ...
    @overload
    def equals(a: DrMatrix, b: DrMatrix, /) -> bool: ...
    def equals(self, obj: object | DrMatrix, b: DrMatrix = ..., /) -> bool:
        from aspose.foundation.drawing.drmatrix import DrMatrix

        # The instance form Equals(object) and the static form Equals(a, b)
        # reach here with the same two arguments: self is the first, obj the other.
        a = self
        c = obj if b is ... else b
        if a is c:
            return True
        if a is None:
            return False
        if c is None:
            return False
        if not isinstance(c, DrMatrix):
            return False
        return (
            a.me_00 == c.me_00
            and a.me_10 == c.me_10
            and a.me_01 == c.me_01
            and a.me_11 == c.me_11
            and a.me_02 == c.me_02
            and a.me_12 == c.me_12
        )

    @staticmethod
    def is_null_or_identity(matrix: DrMatrix) -> bool:
        return matrix is None or matrix.is_identity

    @property
    def m_11(self) -> float:
        return self.me_00

    @property
    def m_12(self) -> float:
        return self.me_10

    @property
    def m_21(self) -> float:
        return self.me_01

    @property
    def m_22(self) -> float:
        return self.me_11

    @property
    def m_32(self) -> float:
        return self.me_12

    def multiply(self, Tx: DrMatrix, order: MatrixOrder) -> None:
        from aspose.foundation.drawing.drmatrix import DrMatrix

        AP_I = DrMatrix._DrMatrix__apply_identity
        AP_T = DrMatrix._DrMatrix__apply_translate
        AP_S = DrMatrix._DrMatrix__apply_scale
        AP_H = DrMatrix._DrMatrix__apply_shear
        TY_T = DrMatrix.TypeTranslation
        TY_U = DrMatrix._DrMatrix__type_unknown

        if order == MatrixOrder.Prepend:
            self.prepend_multiply(Tx)
            return

        m0 = 0.0
        m1 = 0.0
        mystate = self._DrMatrix__state
        txstate = Tx._DrMatrix__state

        if txstate == AP_I:
            return

        if txstate == AP_T:
            if mystate in (AP_I, AP_S, AP_H, AP_H | AP_S):
                self.me_02 = Tx.me_02
                self.me_12 = Tx.me_12
                self._DrMatrix__state = mystate | AP_T
                self._DrMatrix__type |= TY_T
            elif mystate in (AP_T, AP_S | AP_T, AP_H | AP_T, AP_H | AP_S | AP_T):
                self.me_02 = self.me_02 + Tx.me_02
                self.me_12 = self.me_12 + Tx.me_12
            return

        if txstate == AP_S:
            if mystate == AP_T or mystate == AP_I:
                self._DrMatrix__state = mystate | AP_S
            t00 = Tx.me_00
            t11 = Tx.me_11
            if mystate & AP_H:
                self.me_01 = self.me_01 * t00
                self.me_10 = self.me_10 * t11
                if mystate & AP_S:
                    self.me_00 = self.me_00 * t00
                    self.me_11 = self.me_11 * t11
            else:
                self.me_00 = self.me_00 * t00
                self.me_11 = self.me_11 * t11
            if mystate & AP_T:
                self.me_02 = self.me_02 * t00
                self.me_12 = self.me_12 * t11
            self._DrMatrix__type = TY_U
            return

        if txstate == AP_H:
            if mystate == (AP_H | AP_T) or mystate == AP_H:
                mystate = mystate | AP_S
                self._DrMatrix__state = mystate ^ AP_H

            if (
                mystate == AP_T
                or mystate == AP_I
                or mystate == (AP_S | AP_T)
                or mystate == AP_S
            ):
                self._DrMatrix__state = mystate ^ AP_H

            t01 = Tx.me_01
            t10 = Tx.me_10

            m0 = self.me_00
            self.me_00 = self.me_10 * t01
            self.me_10 = m0 * t10

            m0 = self.me_01
            self.me_01 = self.me_11 * t01
            self.me_11 = m0 * t10

            m0 = self.me_02
            self.me_02 = self.me_12 * t01
            self.me_12 = m0 * t10
            self._DrMatrix__type = TY_U
            return

        # If Tx has more than one attribute, it is not worth optimizing
        # all of those cases...
        t00 = Tx.me_00
        t01 = Tx.me_01
        t02 = Tx.me_02
        t10 = Tx.me_10
        t11 = Tx.me_11
        t12 = Tx.me_12
        # extracted here to remove fall-throws
        if mystate & AP_T:
            m0 = self.me_02
            m1 = self.me_12
            t02 = _f32(_f32(t02 + _f32(m0 * t00)) + _f32(m1 * t01))
            t12 = _f32(_f32(t12 + _f32(m0 * t10)) + _f32(m1 * t11))

        if mystate in (AP_H | AP_S | AP_T, AP_H | AP_S):
            self.me_02 = t02
            self.me_12 = t12

            m0 = self.me_00
            m1 = self.me_10
            self.me_00 = _f32(_f32(m0 * t00) + _f32(m1 * t01))
            self.me_10 = _f32(_f32(m0 * t10) + _f32(m1 * t11))

            m0 = self.me_01
            m1 = self.me_11
            self.me_01 = _f32(_f32(m0 * t00) + _f32(m1 * t01))
            self.me_11 = _f32(_f32(m0 * t10) + _f32(m1 * t11))

        elif mystate in (AP_H | AP_T, AP_H):
            self.me_02 = t02
            self.me_12 = t12

            m0 = self.me_10
            self.me_00 = m0 * t01
            self.me_10 = m0 * t11

            m0 = self.me_01
            self.me_01 = m0 * t00
            self.me_11 = m0 * t10

        elif mystate in (AP_S | AP_T, AP_S):
            self.me_02 = t02
            self.me_12 = t12

            m0 = self.me_00
            self.me_00 = m0 * t00
            self.me_10 = m0 * t10

            m0 = self.me_11
            self.me_01 = m0 * t01
            self.me_11 = m0 * t11

        elif mystate in (AP_T, AP_I):
            self.me_02 = t02
            self.me_12 = t12

            self.me_00 = t00
            self.me_10 = t10

            self.me_01 = t01
            self.me_11 = t11

            self._DrMatrix__state = mystate | txstate
            self._DrMatrix__type = TY_U
            return

        else:
            # NOTREACHED
            self.state_error()

        self.update_state()

    def prepend_multiply(self, Tx: DrMatrix) -> None:
        from aspose.foundation.drawing.drmatrix import DrMatrix

        AP_I = DrMatrix._DrMatrix__apply_identity
        AP_T = DrMatrix._DrMatrix__apply_translate
        AP_S = DrMatrix._DrMatrix__apply_scale
        AP_H = DrMatrix._DrMatrix__apply_shear
        TY_U = DrMatrix._DrMatrix__type_unknown

        # analog of java AffineTransform.concatenate()
        M0 = 0.0
        M1 = 0.0
        mystate = self._DrMatrix__state
        txstate = Tx._DrMatrix__state

        if mystate == AP_I:
            self.me_00 = Tx.me_00
            self.me_11 = Tx.me_11
            self.me_01 = Tx.me_01
            self.me_10 = Tx.me_10
            self.me_02 = Tx.me_02
            self.me_12 = Tx.me_12

            self._DrMatrix__state = txstate
            self._DrMatrix__type = Tx._DrMatrix__type
            return

        if txstate == AP_I:
            return

        if txstate == AP_T:
            self.translate(Tx.me_02, Tx.me_12, MatrixOrder.Prepend)
            return

        if txstate == AP_S:
            self.scale(Tx.me_00, Tx.me_11, MatrixOrder.Prepend)
            return

        if txstate == AP_H:
            if mystate in (AP_H | AP_S | AP_T, AP_H | AP_S):
                T01 = Tx.me_01
                T10 = Tx.me_10
                M0 = self.me_00
                self.me_00 = self.me_01 * T10
                self.me_01 = M0 * T01
                M0 = self.me_10
                self.me_10 = self.me_11 * T10
                self.me_11 = M0 * T01
                self._DrMatrix__type = TY_U
                return
            elif mystate in (AP_H | AP_T, AP_H):
                self.me_00 = self.me_01 * Tx.me_10
                self.me_01 = 0.0
                self.me_11 = self.me_10 * Tx.me_01
                self.me_10 = 0.0
                self._DrMatrix__state = mystate ^ (AP_H | AP_S)
                self._DrMatrix__type = TY_U
                return
            elif mystate in (AP_S | AP_T, AP_S):
                self.me_01 = self.me_00 * Tx.me_01
                self.me_00 = 0.0
                self.me_10 = self.me_11 * Tx.me_10
                self.me_11 = 0.0
                self._DrMatrix__state = mystate ^ (AP_H | AP_S)
                self._DrMatrix__type = TY_U
                return
            elif mystate == AP_T:
                self.me_00 = 0.0
                self.me_01 = Tx.me_01
                self.me_10 = Tx.me_10
                self.me_11 = 0.0
                self._DrMatrix__state = AP_T | AP_H
                self._DrMatrix__type = TY_U
                return
            # otherwise: do nothing, fall to the general path

        # If Tx has more than one attribute, it is not worth optimizing
        # all of those cases...
        T00 = Tx.me_00
        T01 = Tx.me_01
        T02 = Tx.me_02
        T10 = Tx.me_10
        T11 = Tx.me_11
        T12 = Tx.me_12

        if mystate in (AP_H | AP_S, AP_H | AP_S | AP_T):
            # to remove fall-throw
            if mystate == (AP_H | AP_S):
                self._DrMatrix__state = mystate | txstate
            M0 = self.me_00
            M1 = self.me_01
            self.me_00 = _f32(_f32(T00 * M0) + _f32(T10 * M1))
            self.me_01 = _f32(_f32(T01 * M0) + _f32(T11 * M1))
            self.me_02 = _f32(_f32(self.me_02 + _f32(T02 * M0)) + _f32(T12 * M1))

            M0 = self.me_10
            M1 = self.me_11
            self.me_10 = _f32(_f32(T00 * M0) + _f32(T10 * M1))
            self.me_11 = _f32(_f32(T01 * M0) + _f32(T11 * M1))
            self.me_12 = _f32(_f32(self.me_12 + _f32(T02 * M0)) + _f32(T12 * M1))
            self._DrMatrix__type = TY_U
            return

        elif mystate in (AP_H | AP_T, AP_H):
            M0 = self.me_01
            self.me_00 = T10 * M0
            self.me_01 = T11 * M0
            self.me_02 = self.me_02 + _f32(T12 * M0)

            M0 = self.me_10
            self.me_10 = T00 * M0
            self.me_11 = T01 * M0
            self.me_12 = self.me_12 + _f32(T02 * M0)

        elif mystate in (AP_S | AP_T, AP_S):
            M0 = self.me_00
            self.me_00 = T00 * M0
            self.me_01 = T01 * M0
            self.me_02 = self.me_02 + _f32(T02 * M0)

            M0 = self.me_11
            self.me_10 = T10 * M0
            self.me_11 = T11 * M0
            self.me_12 = self.me_12 + _f32(T12 * M0)

        elif mystate == AP_T:
            self.me_00 = T00
            self.me_01 = T01
            self.me_02 = self.me_02 + T02

            self.me_10 = T10
            self.me_11 = T11
            self.me_12 = self.me_12 + T12
            self._DrMatrix__state = txstate | AP_T
            self._DrMatrix__type = TY_U
            return

        else:
            # NOTREACHED
            self.state_error()

        self.update_state()

    def prepend_rotate_at(self, angle: float, point: PointF) -> None:
        # REMIND: Simple for now - optimize later
        self.translate(point.x, point.y, MatrixOrder.Prepend)
        self.rotate(angle, MatrixOrder.Prepend)
        self.translate(-point.x, -point.y, MatrixOrder.Prepend)

    def prepend_translate(self, tx: float, ty: float) -> None:
        from aspose.foundation.drawing.drmatrix import DrMatrix

        AP_I = DrMatrix._DrMatrix__apply_identity
        AP_T = DrMatrix._DrMatrix__apply_translate
        AP_S = DrMatrix._DrMatrix__apply_scale
        AP_H = DrMatrix._DrMatrix__apply_shear
        TY_T = DrMatrix.TypeTranslation
        TY_I = DrMatrix.TypeIdentity
        TY_U = DrMatrix._DrMatrix__type_unknown

        state = self._DrMatrix__state

        if state == (AP_H | AP_S | AP_T):
            self.me_02 = _f32(_f32(tx * self.me_00) + _f32(ty * self.me_01)) + self.me_02
            self.me_12 = _f32(_f32(tx * self.me_10) + _f32(ty * self.me_11)) + self.me_12
            if self.me_02 == 0.0 and self.me_12 == 0.0:
                self._DrMatrix__state = AP_H | AP_S
                if self._DrMatrix__type != TY_U:
                    self._DrMatrix__type -= TY_T
            return

        if state == (AP_H | AP_S):
            self.me_02 = _f32(tx * self.me_00) + _f32(ty * self.me_01)
            self.me_12 = _f32(tx * self.me_10) + _f32(ty * self.me_11)
            if self.me_02 != 0.0 or self.me_12 != 0.0:
                self._DrMatrix__state = AP_H | AP_S | AP_T
                self._DrMatrix__type |= TY_T
            return

        if state == (AP_H | AP_T):
            self.me_02 = _f32(ty * self.me_01) + self.me_02
            self.me_12 = _f32(tx * self.me_10) + self.me_12
            if self.me_02 == 0.0 and self.me_12 == 0.0:
                self._DrMatrix__state = AP_H
                if self._DrMatrix__type != TY_U:
                    self._DrMatrix__type -= TY_T
            return

        if state == AP_H:
            self.me_02 = ty * self.me_01
            self.me_12 = tx * self.me_10
            if self.me_02 != 0.0 or self.me_12 != 0.0:
                self._DrMatrix__state = AP_H | AP_T
                self._DrMatrix__type |= TY_T
            return

        if state == (AP_S | AP_T):
            self.me_02 = _f32(tx * self.me_00) + self.me_02
            self.me_12 = _f32(ty * self.me_11) + self.me_12
            if self.me_02 == 0.0 and self.me_12 == 0.0:
                self._DrMatrix__state = AP_S
                if self._DrMatrix__type != TY_U:
                    self._DrMatrix__type -= TY_T
            return

        if state == AP_S:
            self.me_02 = tx * self.me_00
            self.me_12 = ty * self.me_11
            if self.me_02 != 0.0 or self.me_12 != 0.0:
                self._DrMatrix__state = AP_S | AP_T
                self._DrMatrix__type |= TY_T
            return

        if state == AP_T:
            self.me_02 = tx + self.me_02
            self.me_12 = ty + self.me_12
            if self.me_02 == 0.0 and self.me_12 == 0.0:
                self._DrMatrix__state = AP_I
                self._DrMatrix__type = TY_I
            return

        if state == AP_I:
            self.me_02 = tx
            self.me_12 = ty
            if tx != 0.0 or ty != 0.0:
                self._DrMatrix__state = AP_T
                self._DrMatrix__type = TY_T
            return

        # NOTREACHED
        self.state_error()

    def rotate_at(self, angle: float, point: PointF, order: MatrixOrder) -> None:
        if order == MatrixOrder.Prepend:
            self.prepend_rotate_at(angle, point)
            return

        # MatrixOrder.Append
        self.translate(-point.x, -point.y, MatrixOrder.Append)
        self.rotate(angle, MatrixOrder.Append)
        self.translate(point.x, point.y, MatrixOrder.Append)

    def transform(self, rect: RectangleF) -> RectangleF:
        from aspose.foundation.drawing import geometryutil

        tl = self.transform_point(PointF(rect.left, rect.top))
        br = self.transform_point(PointF(rect.right, rect.bottom))
        # WORDSNET-7174.
        # The top left point of a source rectangle is
        # not always top left for a transformed rectangle.
        # The same applies to bottom right point.
        # So create rectangle from two new points.
        return geometryutil.get_bounds([tl, br])

    @overload
    def transform_point(self, point: PointF, /) -> PointF: ...
    @overload
    def transform_point(self, px: float, py: float, /) -> PointF: ...
    def transform_point(self, point: PointF | float, py: float = ..., /) -> PointF:
        if py is ...:
            return self.transform_point(point.x, point.y)

        px = point
        result = PointF(px, py)
        state = self._DrMatrix__state

        # Used 'points[index]' for assignment since PointF is value type in .Net.
        x = result.x
        y = result.y

        from aspose.foundation.drawing.drmatrix import DrMatrix

        AP_T = DrMatrix._DrMatrix__apply_translate
        AP_S = DrMatrix._DrMatrix__apply_scale
        AP_H = DrMatrix._DrMatrix__apply_shear
        AP_I = DrMatrix._DrMatrix__apply_identity

        if state == (AP_H | AP_S | AP_T):
            result = PointF(
                _f32(_f32(x * self.me_00) + _f32(y * self.me_01)) + self.me_02,
                _f32(_f32(x * self.me_10) + _f32(y * self.me_11)) + self.me_12,
            )
        elif state == (AP_H | AP_S):
            result = PointF(
                _f32(x * self.me_00) + _f32(y * self.me_01),
                _f32(x * self.me_10) + _f32(y * self.me_11),
            )
        elif state == (AP_H | AP_T):
            result = PointF(
                _f32(y * self.me_01) + self.me_02,
                _f32(x * self.me_10) + self.me_12,
            )
        elif state == AP_H:
            result = PointF(y * self.me_01, x * self.me_10)
        elif state == (AP_S | AP_T):
            result = PointF(
                _f32(x * self.me_00) + self.me_02,
                _f32(y * self.me_11) + self.me_12,
            )
        elif state == AP_S:
            result = PointF(x * self.me_00, y * self.me_11)
        elif state == AP_T:
            result = PointF(x + self.me_02, y + self.me_12)
        elif state == AP_I:
            # do nothing
            pass
        else:
            # NOTREACHED
            self.state_error()
        return result

    @overload
    def transform_points(self, points: PointFList, /) -> None: ...
    @overload
    def transform_points(self, points: list[PointF], startIndex: int, numberOfPoints: int, /) -> None: ...
    @overload
    def transform_points(self, points: list[PointF], /) -> None: ...
    def transform_points(
        self,
        points: PointFList | list[PointF],
        startIndex: int = ...,
        numberOfPoints: int = ...,
        /,
    ) -> None:
        if self.is_identity:
            return

        if startIndex is ...:
            count = len(points) if isinstance(points, list) else points.count
            for i in range(count):
                points[i] = self.transform_point(points[i])
            return

        end = startIndex + numberOfPoints
        if end > len(points):
            end = len(points)

        for index in range(startIndex, end):
            points[index] = self.transform_point(points[index])

    def transform_to_parallelogram(self, rect: RectangleF) -> list[PointF]:
        points = [
            PointF(rect.left, rect.top),
            PointF(rect.right, rect.top),
            PointF(rect.right, rect.bottom),
            PointF(rect.left, rect.bottom),
        ]
        self.transform_points(points)
        return points

    def translate(self, offsetX: float, offsetY: float, order: MatrixOrder) -> None:
        from aspose.foundation.drawing.drmatrix import DrMatrix

        AP_I = DrMatrix._DrMatrix__apply_identity
        AP_T = DrMatrix._DrMatrix__apply_translate
        AP_S = DrMatrix._DrMatrix__apply_scale
        AP_H = DrMatrix._DrMatrix__apply_shear
        TY_T = DrMatrix.TypeTranslation

        if order == MatrixOrder.Prepend:
            self.prepend_translate(offsetX, offsetY)
            return

        # MatrixOrder.Append
        state = self._DrMatrix__state
        if state in (AP_I, AP_S, AP_H, AP_H | AP_S):
            # this has no TRANSLATE
            self.me_02 = offsetX
            self.me_12 = offsetY
            self._DrMatrix__state |= AP_T
            self._DrMatrix__type |= TY_T
        elif state in (AP_T, AP_S | AP_T, AP_H | AP_T, AP_H | AP_S | AP_T):
            # this has one TRANSLATE too
            self.me_02 = self.me_02 + offsetX
            self.me_12 = self.me_12 + offsetY

    @staticmethod
    def op_equality(a: DrMatrix, b: DrMatrix) -> bool:
        from aspose.foundation.drawing.drmatrix import DrMatrix

        return DrMatrix.equals(a, b)

    @staticmethod
    def op_inequality(a: DrMatrix, b: DrMatrix) -> bool:
        from aspose.foundation.drawing.drmatrix import DrMatrix

        return not DrMatrix.equals(a, b)