from __future__ import annotations
from typing import TYPE_CHECKING, overload

from aspose.foundation.collections.generic.sortedintegerlistgeneric import SortedIntegerListGeneric
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.drawing.shapebase import ShapeBase
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.model.document import warningstrings
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import stringutil
    from dotnet.exceptions import ArgumentException
    from aspose.words_foss.model.drawing.layoutflow import LayoutFlow
    from aspose.words_foss.model.drawing.shapecollection import ShapeCollection
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
    from aspose.words_foss.model.drawing.shapetype import ShapeType
    from aspose.words_foss.model.drawing.textboxanchor import TextBoxAnchor
    from aspose.words_foss.model.drawing.textboxwrapmode import TextBoxWrapMode
else:
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ShapeCollection = _lazy_import(globals(), 'ShapeCollection', 'aspose.words_foss.model.drawing.shapecollection', 'ShapeCollection')
    ShapeMarkupLanguage = _lazy_import(globals(), 'ShapeMarkupLanguage', 'aspose.words_foss.model.drawing.shapemarkuplanguage', 'ShapeMarkupLanguage')
    ShapeType = _lazy_import(globals(), 'ShapeType', 'aspose.words_foss.model.drawing.shapetype', 'ShapeType')
    TextBoxAnchor = _lazy_import(globals(), 'TextBoxAnchor', 'aspose.words_foss.model.drawing.textboxanchor', 'TextBoxAnchor')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.shape import Shape


class TextBox:
    def __init__(self, parent: 'Shape') -> None:
        self.__parent: 'Shape' = parent
        self.__previous: 'TextBox' = None
        self.__next: 'TextBox' = None

    def add_link(self, target: 'TextBox') -> None:
        error_message = self.validate_link_target(target)
        if stringutil.has_chars(error_message):
            raise ArgumentException(error_message)

        source_shape = self.__parent
        target_shape = target.parent

        if source_shape.markup_language == ShapeMarkupLanguage.Dml:
            textbox_id = self.__parent.textbox_id
            linked_textbox_id = self.__parent.linked_textbox_id

            if textbox_id > 0:
                # Head of the linked chain.
                target_shape.linked_textbox_id = textbox_id
                target_shape.linked_textbox_seq = 1
            elif linked_textbox_id > 0:
                # Tail of the linked chain.
                target_shape.linked_textbox_id = linked_textbox_id
                target_shape.linked_textbox_seq = self.__parent.linked_textbox_seq + 1
            else:
                # Create a new link.
                textbox_id = self.__parent.document.get_next_dml_text_box_id()
                self.__parent.textbox_id = textbox_id
                target_shape.linked_textbox_id = textbox_id
                target_shape.linked_textbox_seq = 1

            target_shape.remove_all_children()

            source_fallback_textbox = TextBox.get_fall_back_text_box(source_shape)
            target_fallback_textbox = TextBox.get_fall_back_text_box(target_shape)

            if source_fallback_textbox is not None and target_fallback_textbox is not None:
                source_fallback_textbox.next = target_fallback_textbox
        else:
            source_shape.textbox_next_shape_id = target_shape.id

    def break_forward_link(self) -> None:
        if self.__parent.markup_language == ShapeMarkupLanguage.Dml:
            # int key - shape's 0-based index in a chain, value - shape.
            linked_chain = SortedIntegerListGeneric[ShapeBase]()

            textbox_id = self.__parent.textbox_id
            chain_id = textbox_id if textbox_id > 0 else self.__parent.linked_textbox_id

            shapes = ShapeCollection(self.__parent.document)
            for shape in shapes:
                if shape.linked_textbox_id == chain_id or shape.textbox_id == chain_id:
                    index = 0 if shape.textbox_id > 0 else shape.linked_textbox_seq
                    linked_chain.add(index, shape)

            current_index = 0 if self.__parent.textbox_id > 0 else self.__parent.linked_textbox_seq

            if linked_chain.count <= 1:
                return

            # We have a chain, which consists of more than two textboxes. Split it into two parts.
            self.create_new_chain(linked_chain, 0, current_index)
            self.create_new_chain(linked_chain, current_index + 1, linked_chain.count - 1)

            self.__parent.remove_shape_attr_internal(shapeattr.TextboxNextShapeId)

            fall_back = self.__parent.fallback_shape

            if fall_back is not None:
                fall_back.text_box.break_forward_link()
        else:
            self.__parent.remove_shape_attr_internal(shapeattr.TextboxNextShapeId)

    def create_new_chain(self, linkedChain: SortedIntegerListGeneric[ShapeBase], firstIndex: int, lastIndex: int) -> None:
        if firstIndex == lastIndex:
            # Dettach a single shape from the chain.
            shape = linkedChain[firstIndex]
            shape.textbox_id = 0
            shape.linked_textbox_id = 0
            shape.linked_textbox_seq = 0
        else:
            chain_id = self.__parent.document.get_next_dml_text_box_id()

            shape = linkedChain[firstIndex]

            # Create a head for a new chain.
            shape.textbox_id = chain_id
            shape.linked_textbox_id = 0
            shape.linked_textbox_seq = 0

            # Mimic MSW, add an empty paragraph to a newly created head of the chain.
            if not shape.has_child_nodes:
                para = Paragraph(self.__parent.document)
                shape.append_child(para)

            for i in range(1, lastIndex - firstIndex + 1):
                # Create a chain.
                shape = linkedChain[firstIndex + i]
                shape.textbox_id = 0
                shape.linked_textbox_id = chain_id
                shape.linked_textbox_seq = i

    def different_story_types(self, targetShape: ShapeBase, nodeType: NodeType) -> bool:
        source = self.__parent.get_ancestor(nodeType) is not None
        target = targetShape.get_ancestor(nodeType) is not None

        return source != target

    @property
    def fit_shape_to_text(self) -> bool:
        return self.__parent.graphic_data.fit_shape_to_text

    @fit_shape_to_text.setter
    def fit_shape_to_text(self, value: bool) -> None:
        self.__parent.graphic_data.fit_shape_to_text = value

    @staticmethod
    def get_fall_back_text_box(shape: 'Shape') -> 'TextBox':
        return None if shape.fallback_shape is None else shape.fallback_shape.text_box

    @property
    def internal_margin_bottom(self) -> float:
        return self.__parent.graphic_data.internal_margin_bottom

    @internal_margin_bottom.setter
    def internal_margin_bottom(self, value: float) -> None:
        self.__parent.graphic_data.internal_margin_bottom = value

    @property
    def internal_margin_left(self) -> float:
        return self.__parent.graphic_data.internal_margin_left

    @internal_margin_left.setter
    def internal_margin_left(self, value: float) -> None:
        self.__parent.graphic_data.internal_margin_left = value

    @property
    def internal_margin_right(self) -> float:
        return self.__parent.graphic_data.internal_margin_right

    @internal_margin_right.setter
    def internal_margin_right(self, value: float) -> None:
        self.__parent.graphic_data.internal_margin_right = value

    @property
    def internal_margin_top(self) -> float:
        return self.__parent.graphic_data.internal_margin_top

    @internal_margin_top.setter
    def internal_margin_top(self, value: float) -> None:
        self.__parent.graphic_data.internal_margin_top = value

    @overload
    @staticmethod
    def is_next(source: 'TextBox', target: 'TextBox', /) -> bool: ...
    @overload
    @staticmethod
    def is_next(sourceShape: 'Shape', targetShape: 'Shape', /) -> bool: ...
    @staticmethod
    def is_next(source: 'TextBox | Shape', target: 'TextBox | Shape', /) -> bool:
        if isinstance(source, TextBox) or isinstance(target, TextBox):
            # The textbox overload: a missing textbox is never next to another.
            if argumentutil.one_is_null(source, target):
                return False
            return TextBox.is_next(source.parent, target.parent)

        source_shape = source
        target_shape = target

        if source_shape.markup_language != target_shape.markup_language:
            return False

        # Make sure, that both shapes are still in the document.
        if source_shape.document is not None and source_shape.document is not target_shape.document:
            return False

        if source_shape.markup_language == ShapeMarkupLanguage.Dml:
            textbox_id = source_shape.textbox_id
            linked_textbox_id = source_shape.linked_textbox_id

            if textbox_id > 0 or linked_textbox_id > 0:
                chain_id = textbox_id if textbox_id > 0 else linked_textbox_id
                seq = 1 if textbox_id > 0 else source_shape.linked_textbox_seq + 1

                return target_shape.linked_textbox_id == chain_id and target_shape.linked_textbox_seq == seq

            return False
        else:
            return source_shape.textbox_next_shape_id == target_shape.id

    def is_valid_link_target(self, target: 'TextBox') -> bool:
        return not self.validate_link_target(target)

    @property
    def layout_flow(self) -> LayoutFlow:
        return self.__parent.graphic_data.layout_flow

    @layout_flow.setter
    def layout_flow(self, value: LayoutFlow) -> None:
        self.__parent.graphic_data.layout_flow = value

    @property
    def next(self) -> 'TextBox':
        # Check cached value is valid (shape can be removed, for example).
        if not TextBox.is_next(self, self.__next):
            # We don't hold Shape reference in DOM and have to iterate all shape to find next in chain.
            self.__next = None
            shapes = ShapeCollection(self.__parent.document)

            for shape in shapes:
                if TextBox.is_next(self.__parent, shape):
                    self.__next = shape.text_box
                    break

        return self.__next

    @next.setter
    def next(self, value: 'TextBox') -> None:
        if value is None:
            self.break_forward_link()
        else:
            self.add_link(value)

    @property
    def no_text_rotation(self) -> bool:
        return self.__parent.graphic_data.text_box_no_text_rotation

    @no_text_rotation.setter
    def no_text_rotation(self, value: bool) -> None:
        self.__parent.graphic_data.text_box_no_text_rotation = value

    @property
    def parent(self) -> 'Shape':
        return self.__parent

    @property
    def previous(self) -> 'TextBox':
        # Check cached value is valid (shape can be removed, for example).
        if not TextBox.is_next(self.__previous, self):
            # We don't hold Shape reference in DOM and have to iterate all shape to find next in chain.
            self.__previous = None
            shapes = ShapeCollection(self.__parent.document)

            for shape in shapes:
                if TextBox.is_next(shape, self.__parent):
                    self.__previous = shape.text_box
                    break

        return self.__previous

    @staticmethod
    def shape_can_store_text(shape: ShapeBase) -> bool:
        return shape.shape_type == ShapeType.TextBox or shape.has_child_nodes

    @property
    def text_box_anchor(self) -> TextBoxAnchor:
        return self.__parent.graphic_data.text_box_anchor

    @text_box_anchor.setter
    def text_box_anchor(self, value: TextBoxAnchor) -> None:
        self.__parent.graphic_data.text_box_anchor = value

    @property
    def text_box_wrap_mode(self) -> TextBoxWrapMode:
        return self.__parent.graphic_data.text_box_wrap_mode

    @text_box_wrap_mode.setter
    def text_box_wrap_mode(self, value: TextBoxWrapMode) -> None:
        self.__parent.graphic_data.text_box_wrap_mode = value

    def validate_link_target(self, target: 'TextBox') -> str:
        source_shape = self.__parent
        target_shape = target.parent

        # Check for the target textbox.
        if self.__parent is None or target.parent is None:
            return warningstrings.LinkTextboxInvalidTarget

        # Check for the target textbox.
        if self.__parent.id == target_shape.id:
            return warningstrings.LinkTextboxInvalidTarget

        # Check for the document.
        if source_shape.document is None or source_shape.document is not target_shape.document:
            return warningstrings.LinkTextboxSameDocument

        # Linked shapes must be able to store text.
        if not TextBox.shape_can_store_text(source_shape):
            return warningstrings.LinkTextboxBothShapesText

        if not TextBox.shape_can_store_text(target_shape):
            return warningstrings.LinkTextboxBothShapesText

        # Target textbox must be empty. The case with a single empty paragraph is good enough for linking.
        target_text = target_shape.get_text()
        if target_text != "" and target_text != "\r":
            return warningstrings.LinkTextboxEmptyTarget

        # Source and target must be one type DML/VML.
        if source_shape.markup_language != target_shape.markup_language:
            return warningstrings.LinkTextboxSameMarkup

        # Verify if textbox already has a link.
        if self.next is not None:
            return warningstrings.LinkTextboxHasLink

        # Verify if target textbox is linked.
        if target.previous is not None:
            return warningstrings.LinkTextboxTargetIsLinked

        # Verify if textboxes are from different story types.
        if self.different_story_types(target_shape, NodeType.Body) or self.different_story_types(target_shape, NodeType.HeaderFooter):
            return warningstrings.LinkTextboxDifferentStoryTypes

        # Get fallback ValidateLinkTarget.
        if self.__parent.markup_language == ShapeMarkupLanguage.Dml:
            source_fallback_textbox = TextBox.get_fall_back_text_box(source_shape)
            target_fallback_textbox = TextBox.get_fall_back_text_box(target_shape)

            if source_fallback_textbox is not None and target_fallback_textbox is not None:
                return source_fallback_textbox.validate_link_target(target_fallback_textbox)

        return ""

    @property
    def vertical_anchor(self) -> TextBoxAnchor:
        return self.text_box_anchor

    @vertical_anchor.setter
    def vertical_anchor(self, value: TextBoxAnchor) -> None:
        if value in (TextBoxAnchor.Top, TextBoxAnchor.Middle, TextBoxAnchor.Bottom):
            self.text_box_anchor = value
        else:
            self.text_box_anchor = TextBoxAnchor.Top