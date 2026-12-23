from __future__ import annotations
from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from aspose.words_foss.model.document.saveformat import SaveFormat
from aspose.words_foss.model.drawing.shape import Shape
from aspose.words_foss.model.drawing.verticalalignment import VerticalAlignment
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import arrayutil
    from aspose.foundation.base import mathutil
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.validation.documentvalidatoractions import DocumentValidatorActions
    from aspose.words_foss.model.document import fileformatutil
    from aspose.words_foss.model.drawing.core.imagedatacore import ImageDataCore
    from aspose.words_foss.model.math.officemathutil import OfficeMathUtil
    from aspose.words_foss.model.saving.ooxmlsaveoptions import OoxmlSaveOptions
    from aspose.words_foss.model.drawing.core.pathpoint import PathPoint
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
    from aspose.words_foss.model.drawing.core.shapepr import ShapePr
    from aspose.words_foss.model.drawing.shapetype import ShapeType
    from aspose.words_foss.model.sections.storytypestack import StoryTypeStack
else:
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    DocumentValidatorActions = _lazy_import(globals(), 'DocumentValidatorActions', 'aspose.words_foss.model.validation.documentvalidatoractions', 'DocumentValidatorActions')
    fileformatutil = _lazy_import(globals(), 'fileformatutil', 'aspose.words_foss.model.document', 'fileformatutil')
    ImageDataCore = _lazy_import(globals(), 'ImageDataCore', 'aspose.words_foss.model.drawing.core.imagedatacore', 'ImageDataCore')
    OfficeMathUtil = _lazy_import(globals(), 'OfficeMathUtil', 'aspose.words_foss.model.math.officemathutil', 'OfficeMathUtil')
    OoxmlSaveOptions = _lazy_import(globals(), 'OoxmlSaveOptions', 'aspose.words_foss.model.saving.ooxmlsaveoptions', 'OoxmlSaveOptions')
    PathPoint = _lazy_import(globals(), 'PathPoint', 'aspose.words_foss.model.drawing.core.pathpoint', 'PathPoint')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    ShapeMarkupLanguage = _lazy_import(globals(), 'ShapeMarkupLanguage', 'aspose.words_foss.model.drawing.shapemarkuplanguage', 'ShapeMarkupLanguage')
    ShapeType = _lazy_import(globals(), 'ShapeType', 'aspose.words_foss.model.drawing.shapetype', 'ShapeType')


class ShapeValidator_partial_part_2:

    def can_covert_to_dml(self, shape: Shape) -> bool:
        save_info = self._ShapeValidator__save_info
        return (
            shape.is_top_level
            and isinstance(save_info.SaveOptions, OoxmlSaveOptions)
            and (save_info.ooxml_compliance != OoxmlComplianceCore.Ecma376)
        )

    @staticmethod
    def fix_text_box_with_image_data(shape: Shape) -> None:
        if (
            (shape.shape_type == ShapeType.TextBox)
            and shape.image_data.has_image_bytes
            and (shape.fill.image_bytes is None)
        ):
            # Such shape is a result of customer's code. To prevent AW from creating output which is incorrect and crashes MSW2016,
            # We must remove image bytes from ImageData, and place them into FillImageBytes.
            shape.replace_vml_image_data_with_fill()

    @staticmethod
    def get_line_vertices(shape: ShapeBase, t: float, l: float, w: float, h: float) -> list[float]:

        vertices = shape.fetch_shape_attr_internal(shapeattr.GeometryVertices)

        # Expected two PathPoint to process.
        if (vertices is None) or (len(vertices) < 2):
            return []

        return [
            (l + w) if (vertices[0].x.value > 0) else l,
            (t + h) if (vertices[0].y.value > 0) else t,
            (l + w) if (vertices[1].x.value > 0) else l,
            (t + h) if (vertices[1].y.value > 0) else t,
        ]

    @staticmethod
    def update_line_vertices(shape: ShapeBase) -> None:

        if shape.shape_type != ShapeType.Line:
            return

        vertices = ShapeValidator_partial_part_2.get_line_vertices(
            shape, 0, 0, shape.coord_size_width, shape.coord_size_height
        )

        if len(vertices) == 0:
            return

        start_point = PathPoint(mathutil.double_to_int(vertices[0]), mathutil.double_to_int(vertices[1]))
        end_point = PathPoint(mathutil.double_to_int(vertices[2]), mathutil.double_to_int(vertices[3]))
        shape.set_shape_attr_internal(shapeattr.GeometryVertices, [start_point, end_point])

    def update_txbx_path_rects(self, shape: ShapeBase) -> None:

        if shape.shape_type != ShapeType.CustomShape:
            return

        rects = shape.fetch_shape_attr_internal(shapeattr.GeometryPathTextBoxRects)
        doc = shape.document if isinstance(shape.document, Document) else None

        if (rects is not None) or (doc is None):
            return

        if fileformatutil.is_xml_based_format(doc._Document__original_load_format) and (not self.is_save_format_xml):
            shape.set_shape_attr_internal(shapeattr.GeometryPathTextBoxRects, shape.text_box_rects)

    @staticmethod
    def validate_color(shapePr: ShapePr, shapeAttr: int) -> None:
        # 'window' color.
        w_color = DrColor.from_argb(239, 17, 0, 0)
        if shapePr.contains(shapeAttr) and (shapePr[shapeAttr] == w_color):
            shapePr.set_attr(shapeAttr, DrColor.White)

    def validate_equation_xml(self, shape: Shape) -> None:
        # Word tries to convert shape with "EquationXML" into office math object, when destination format is DOCX or ODT.
        # Also OOXML version must be greater then "Ecma" for DOCX, otherwise the Word does not convert shapes
        # to math objects. Looks like Word does not take in attention compatibility options, while deciding to convert
        # shape to math object.
        save_info = self._ShapeValidator__save_info
        if (
            (save_info.is_docx_format and (save_info.ooxml_compliance > OoxmlComplianceCore.Ecma376))
            or (save_info.save_format == SaveFormat.Odt)
            or (save_info.save_format == SaveFormat.Ott)
        ):
            OfficeMathUtil.convert_shape_to_office_math(shape, self.warning_callback)
            return

        equation_xml_val = OfficeMathUtil.retrieve_equation_xml(shape)

        # There is some restrictions for "EquationXML", when output document in the DOC format.
        if (not save_info.is_doc_format) or (equation_xml_val is None) or (len(equation_xml_val) == 0):
            return

        # "EquationXML" has to be terminated with "0x00" byte, while saving to DOC format.
        # Otherwise Word raises errors while re-saving produced document to DOCX (see TestJira16540DocIssue).
        if equation_xml_val[len(equation_xml_val) - 1] != 0x00:
            shape.shape_pr[shapeattr.EquationXML] = arrayutil.resize_array(
                equation_xml_val, len(equation_xml_val) + 1
            )

    def validate_image_bytes(self, shape: ShapeBase) -> None:
        if shape.node_type == NodeType.Shape:
            image_shape = shape

            for key in (shapeattr.FillImageBytes, shapeattr.LineImageBytes):
                image_bytes = shape.get_direct_shape_attr_internal(key)
                if image_bytes is not None:
                    shape.set_shape_attr_internal(key, ImageDataCore.get_image_bytes(image_bytes))

            if image_shape.has_image_bytes:
                image_bytes = ImageDataCore.get_image_bytes(image_shape.image_data.image_bytes)
                image_shape.image_data.image_bytes = image_bytes

                # WORDSNET-12169 Create new picture fill using ImageData.ImageBytes if shape with specified type
                # is supposed to be filled with image. Use this mechanism only upon rendering.
                if self.is_save_action(DocumentValidatorActions.PrepareShapesForRendering):
                    # Although MS Word has a special shape type for images, it appears that in MS Word documents any single
                    # shape can have an image, but some of them is supposed to be filled with image.
                    if image_shape.can_have_fill_image and (image_shape.shape_type != ShapeType.Rectangle):
                        image_shape.replace_vml_image_data_with_fill()

    def validate_vertical_alignment(self, shape: ShapeBase) -> None:
        if (shape.markup_language == ShapeMarkupLanguage.Dml) or (not shape.is_top_level):
            return

        # Take in attention fixed formats to obtain valid output for WORDSNET-17541 issue.
        if (not self.is_save_format_xml) and (
            not self.is_save_action(DocumentValidatorActions.PrepareShapesForRendering)
        ):
            return

        # WORDSNET-17541 Word resets top position of the shape when it has "top" value of the relative vertical alignment.
        vert_alignment = shape.fetch_shape_attr_internal(shapeattr.VerticalAlignment)
        if (VerticalAlignment.Top == vert_alignment) and (not mathutil.is_zero(shape.top)):
            shape.set_shape_attr_internal(shapeattr.Top, 0.0)

    def visit_shape_core(self, shape: ShapeBase, storyTypeStack: StoryTypeStack) -> None:
        shape.update_size_and_position_from_relative()

        # WORDSNET-5000 Do not shrink custom shape.
        # WORDSNET-9471 Do not shrink group shape.
        if (shape.shape_type != ShapeType.CustomShape) and (shape.node_type != NodeType.GroupShape):
            # Resiliency: Shape size is limited in MS Word.
            # DS: Looks like a shape size is limited only for updating and few rare cases on reading "old" formats.
            # Old Word versions may also open and re-save document with huge shape sizes.

            # WORDSNET-19128 In some cases, Word doesn't shrink shape.
            # WORDSNET-24026 The Word does not shrink shape to lower size exclude some cases for "old" formats.
            # Also see related tests: TestDefect2749, TestDefect2749.
            shape.validate_zero_size_shape()

        # This is important, give the shape an identifier that is valid for MS Word.
        self._ShapeValidator__shape_id_generator.visit_shape(shape, storyTypeStack.is_in_header_or_footer)

        self._ShapeValidator__save_info.add_to_z_order_list(shape, storyTypeStack)

        self._ShapeValidator__shape_image_optimizer.remove_image_duplication(shape)

        # Collect OLE objects for writing to DOC and WML.
        if shape.is_ole:
            self.process_ole_shape(shape)

        # Writing a custom shape to RTF without this attribute seems to produce incorrectly drawn shapes.
        # MS Word 2007 export to RTF itself has this problem. This code seems to solve the problem.
        if (shape.shape_type == ShapeType.CustomShape) and (
            shape.shape_pr.get_direct_attr(shapeattr.GeometrySegmentInfo) is None
        ):
            shape.shape_pr.set_attr(shapeattr.GeometrySegmentInfo, [])

        # dmatv: a fix for WORDSNET-7327 by Andrey Noskov was present here.
        # It did not cover all the cases so I updated the logic and moved it to AttributeConverter per WORDSNET-14632

        if self.is_save_action(DocumentValidatorActions.PrepareShapesForRendering):
            self.validate_color(shape.shape_pr, shapeattr.FillColor)
            self.validate_color(shape.shape_pr, shapeattr.LineColor)

        self.validate_image_bytes(shape)

        # WORDSNET-14744 Set value for attribute "GeometryPathTextBoxRects" of the custom shape
        # when document is saved from XML-format to non-XML format. Applies this update only for VML shapes,
        # because MSW can not save the problematic shape which was previously converted to DML.
        self.update_txbx_path_rects(shape)

        self.update_line_vertices(shape)
        self.validate_vertical_alignment(shape)

        self.validate_floating_story(shape, storyTypeStack.current)

        self.validate_text_plain_text_decoration(shape)