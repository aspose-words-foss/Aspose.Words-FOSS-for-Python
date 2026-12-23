from __future__ import annotations
import uuid

from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.drawing.shape import Shape
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.validation.dmltovml import dmlutil
    from aspose.words_foss.model.document import warningstrings
    from aspose.words_foss.model.warnings import warningutil
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.validation.bookmarkvalidator import BookmarkValidator
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.validation.drawingmlidvalidator import DrawingMLIdValidator
    from aspose.words_foss.model.drawing.fliporientation import FlipOrientation
    from aspose.words_foss.model.drawing.groupshape import GroupShape
    from aspose.words_foss.model.settings.mswordversioncore import MsWordVersionCore
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.validation.shapeidgenerator import ShapeIdGenerator
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
    from aspose.words_foss.model.sections.storytypestack import StoryTypeStack
    from aspose.words_foss.model.drawing.textboxanchor import TextBoxAnchor
    from aspose.words_foss.model.document.visitoraction import VisitorAction
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    dmlutil = _lazy_import(globals(), 'dmlutil', 'aspose.words_foss.model.validation.dmltovml', 'dmlutil')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    warningutil = _lazy_import(globals(), 'warningutil', 'aspose.words_foss.model.warnings', 'warningutil')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    DrawingMLIdValidator = _lazy_import(globals(), 'DrawingMLIdValidator', 'aspose.words_foss.model.validation.drawingmlidvalidator', 'DrawingMLIdValidator')
    FlipOrientation = _lazy_import(globals(), 'FlipOrientation', 'aspose.words_foss.model.drawing.fliporientation', 'FlipOrientation')
    MsWordVersionCore = _lazy_import(globals(), 'MsWordVersionCore', 'aspose.words_foss.model.settings.mswordversioncore', 'MsWordVersionCore')
    OoxmlComplianceInfo = _lazy_import(globals(), 'OoxmlComplianceInfo', 'aspose.words_foss.model.document.ooxmlcomplianceinfo', 'OoxmlComplianceInfo')
    ShapeIdGenerator = _lazy_import(globals(), 'ShapeIdGenerator', 'aspose.words_foss.model.validation.shapeidgenerator', 'ShapeIdGenerator')
    ShapeMarkupLanguage = _lazy_import(globals(), 'ShapeMarkupLanguage', 'aspose.words_foss.model.drawing.shapemarkuplanguage', 'ShapeMarkupLanguage')
    TextBoxAnchor = _lazy_import(globals(), 'TextBoxAnchor', 'aspose.words_foss.model.drawing.textboxanchor', 'TextBoxAnchor')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class ShapeValidator_partial_part_3:
    def document_end(self, doc: DocumentBase) -> None:
        self._ShapeValidator__drawing_ml_id_validator.validate()

    def document_start(self, doc: DocumentBase, bookmarkValidator: BookmarkValidator) -> None:
        self._ShapeValidator__bookmark_validator = bookmarkValidator
        self._ShapeValidator__drawing_ml_id_validator = DrawingMLIdValidator()

        self.validate_background_shape(doc)

    @staticmethod
    def is_shape_in_cell(shape: ShapeBase) -> bool:
        if shape.parent_node is not None:
            para = shape.first_non_markup_parent_node
            if isinstance(para, Paragraph) and para.is_in_cell:
                return True

        return False

    @staticmethod
    def update_dml_node_transform(dml: ShapeBase) -> None:
        # Update size of drawingMl only if it has textbox content.
        if not dml.has_textbox or not dml.is_top_level:
            return

        # For top level shapes Width is in points, for child shapes Width is in the parent coordinate system.
        width_emu = convertutilcore.point_to_emu(dml.width)
        height_emu = convertutilcore.point_to_emu(dml.height)

        transform = dml.dml_node.transform

        if not mathutil.is_zero(width_emu):
            transform.width = width_emu

        if not mathutil.is_zero(height_emu):
            transform.height = height_emu

    def validate_background_shape(self, doc: DocumentBase) -> None:
        shape = doc.background_shape
        if shape is None:
            return

        shape.id = 1025  # The background shape has this id in MS Word.
        # It is needed to assign shape for DML fill.
        if shape.markup_language == ShapeMarkupLanguage.Dml and shape.dml_node.fill is not None:
            shape.dml_node.fill.parent = shape

        shape.filled = True
        shape.stroke_weight = 0
        shape.stroked = False
        shape.flip_orientation = FlipOrientation.None_

    def validate_layout_in_cell(self, shape: ShapeBase) -> None:
        save_info = self._ShapeValidator__save_info
        if (save_info.is_docx_format and
                save_info.Document.compatibility_options.msw_version > MsWordVersionCore.Word2010 and
                shape.markup_language == ShapeMarkupLanguage.Dml and
                self.is_shape_in_cell(shape) and
                not shape.is_layout_in_cell):
            self.warn(WarningType.Hint, WarningSource.Validator,
                      warningstrings.InvalidCompatibilityForLayoutInCell)

    def validate_textbox_anchor(self, shape: ShapeBase) -> None:
        if shape.has_textbox and not self.m_has_not_default_box_vertical_anchor:
            cast_shape = shape if isinstance(shape, Shape) else None
            self.m_has_not_default_box_vertical_anchor |= (
                (cast_shape is not None) and
                (cast_shape.text_box.vertical_anchor != TextBoxAnchor.Top))

    def visit_drawing_ml_end(self, drawingML: ShapeBase) -> VisitorAction:
        self._ShapeValidator__bookmark_validator.visit_drawing_ml_end(drawingML)
        return VisitorAction.Continue

    def visit_drawing_ml_start(self, drawingML: ShapeBase, storyTypeStack: StoryTypeStack) -> VisitorAction:
        self._ShapeValidator__bookmark_validator.visit_drawing_ml_start(drawingML)

        self.validate_floating_story(drawingML, storyTypeStack.current)

        # WORDSNET-26420 Validate relative positions.
        self.validate_relative_positions(drawingML)

        # Need to update size and position of drawingML.
        drawingML.update_size_and_position_from_relative()

        # WORDSNET-9493 Make size of DrawingML specified on top level and in Dml node the same.
        self.update_dml_node_transform(drawingML)

        self._ShapeValidator__drawing_ml_id_validator.visit_drawing_ml(drawingML)

        # Validate only top-level drawingMLs.
        if not drawingML.is_top_level:
            return VisitorAction.Continue

        # WORDSNET-23287 Pin the FallBack node to the current document.
        drawingML.update_fall_back_parent()

        # WORDSNET-12320 Mark the document when a DML shape uses wp14 drawing extensions.
        if self._ShapeValidator__save_info.is_ooxml_format and drawingML.has_drawing_extensions:
            OoxmlComplianceInfo.mark_as_has_drawing_extensions(self._ShapeValidator__save_info.Document)

        # FOSS Mirror of master's DmlShapeValidator.ProcessFallback path.
        if drawingML.fallback_shape is not None and self._ShapeValidator__save_info.is_ooxml_format:
            if self._ShapeValidator__save_info.ooxml_compliance == OoxmlComplianceCore.Ecma376:
                dmlutil.replace_dml_with_fall_back(drawingML, self._ShapeValidator__validator)
            else:
                drawingML.fallback_shape.accept(self._ShapeValidator__validator)

        # Return if drawingML was removed from document.
        if drawingML.parent_node is None:
            return VisitorAction.SkipThisNode

        self._ShapeValidator__save_info.add_to_z_order_list(drawingML, storyTypeStack)

        self.validate_layout_in_cell(drawingML)

        return VisitorAction.Continue

    def visit_group_shape_end(self, groupShape: GroupShape) -> VisitorAction:
        if groupShape.markup_language == ShapeMarkupLanguage.Dml:
            return self.visit_drawing_ml_end(groupShape)

        if groupShape.has_non_markup_descendants:
            return VisitorAction.Continue
        else:
            # WORDSNET-3882 Remove empty VML group shapes.
            groupShape.remove()
            return VisitorAction.SkipThisNode

    def visit_group_shape_start(self, groupShape: GroupShape, storyTypeStack: StoryTypeStack) -> VisitorAction:
        # WORDSNET-11960 Do not remove empty Dml group shapes.
        if groupShape.markup_language == ShapeMarkupLanguage.Dml:
            return self.visit_drawing_ml_start(groupShape, storyTypeStack)

        if groupShape.has_non_markup_descendants:
            self.visit_shape_core(groupShape, storyTypeStack)
            return VisitorAction.Continue
        else:
            # WORDSNET-3882 Remove empty VML group shapes.
            groupShape.remove()
            return VisitorAction.SkipThisNode

    def visit_shape_end(self, shape: Shape) -> VisitorAction:
        if shape.markup_language == ShapeMarkupLanguage.Dml:
            return self.visit_drawing_ml_end(shape)
        else:
            return VisitorAction.Continue

    def visit_shape_start(self, shape: Shape, storyTypeStack: StoryTypeStack) -> VisitorAction:
        from aspose.words_foss.model.validation.shapevalidator import ShapeValidator

        if shape.is_ole_control:
            ShapeValidator.update_ole_control_image(shape)

        # WORDSNET-15796 Modify textbox, which was produced by a customer's code.
        ShapeValidator.fix_text_box_with_image_data(shape)

        # WORDSNET-12170 Update signature line image with proper signer name.
        signature_line = shape.signature_line
        if signature_line is not None:
            # GUIDs generated by the code are unique; only user-set ids are checked.
            if self._ShapeValidator__used_signature_line_ids.contains(signature_line.id):
                old_id = signature_line.id
                signature_line.id = str(uuid.uuid4())

                warningutil.warn(
                    self.warning_callback,
                    WarningType.Hint,
                    WarningSource.Shapes,
                    warningstrings.NonUniqueSignatureLineId,
                    "{" + str(old_id).strip("{}").upper() + "}",
                    "{" + str(signature_line.id).strip("{}").upper() + "}")
            else:
                self._ShapeValidator__used_signature_line_ids.add(signature_line.id)

            if not signature_line.is_signed:
                signature_line.update_shape_image()

        ShapeIdGenerator.validate_fluently(shape)

        if shape.markup_language == ShapeMarkupLanguage.Dml:
            return self.visit_drawing_ml_start(shape, storyTypeStack)

        self.validate_equation_xml(shape)

        # WORDSNET-17909 If the shape was converted to office math it was removed from the model.
        if shape.parent_node is None:
            return VisitorAction.SkipThisNode

        ShapeValidator.add_paragraph_if_table_is_last_child(shape)
        self.visit_shape_core(shape, storyTypeStack)
        self.validate_textbox_anchor(shape)

        return VisitorAction.Continue