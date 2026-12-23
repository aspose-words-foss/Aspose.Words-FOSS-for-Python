from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.dmlshapebase import DmlShapeBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.crypto import hashutil
    from aspose.foundation.images import imageutil
    from aspose.words_foss.model.drawing.core.dml.fills.dmlblipfill import DmlBlipFill
    from aspose.words_foss.model.drawing.core.dml.dmlhlink import DmlHlink
    from aspose.words_foss.model.drawing.core.dml.dmlnode import DmlNode
    from aspose.words_foss.model.drawing.core.dml.dmlnodetype import DmlNodeType
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvdrawingproperties import DmlNvDrawingProperties
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvprpicture import DmlNvPrPicture
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    hashutil = _lazy_import(globals(), 'hashutil', 'aspose.foundation.crypto', 'hashutil')
    imageutil = _lazy_import(globals(), 'imageutil', 'aspose.foundation.images', 'imageutil')
    DmlHlink = _lazy_import(globals(), 'DmlHlink', 'aspose.words_foss.model.drawing.core.dml.dmlhlink', 'DmlHlink')
    DmlNodeType = _lazy_import(globals(), 'DmlNodeType', 'aspose.words_foss.model.drawing.core.dml.dmlnodetype', 'DmlNodeType')
    DmlNvDrawingProperties = _lazy_import(globals(), 'DmlNvDrawingProperties', 'aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvdrawingproperties', 'DmlNvDrawingProperties')
    DmlNvPrPicture = _lazy_import(globals(), 'DmlNvPrPicture', 'aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvprpicture', 'DmlNvPrPicture')


class DmlPicture(DmlShapeBase):
    def __init__(self) -> None:
        super().__init__()
        self.__blip_fill: DmlBlipFill = None

    @property
    def blip_fill(self) -> DmlBlipFill:
        return self.__blip_fill

    @blip_fill.setter
    def blip_fill(self, value: DmlBlipFill) -> None:
        self.__blip_fill = value

    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener) -> DmlNode:
        lhs = super().clone(isCloneChildren, cloningListener)
        if self.__blip_fill is not None:
            lhs.__blip_fill = self.__blip_fill.clone()
        return lhs

    @property
    def dml_node_type(self) -> DmlNodeType:
        return DmlNodeType.Picture

    @property
    def has_transparency(self) -> bool:
        return super().has_transparency or self.picture_has_alpha_channel()

    def picture_has_alpha_channel(self) -> bool:
        # Check whether image has alpha channel.
        image_bytes = self.blip_fill.image_bytes
        if image_bytes is not None:
            # Since picture might be changed upon document processing
            # it is required to get transparency for image that is in blip now.
            # It is expensive to get HasAlphaChannel every time the property is requested,
            # so calculate the current image hash and cache HasAlphaChannel value for it in the collection.
            picture_hash = hashutil.get_sha_512_hash(image_bytes).get_hash_code()

            document = self.dml.document
            transparency_flag_cache = (
                document.image_transparency_flag_cache if document is not None else None
            )

            if transparency_flag_cache is not None and picture_hash in transparency_flag_cache:
                return transparency_flag_cache[picture_hash]

            try:
                has_alpha_channel = imageutil.has_alpha_channel(image_bytes)
            except Exception:
                # There might be invalid image data, consider such images as not transparent.
                has_alpha_channel = False

            if transparency_flag_cache is not None:
                transparency_flag_cache[picture_hash] = has_alpha_channel

            return has_alpha_channel

        return False

    def set_h_ref(self, href: str) -> None:
        super().set_h_ref(href)

        if not stringutil.has_chars(href) and (
            self.non_visual_pr is None
            or self.non_visual_pr.nv_drawing_properties is None
            or self.non_visual_pr.nv_drawing_properties.hlink_click is None
        ):
            return

        self.non_visual_pr = (
            DmlNvPrPicture() if self.non_visual_pr is None else self.non_visual_pr
        )
        nv_drawing_pr = self.non_visual_pr.nv_drawing_properties

        nv_drawing_pr = (
            DmlNvDrawingProperties(self._shape.id, "")
            if nv_drawing_pr is None
            else nv_drawing_pr
        )
        nv_drawing_pr.hlink_click = (
            DmlHlink() if nv_drawing_pr.hlink_click is None else nv_drawing_pr.hlink_click
        )

        # WORDSNET-21498 Update non-visual drawing properties while changing picture hyperlink.
        nv_drawing_pr.hlink_click.id = href
        self.non_visual_pr.nv_drawing_properties = nv_drawing_pr