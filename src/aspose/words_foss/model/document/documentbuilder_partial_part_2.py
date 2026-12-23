from __future__ import annotations
from typing import overload

from aspose.words_foss.model.drawing.relativehorizontalposition import RelativeHorizontalPosition
from aspose.words_foss.model.drawing.relativeverticalposition import RelativeVerticalPosition
from aspose.words_foss.model.drawing.shape import Shape
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.model.drawing import exiforientationutils
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.images import imageutil
    from aspose.foundation.images.exiforientation import ExifOrientation
    from aspose.words_foss.model.drawing.charts.chartstyle import ChartStyle
    from aspose.words_foss.model.drawing.charts.charttype import ChartType
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlcnvprgroupshape import DmlCnvPrGroupShape
    from aspose.words_foss.model.drawing.core.dml.dmlgroupshape import DmlGroupShape
    from aspose.words_foss.model.drawing.core.dml.transforms.dmlgrouptransform import DmlGroupTransform
    from aspose.words_foss.model.drawing.core.dml.dmlnodetype import DmlNodeType
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvdrawingproperties import DmlNvDrawingProperties
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvprgroupshape import DmlNvPrGroupShape
    from dotnet.encoding import StringBuilder
    from dotnet.globalization import NumberFormatting
    from aspose.words_foss.model.drawing.fliporientation import FlipOrientation
    from aspose.words_foss.model.drawing.groupshape import GroupShape
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.drawing.wraptype import WrapType
else:
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    exiforientationutils = _lazy_import(globals(), 'exiforientationutils', 'aspose.words_foss.model.drawing', 'exiforientationutils')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    imageutil = _lazy_import(globals(), 'imageutil', 'aspose.foundation.images', 'imageutil')
    ExifOrientation = _lazy_import(globals(), 'ExifOrientation', 'aspose.foundation.images.exiforientation', 'ExifOrientation')
    ChartStyle = _lazy_import(globals(), 'ChartStyle', 'aspose.words_foss.model.drawing.charts.chartstyle', 'ChartStyle')
    DmlCnvPrGroupShape = _lazy_import(globals(), 'DmlCnvPrGroupShape', 'aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlcnvprgroupshape', 'DmlCnvPrGroupShape')
    DmlGroupShape = _lazy_import(globals(), 'DmlGroupShape', 'aspose.words_foss.model.drawing.core.dml.dmlgroupshape', 'DmlGroupShape')
    DmlGroupTransform = _lazy_import(globals(), 'DmlGroupTransform', 'aspose.words_foss.model.drawing.core.dml.transforms.dmlgrouptransform', 'DmlGroupTransform')
    DmlNvDrawingProperties = _lazy_import(globals(), 'DmlNvDrawingProperties', 'aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvdrawingproperties', 'DmlNvDrawingProperties')
    DmlNvPrGroupShape = _lazy_import(globals(), 'DmlNvPrGroupShape', 'aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvprgroupshape', 'DmlNvPrGroupShape')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    NumberFormatting = _lazy_import(globals(), 'NumberFormatting', 'dotnet.globalization', 'NumberFormatting')
    FlipOrientation = _lazy_import(globals(), 'FlipOrientation', 'aspose.words_foss.model.drawing.fliporientation', 'FlipOrientation')
    WrapType = _lazy_import(globals(), 'WrapType', 'aspose.words_foss.model.drawing.wraptype', 'WrapType')


class DocumentBuilder_partial_part_2:
    @staticmethod
    def create_dml_group_shape(group: GroupShape, dmlNodeType: DmlNodeType) -> None:
        dml_group = DmlGroupShape(dmlNodeType)
        group.dml_node = dml_group
        dml_group.name = "Group " + NumberFormatting.int32(group.id, None, None)

        dml_group.non_visual_pr = DmlNvPrGroupShape()
        dml_group.non_visual_pr.c_nv_properties = DmlCnvPrGroupShape()
        dml_group.non_visual_pr.nv_drawing_properties = DmlNvDrawingProperties()

    @overload
    def insert_chart(self, chartType: ChartType, width: float, height: float, /) -> Shape: ...
    @overload
    def insert_chart(self, chartType: ChartType, width: float, height: float, chartStyle: ChartStyle, /) -> Shape: ...
    @overload
    def insert_chart(self, chartType: ChartType, horzPos: RelativeHorizontalPosition, left: float, vertPos: RelativeVerticalPosition, top: float, width: float, height: float, wrapType: WrapType, /) -> Shape: ...
    @overload
    def insert_chart(self, chartType: ChartType, horzPos: RelativeHorizontalPosition, left: float, vertPos: RelativeVerticalPosition, top: float, width: float, height: float, wrapType: WrapType, chartStyle: ChartStyle, /) -> Shape: ...
    def insert_chart(self, chartType: ChartType, width: float | RelativeHorizontalPosition, height: float, chartStyle: ChartStyle | RelativeVerticalPosition = ..., top: float = ..., width_6: float = ..., height_7: float = ..., wrapType: WrapType = ..., chartStyle_9: ChartStyle = ..., /) -> Shape:
        if chartStyle_9 is not ...:
            # InsertChart(chartType, horzPos, left, vertPos, top, width, height, wrapType, chartStyle)
            args = (width, height, chartStyle, top, width_6, height_7, wrapType, chartStyle_9)
        elif width_6 is not ...:
            # InsertChart(chartType, horzPos, left, vertPos, top, width, height, wrapType)
            args = (width, height, chartStyle, top, width_6, height_7, wrapType, ChartStyle.Normal)
        elif chartStyle is not ...:
            # InsertChart(chartType, width, height, chartStyle)
            args = (RelativeHorizontalPosition.Default, 0.0, RelativeVerticalPosition.TextFrameDefault, 0.0, width, height, WrapType.Inline, chartStyle)
        else:
            # InsertChart(chartType, width, height)
            args = (RelativeHorizontalPosition.Default, 0.0, RelativeVerticalPosition.TextFrameDefault, 0.0, width, height, WrapType.Inline, ChartStyle.Normal)
        horz_pos, left, vert_pos, top_pos, chart_width, chart_height, wrap_type, style = args

        from aspose.words_foss.rw.factories import readerfactory

        chart_inserter = readerfactory.create_chart_inserter()
        return chart_inserter.insert_chart(chartType, style, horz_pos, left, vert_pos, top_pos, chart_width, chart_height, wrap_type, self)

    @overload
    def insert_online_video(self, videoUrl: str, width: float, height: float, /) -> Shape: ...
    @overload
    def insert_online_video(self, videoUrl: str, horzPos: RelativeHorizontalPosition, left: float, vertPos: RelativeVerticalPosition, top: float, width: float, height: float, wrapType: WrapType, /) -> Shape: ...
    @overload
    def insert_online_video(self, videoUrl: str, videoEmbedCode: str, thumbnailImageBytes: list[int], width: float, height: float, /) -> Shape: ...
    @overload
    def insert_online_video(self, videoUrl: str, videoEmbedCode: str, thumbnailImageBytes: list[int], horzPos: RelativeHorizontalPosition, left: float, vertPos: RelativeVerticalPosition, top: float, width: float, height: float, wrapType: WrapType, /) -> Shape: ...
    def insert_online_video(self, videoUrl: str, width: float | RelativeHorizontalPosition | str, height: float | list[int], vertPos: RelativeVerticalPosition | float | RelativeHorizontalPosition = ..., top: float = ..., width_6: float | RelativeVerticalPosition = ..., height_7: float = ..., wrapType: WrapType | float = ..., height_9: float = ..., wrapType_10: WrapType = ..., /) -> Shape:
        if isinstance(height, (bytes, bytearray, memoryview)):
            height = list(height)
        from aspose.words_foss.model.document.videoinserter import VideoInserter

        if wrapType_10 is not ...:
            # InsertOnlineVideo(videoUrl, videoEmbedCode, thumbnailImageBytes, horzPos, left, vertPos, top, width, height, wrapType)
            return VideoInserter(self).insert_from_video_embed_code(videoUrl, width, height, vertPos, top, width_6, height_7, wrapType, height_9, wrapType_10)
        if wrapType is not ...:
            # InsertOnlineVideo(videoUrl, horzPos, left, vertPos, top, width, height, wrapType)
            return VideoInserter(self).insert_from_url(videoUrl, width, height, vertPos, top, width_6, height_7, wrapType)
        if vertPos is not ...:
            # InsertOnlineVideo(videoUrl, videoEmbedCode, thumbnailImageBytes, width, height)
            return VideoInserter(self).insert_from_video_embed_code(videoUrl, width, height, RelativeHorizontalPosition.Default, 0.0, RelativeVerticalPosition.TextFrameDefault, 0.0, vertPos, top, WrapType.Inline)
        # InsertOnlineVideo(videoUrl, width, height)
        return VideoInserter(self).insert_from_url(videoUrl, RelativeHorizontalPosition.Default, 0.0, RelativeVerticalPosition.TextFrameDefault, 0.0, width, height, WrapType.Inline)

    @staticmethod
    def strip_control_chars(plaintext: str) -> str:
        sb = StringBuilder()
        for c in plaintext:
            if (c != controlchar.LineBreakChar and
                    c != controlchar.LineFeedChar and
                    c != controlchar.SectionBreakChar and
                    c != controlchar.ParagraphBreakChar and
                    c != controlchar.PageBreakChar):
                sb.append(c)
        return sb.to_string()

    def update_image_orientation(self, shape: Shape, imageBytes: list[int]) -> float:
        exif_orientation = imageutil.get_jpeg_orientation(imageBytes)
        if exif_orientation == ExifOrientation.Horizontal:
            return 0.0

        flip = exiforientationutils.get_flip_orientation(exif_orientation)
        if flip != FlipOrientation.None_:
            shape.flip_orientation = flip

        rotation_ang = exiforientationutils.get_rotation_angle(exif_orientation)
        # Rotation must be updated after the shape size will set (effect extend will be updated to).
        return rotation_ang

    @staticmethod
    def update_transforms(shape: ShapeBase, parentGroup: GroupShape) -> None:
        transform = shape.dml_node.transform

        # If child shape is a shape of another shape group, its bounds are already in EMUs and transform is defined.
        are_bounds_in_emus = (shape.width == transform.width) and (shape.height == transform.height)
        if not are_bounds_in_emus:
            transform.width = convertutilcore.point_to_emu(shape.width)
            transform.height = convertutilcore.point_to_emu(shape.height)

        if parentGroup is not None:
            if are_bounds_in_emus:
                transform.x = shape.left - convertutilcore.point_to_emu(parentGroup.left)
            else:
                transform.x = convertutilcore.point_to_emu(shape.left - parentGroup.left)
            if are_bounds_in_emus:
                transform.y = shape.top - convertutilcore.point_to_emu(parentGroup.top)
            else:
                transform.y = convertutilcore.point_to_emu(shape.top - parentGroup.top)

        if isinstance(transform, DmlGroupTransform):
            transform.child_x = 0.0
            transform.child_y = 0.0
            transform.child_width = transform.width
            transform.child_height = transform.height


from inspect import getattr_static as _static

DocumentBuilder_partial_part_2.insert_chart = _api.keywords(_static(DocumentBuilder_partial_part_2, 'insert_chart'), False, [['chartType', 'width', 'height'], ['chartType', 'width', 'height', 'chartStyle'], ['chartType', 'horzPos', 'left', 'vertPos', 'top', 'width', 'height', 'wrapType'], ['chartType', 'horzPos', 'left', 'vertPos', 'top', 'width', 'height', 'wrapType', 'chartStyle']])
DocumentBuilder_partial_part_2.insert_online_video = _api.keywords(_static(DocumentBuilder_partial_part_2, 'insert_online_video'), False, [['videoUrl', 'width', 'height'], ['videoUrl', 'horzPos', 'left', 'vertPos', 'top', 'width', 'height', 'wrapType'], ['videoUrl', 'videoEmbedCode', 'thumbnailImageBytes', 'width', 'height'], ['videoUrl', 'videoEmbedCode', 'thumbnailImageBytes', 'horzPos', 'left', 'vertPos', 'top', 'width', 'height', 'wrapType']])
