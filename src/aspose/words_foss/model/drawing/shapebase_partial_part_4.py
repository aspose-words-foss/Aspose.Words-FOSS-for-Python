from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.base import uriutil
    from aspose.words_foss.model.drawing.core.connectortype import ConnectorType
    from aspose.words_foss.model.drawing.fliporientation import FlipOrientation
    from aspose.words_foss.model.drawing.ole.core.iembeddedobject import IEmbeddedObject
    from aspose.words_foss.model.drawing.wraptype import WrapType
else:
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    uriutil = _lazy_import(globals(), 'uriutil', 'aspose.foundation.base', 'uriutil')
    ConnectorType = _lazy_import(globals(), 'ConnectorType', 'aspose.words_foss.model.drawing.core.connectortype', 'ConnectorType')
    WrapType = _lazy_import(globals(), 'WrapType', 'aspose.words_foss.model.drawing.wraptype', 'WrapType')


class ShapeBase_partial_part_4:
    @property
    def connector_type(self) -> ConnectorType:
        return ConnectorType(self.fetch_shape_attr_internal(shapeattr.ConnectorType))

    @connector_type.setter
    def connector_type(self, value: ConnectorType) -> None:
        self.set_shape_attr_internal(shapeattr.ConnectorType, value)

    @property
    def embedded_object(self) -> IEmbeddedObject:
        return self.fetch_shape_attr_internal(shapeattr.OleObject)

    def fetch_shape_attr(self, key: int) -> object:
        value = self.get_direct_shape_attr_internal(key)
        return value if value is not None else self.fetch_inherited_shape_attr_internal(key)

    @property
    def flip_orientation(self) -> FlipOrientation:
        return self.graphic_data.flip_orientation

    @flip_orientation.setter
    def flip_orientation(self, value: FlipOrientation) -> None:
        self.graphic_data.flip_orientation = value

    def get_direct_shape_attr_internal(self, key: int) -> object:
        return self.get_direct_shape_attr(key)

    @property
    def h_ref(self) -> str:
        return self.fetch_shape_attr_internal(shapeattr.HyperlinkAddress)

    @h_ref.setter
    def h_ref(self, value: str) -> None:
        argumentutil.check_not_null(value, "value")
        self.graphic_data.set_h_ref(value)

    @property
    def has_hyperlink(self) -> bool:
        return stringutil.has_chars(self.h_ref)

    @property
    def hyperlink_address(self) -> str:
        return uriutil.get_address(self.h_ref)

    @property
    def hyperlink_sub_address(self) -> str:
        return uriutil.get_sub_address(self.h_ref)

    @property
    def ink_annotation(self) -> bool:
        return self.fetch_shape_attr_internal(shapeattr.InkAnnotation)

    @property
    def ink_data(self) -> list[int]:
        return self.get_direct_shape_attr_internal(shapeattr.InkData)

    @property
    def is_connector(self) -> bool:
        return self.connector_type != ConnectorType.None_

    @property
    def is_decorative(self) -> bool:
        return self.graphic_data.decorative

    @is_decorative.setter
    def is_decorative(self, value: bool) -> None:
        self.graphic_data.decorative = value

    @property
    def is_effect_extent_empty(self) -> bool:
        return (
            self.fetch_shape_attr_internal(shapeattr.DmlEffectExtentLeft) == 0
            and self.fetch_shape_attr_internal(shapeattr.DmlEffectExtentRight) == 0
            and self.fetch_shape_attr_internal(shapeattr.DmlEffectExtentTop) == 0
            and self.fetch_shape_attr_internal(shapeattr.DmlEffectExtentBottom) == 0
        )

    @property
    def is_horizontal_rule(self) -> bool:
        return self.graphic_data.is_horizontal_rule

    @property
    def is_hyperlinked_inline(self) -> bool:
        return self.is_inline and self.has_hyperlink and (self.is_image or self.is_ole_object)

    @property
    def is_inline(self) -> bool:
        return self.wrap_type == WrapType.Inline

    @property
    def is_need_dummy_when_inline(self) -> bool:
        return not (
            self.is_image
            or self.is_ole
            or self.is_horizontal_rule
            or self.is_word_art
            or self.is_custom_shape
        )

    @property
    def is_pseudo_inline(self) -> bool:
        return self.is_inline and self.is_need_dummy_when_inline

    @property
    def textbox_next_shape_id(self) -> int:
        return self.fetch_shape_attr_internal(shapeattr.TextboxNextShapeId)

    @textbox_next_shape_id.setter
    def textbox_next_shape_id(self, value: int) -> None:
        self.set_shape_attr_internal(shapeattr.TextboxNextShapeId, value)

    @property
    def txid(self) -> int:
        return self.fetch_shape_attr_internal(shapeattr.TextboxTxid)

    @txid.setter
    def txid(self, value: int) -> None:
        self.set_shape_attr_internal(shapeattr.TextboxTxid, value)

    @property
    def wrap_type(self) -> WrapType:
        return WrapType(self.fetch_shape_attr_internal(shapeattr.WrapType))

    @wrap_type.setter
    def wrap_type(self, value: WrapType) -> None:
        self.set_shape_attr_internal(shapeattr.WrapType, value)

    @property
    def z_order(self) -> int:
        return self.fetch_shape_attr_internal(shapeattr.ZOrder)

    @z_order.setter
    def z_order(self, value: int) -> None:
        self.set_shape_attr_internal(shapeattr.ZOrder, value)

    @property
    def z_order_i_shape(self) -> int:
        return self.z_order

    @z_order_i_shape.setter
    def z_order_i_shape(self, value: int) -> None:
        self.z_order = value