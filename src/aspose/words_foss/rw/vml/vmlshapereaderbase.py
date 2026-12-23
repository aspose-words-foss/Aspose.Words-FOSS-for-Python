from __future__ import annotations
from typing import overload

from dotnet.exceptions import InvalidOperationException
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.rw.vml.vmlquantity import VmlQuantity
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
else:
    VmlQuantity = _lazy_import(globals(), 'VmlQuantity', 'aspose.words_foss.rw.vml.vmlquantity', 'VmlQuantity')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')


class VmlShapeReaderBase:
    WarningMessageFormat: str = "Import of element '{0}' is not supported upon VML import by Aspose.Words."

    @staticmethod
    def set_2_d_fixed(shape: ShapeBase, attrX: int, attrY: int, value: str) -> None:
        attr_values = VmlShapeReaderBase.vml_to_quantity_array(value)

        VmlShapeReaderBase.set_fixed_attribute(shape, attrX, attr_values[0])

        if len(attr_values) > 1:
            VmlShapeReaderBase.set_fixed_attribute(shape, attrY, attr_values[1])

    @overload
    @staticmethod
    def set_bool_attribute(shape: ShapeBase, shapeAttr: int, value: str, /) -> None: ...
    @overload
    @staticmethod
    def set_bool_attribute(shape: ShapeBase, shapeAttr: int, value: str, defaultValue: bool, /) -> None: ...
    @overload
    @staticmethod
    def set_bool_attribute(shape: ShapeBase, shapeAttr: int, trueValue: str, falseValue: str, value: str, /) -> None: ...
    @staticmethod
    def set_bool_attribute(shape: ShapeBase, shapeAttr: int, value: str, defaultValue: bool | str = ..., value_5: str = ..., /) -> None:
        if value_5 is not ...:
            # Three-value form: trueValue = value, falseValue = defaultValue, value = value_5.
            if value_5 == value:
                shape.set_shape_attr_internal(shapeAttr, True)
            elif value_5 == defaultValue:
                shape.set_shape_attr_internal(shapeAttr, False)
        elif defaultValue is ...:
            # ST_TrueFalse: 't', 'true', '1' are true; 'f', 'false', '0' are false.
            if value in ("t", "true", "1"):
                shape.set_shape_attr_internal(shapeAttr, True)
            elif value in ("f", "false", "0"):
                shape.set_shape_attr_internal(shapeAttr, False)
            else:
                raise InvalidOperationException("Unexpected ST_TrueFalse value.")
        else:
            # Two-value form: parse, and fall back to the default when the value is not a boolean.
            try:
                VmlShapeReaderBase.set_bool_attribute(shape, shapeAttr, value)
            except InvalidOperationException:
                shape.set_shape_attr_internal(shapeAttr, defaultValue)

    @staticmethod
    def set_bool_attribute_force(shape: ShapeBase, shapeAttr: int, value: str) -> None:
        VmlShapeReaderBase.set_bool_attribute(shape, shapeAttr, value, value != "0")

    @overload
    @staticmethod
    def set_emus_attribute(shape: ShapeBase, shapeAttr: int, value: str, /) -> None: ...
    @overload
    @staticmethod
    def set_emus_attribute(shape: ShapeBase, shapeAttr: int, quantity: VmlQuantity, /) -> None: ...
    @staticmethod
    def set_emus_attribute(shape: ShapeBase, shapeAttr: int, value: str | VmlQuantity, /) -> None:
        quantity = VmlQuantity(value) if isinstance(value, str) else value
        if quantity.is_distance:
            shape.set_shape_attr_internal(shapeAttr, quantity.distance_to_emus())

    @overload
    @staticmethod
    def set_fixed_attribute(shape: ShapeBase, shapeAttr: int, value: str, /) -> None: ...
    @overload
    @staticmethod
    def set_fixed_attribute(shape: ShapeBase, shapeAttr: int, quantity: VmlQuantity, /) -> None: ...
    @staticmethod
    def set_fixed_attribute(shape: ShapeBase, shapeAttr: int, value: str | VmlQuantity, /) -> None:
        quantity = VmlQuantity(value) if isinstance(value, str) else value
        if quantity.is_fixed:
            shape.set_shape_attr_internal(shapeAttr, quantity.to_fixed())

    @staticmethod
    def set_fixed_degrees_attribute(shape: ShapeBase, shapeAttr: int, quantity: VmlQuantity) -> None:
        if quantity.is_degrees:
            shape.set_shape_attr_internal(shapeAttr, quantity.degrees_to_fixed())

    @staticmethod
    def set_int_attribute(shape: ShapeBase, shapeAttr: int, value: str) -> None:
        if stringutil.has_chars(value):
            shape.set_shape_attr_internal(shapeAttr, formatterpal.parse_int(value))

    @staticmethod
    def set_percent_attribute(shape: ShapeBase, shapeAttr: int, value: str) -> None:
        quantity = VmlQuantity(value)

        if quantity.is_percent:
            shape.set_shape_attr_internal(shapeAttr, quantity.percent_to_int())

    @overload
    @staticmethod
    def vml_to_quantity_array(value: str, /) -> list[VmlQuantity]: ...
    @overload
    @staticmethod
    def vml_to_quantity_array(value: str, defaultUnits: str, /) -> list[VmlQuantity]: ...
    @staticmethod
    def vml_to_quantity_array(value: str, defaultUnits: str = ..., /) -> list[VmlQuantity]:
        units = "" if defaultUnits is ... else defaultUnits
        strings = value.split(",")
        return [VmlQuantity(s, units) for s in strings]