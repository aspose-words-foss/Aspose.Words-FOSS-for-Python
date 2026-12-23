from __future__ import annotations
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.drawing.relativehorizontalposition import RelativeHorizontalPosition
from aspose.words_foss.model.drawing.relativeverticalposition import RelativeVerticalPosition
from aspose.words_foss.model.document.saveformat import SaveFormat
from aspose.words_foss.model.validation.shapevalidator_partial_part_1 import ShapeValidator_partial_part_1
from aspose.words_foss.model.validation.shapevalidator_partial_part_2 import ShapeValidator_partial_part_2
from aspose.words_foss.model.validation.shapevalidator_partial_part_3 import ShapeValidator_partial_part_3
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.words_foss.model.validation.bookmarkvalidator import BookmarkValidator
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.validation.documentvalidatoractions import DocumentValidatorActions
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from aspose.words_foss.model.validation.drawingmlidvalidator import DrawingMLIdValidator
    from aspose.words_foss.model.document.iwarningcallback import IWarningCallback
    from aspose.words_foss.model.document.saveinfo import SaveInfo
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.validation.shapeidgenerator import ShapeIdGenerator
    from aspose.words_foss.model.validation.shapeimageoptimizer import ShapeImageOptimizer
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
    from aspose.words_foss.model.sections.storytype import StoryType
    from aspose.words_foss.model.document.warninginfo import WarningInfo
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
    from aspose.words_foss.model.drawing.wraptype import WrapType
    from aspose.words_foss.model.document import warningstrings
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')
    ShapeIdGenerator = _lazy_import(globals(), 'ShapeIdGenerator', 'aspose.words_foss.model.validation.shapeidgenerator', 'ShapeIdGenerator')
    ShapeImageOptimizer = _lazy_import(globals(), 'ShapeImageOptimizer', 'aspose.words_foss.model.validation.shapeimageoptimizer', 'ShapeImageOptimizer')
    ShapeMarkupLanguage = _lazy_import(globals(), 'ShapeMarkupLanguage', 'aspose.words_foss.model.drawing.shapemarkuplanguage', 'ShapeMarkupLanguage')
    StoryType = _lazy_import(globals(), 'StoryType', 'aspose.words_foss.model.sections.storytype', 'StoryType')
    WarningInfo = _lazy_import(globals(), 'WarningInfo', 'aspose.words_foss.model.document.warninginfo', 'WarningInfo')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')
    WrapType = _lazy_import(globals(), 'WrapType', 'aspose.words_foss.model.drawing.wraptype', 'WrapType')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')


class ShapeValidator(ShapeValidator_partial_part_1, ShapeValidator_partial_part_2, ShapeValidator_partial_part_3):
    def __init__(self, saveInfo: SaveInfo, saveActions: DocumentValidatorActions, validator: DocumentVisitor) -> None:
        self.__save_info: SaveInfo = saveInfo
        self.__save_actions: DocumentValidatorActions = saveActions
        self.__validator: DocumentVisitor = validator
        self.__bookmark_validator: BookmarkValidator = None
        self.__shape_id_generator: ShapeIdGenerator = ShapeIdGenerator(saveInfo)
        self.__shape_image_optimizer: ShapeImageOptimizer = ShapeImageOptimizer()
        self.__drawing_ml_id_validator: DrawingMLIdValidator = None
        self.__used_signature_line_ids: HashSetGeneric[str] = HashSetGeneric()
        self.__has_not_default_box_vertical_anchor: bool = False

    @staticmethod
    def add_paragraph_if_table_is_last_child(story: CompositeNode) -> None:
        last_node = story.last_non_annotation_child
        if last_node is not None:
            if (last_node.node_type != NodeType.Paragraph) and (last_node.node_type != NodeType.StructuredDocumentTag):
                story.append_child(Paragraph(story.document))

    def finish(self) -> None:
        self.__shape_id_generator.end_document()

        # This should be executed after mShapeIdGenerator finished.
        self.validate_linked_textboxes()

    @staticmethod
    def get_last_composite_children(node: CompositeNode) -> CompositeNode:
        last_composite_child_node = None

        for child_node in node.get_child_nodes(NodeType.Any, False).to_array():
            if child_node.is_composite:
                last_composite_child_node = child_node

        return last_composite_child_node

    def get_next_shape(self, shape: ShapeBase) -> ShapeBase:
        return self.get_shape(shape.textbox_next_shape_id)

    def get_shape(self, shapeId: int) -> ShapeBase:
        return self.__save_info.Shapes[shapeId]

    def is_first_in_chain(self, shape: ShapeBase) -> bool:
        for linked_shape_id in self.__save_info.LinkedShapeIds:
            if self.get_shape(linked_shape_id).textbox_next_shape_id == shape.id:
                return False

        return True

    def is_save_action(self, actions: DocumentValidatorActions) -> bool:
        return (self.__save_actions & actions) == actions

    @property
    def is_save_format_xml(self) -> bool:
        return self.__save_info.is_ooxml_format or (self.__save_info.save_format == SaveFormat.WordML)

    @staticmethod
    def move_nodes(srcNode: CompositeNode, dstNode: CompositeNode) -> None:
        # Lock node collection.
        child_nodes = srcNode.get_child_nodes(NodeType.Any, False).to_array()

        for node in child_nodes:
            if node.is_composite and not dstNode.can_insert(node):
                ShapeValidator.move_nodes(node, dstNode)
                node.remove()
            else:
                # AM. Some nodes can be lost here.
                # Will look how Word moves nodes if such situation is occurred.
                if dstNode.can_insert(node):
                    dstNode.append_child(node)

    def revert(self) -> None:
        # FOSS
        pass

    def validate_floating_story(self, shape: ShapeBase, currentStoryType: StoryType) -> None:
        if shape.wrap_type == WrapType.Inline:
            return

        # Allow or disallow a shape in a particular story.
        if currentStoryType in (StoryType.Textbox, StoryType.Comments, StoryType.Endnotes, StoryType.Footnotes):
            # It looks like only inline pictures, ole objects and word art are allowed in these stories.
            # But I let all shape types, just force them to become inline.
            self.warn(WarningType.Hint, WarningSource.Validator, warningstrings.UnexpectedStoryForShape)

            anchored_to_page = (
                (shape.relative_horizontal_position == RelativeHorizontalPosition.Page) or
                (shape.relative_vertical_position == RelativeVerticalPosition.Page)
            )
            if (shape.markup_language == ShapeMarkupLanguage.Vml) and anchored_to_page:
                # WORDSNET-20143 Move the floating shape to the end of the body if it's anchored to a page.
                doc = shape.document
                paragraph = doc.last_section.body.last_paragraph
                if paragraph is not None:
                    paragraph.append_child(shape)
            else:
                shape.wrap_type = WrapType.Inline
        # Do nothing otherwise.

    def validate_linked_textboxes(self) -> None:
        shape_names: dict[str, ShapeBase] = {}

        for shape_id in self.__save_info.LinkedShapeIds:
            shape = self.get_shape(shape_id)

            # Check that there is no conflicting name in linked textboxes.
            if stringutil.has_chars(shape.name):
                if shape.name in shape_names:
                    # Textboxes must be written linked by ShapeId.
                    self.__save_info.LinkedShapeNameConflict = True
                else:
                    shape_names[shape.name] = shape

            # First textbox in chain must contain paragraph.
            if self.is_first_in_chain(shape):
                if shape.get_child_nodes(NodeType.Any, False).count == 0:
                    shape.append_child_for_load(Paragraph(self.__save_info.Document))

                # AM. Word moves any content of linked textboxes into first textbox but it's not just add content.
                # Instead it moves content into last composite node i.e paragraph in this case. We can be sure that at least
                # one paragraph exists in first textbox after above validation.
                next_shape = self.get_next_shape(shape)
                while next_shape is not None:
                    if next_shape.get_child_nodes(NodeType.Any, False).count > 0:
                        self.move_nodes(next_shape, self.get_last_composite_children(shape))

                    next_shape = self.get_next_shape(next_shape)

        # Check if vertical anchor is lost on saving.
        if self.m_has_not_default_box_vertical_anchor:
            save_format = self.__save_info.save_format
            if save_format in (SaveFormat.Doc, SaveFormat.Dot):
                self.warn(WarningType.DataLoss, WarningSource.Shapes, warningstrings.TextboxVerticalAnchor2007Only)
            elif save_format == SaveFormat.WordML:
                self.warn(WarningType.DataLoss, WarningSource.Shapes, warningstrings.TextboxVerticalAnchorNotSupported)
            # Otherwise textbox vertical alignment will be saved as expected.
            # Currently AW can't save textbox vertical alignment for RTF and ODT formats.

    def validate_relative_positions(self, shape: ShapeBase) -> None:
        section = shape.get_ancestor(NodeType.Section)
        if section is None:
            return

        compatibility_mode = self.__save_info.Document.compatibility_options.custom_compatibility_settings["compatibilityMode"]

        # Word converts relative position 'OutsideMargin' to 'Page' when compatibility is '11' (Word2003).
        # Actually, Word do this for vertical position as well and also converts shape to VML in this case.
        # But it is enough to convert only horizontal position for a while and leave shape as DML.
        if ((compatibility_mode is not None) and (compatibility_mode.value == "11") and
                (shape.relative_horizontal_position == RelativeHorizontalPosition.OutsideMargin)):
            shape.relative_horizontal_position = RelativeHorizontalPosition.Page
            shape.left += convertutilcore.twip_to_point(section.sect_pr.page_width - section.sect_pr.right_margin)

    def warn(self, type: WarningType, source: WarningSource, description: str) -> None:
        if self.warning_callback is not None:
            self.warning_callback.warning(WarningInfo(type, source, description))

    @property
    def warning_callback(self) -> IWarningCallback:
        return self.__save_info.Document.warning_callback

    @property
    def m_has_not_default_box_vertical_anchor(self) -> bool:
        return self.__has_not_default_box_vertical_anchor

    @m_has_not_default_box_vertical_anchor.setter
    def m_has_not_default_box_vertical_anchor(self, value: bool) -> None:
        self.__has_not_default_box_vertical_anchor = value