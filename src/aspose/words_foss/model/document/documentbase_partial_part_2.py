from __future__ import annotations
from abc import abstractmethod
from typing import TYPE_CHECKING, overload

from dotnet.drawing import Color
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.document import Document
    from aspose.words_foss.model.fonts.documentfontprovider import DocumentFontProvider
    from aspose.words_foss.model.drawing.shape import Shape
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.themes.theme import Theme


def _int_div(dividend: int, divisor: int) -> int:
    # C# integer division truncates toward zero.
    quotient = abs(dividend) // abs(divisor)
    return quotient if (dividend < 0) == (divisor < 0) else -quotient


def _int_mod(dividend: int, divisor: int) -> int:
    # C# % takes the sign of the dividend.
    remainder = abs(dividend) % abs(divisor)
    return -remainder if dividend < 0 else remainder


class DocumentBase_partial_part_2:
    @property
    @abstractmethod
    def font_provider(self) -> 'DocumentFontProvider':
        raise NotImplementedError

    @property
    def background_shape(self) -> 'Shape':
        return self._DocumentBase__background_shape

    @background_shape.setter
    def background_shape(self, value: 'Shape') -> None:
        from aspose.words_foss.model.drawing.shapetype import ShapeType

        if value is not None:
            if value.document is not self:
                raise ArgumentException("The shape was created from a different document.")

            if value.parent_node is not None:
                raise ArgumentException("The shape is a child of another node.")

            if value.shape_type != ShapeType.Rectangle:
                raise ArgumentException(
                    "Only a rectangle shape can be set as a document background."
                )

        self._DocumentBase__background_shape = value
        self._DocumentBase__doc_pr.ViewOptions.display_background_shape = (
            self._DocumentBase__background_shape is not None
        )

    def create_temp_document(self) -> 'Document':
        from aspose.words_foss.model.document.document import Document
        from aspose.words_foss.model.document.documentctormode import DocumentCtorMode

        # Clone source document without children, we will use this document as temporary document,
        # for layout text in shape. Do not create new document here to keep using styles and themes
        # from source one.
        tmp_doc = self.clone(False)
        if not isinstance(tmp_doc, Document):
            tmp_doc = None
        if tmp_doc is None:
            tmp_doc = Document(DocumentCtorMode.BlankDocumentNode)

        tmp_doc.ensure_minimum()

        # Fonts have to be added to RequestedFontsCache.
        tmp_doc.font_provider.requested_fonts_cache = self.font_provider.requested_fonts_cache

        return tmp_doc

    @staticmethod
    def get_nearest_map_id(id: int) -> int:
        from aspose.words_foss.model.document.documentbase import DocumentBase

        map_divider = DocumentBase.MapDivider
        return (
            _int_div(id, map_divider) + (1 if _int_mod(id, map_divider) > 0 else 0)
        ) * map_divider

    def get_next_annotation_id(self) -> int:
        value = self._DocumentBase__next_annotation_id
        self._DocumentBase__next_annotation_id = value + 1
        return value

    @overload
    def get_next_shape_id(self) -> int: ...

    @overload
    def get_next_shape_id(self, shape: 'ShapeBase', /) -> int: ...

    def get_next_shape_id(self, shape: 'ShapeBase' = ..., /) -> int:
        if shape is ...:
            # WORDSNET-14012 Pre-increment have to be used to avoid duplicate shape identifiers.
            self._DocumentBase__next_shape_id += 1
            return self._DocumentBase__next_shape_id
        return self.get_next_shape_id()

    def get_temporary_doc(self, clear: bool) -> 'Document':
        if self._DocumentBase__temporary_doc is None:
            self._DocumentBase__temporary_doc = self.create_temp_document()

        if clear:
            self._DocumentBase__temporary_doc.remove_all_children()
            self._DocumentBase__temporary_doc.ensure_minimum()

        return self._DocumentBase__temporary_doc

    @abstractmethod
    def get_theme_internal(self) -> 'Theme':
        raise NotImplementedError

    @staticmethod
    def have_same_id_map(id1: int, id2: int) -> bool:
        from aspose.words_foss.model.document.documentbase import DocumentBase

        map_divider = DocumentBase.MapDivider
        spidmap1 = _int_div(id1, map_divider)
        spidmap2 = _int_div(id2, map_divider)

        return spidmap1 == spidmap2

    @property
    def image_transparency_flag_cache(self) -> dict[int, bool]:
        if self._image_transparency_flag_cache is None:
            self._image_transparency_flag_cache = {}

        return self._image_transparency_flag_cache

    @property
    def is_test_mode_for_bounding_box(self) -> bool:
        return self._DocumentBase__is_test_mode_for_bounding_box

    @is_test_mode_for_bounding_box.setter
    def is_test_mode_for_bounding_box(self, value: bool) -> None:
        self._DocumentBase__is_test_mode_for_bounding_box = value

    @property
    def is_test_mode_for_word_art(self) -> bool:
        return self._DocumentBase__is_test_mode_for_word_art

    @is_test_mode_for_word_art.setter
    def is_test_mode_for_word_art(self, value: bool) -> None:
        self._DocumentBase__is_test_mode_for_word_art = value

    def map_shape_to_range(self, currentId: int, lnkItemsCount: int) -> int:
        last_chain_id = currentId + lnkItemsCount

        # Textboxes from one linked chain have to be placed in one shape identifier range.
        if not self.have_same_id_map(currentId, last_chain_id):
            currentId = self.get_nearest_map_id(currentId)
            self.set_next_shape_id(currentId)
            currentId = self.get_next_shape_id()

        return currentId

    @property
    def page_color(self) -> Color:
        background = self.background_shape
        return background.fill_color if background is not None else Color.empty

    @page_color.setter
    def page_color(self, value: Color) -> None:
        from aspose.words_foss.model.drawing.shape import Shape
        from aspose.words_foss.model.drawing.shapetype import ShapeType

        # WORDSNET-20068 Color.Empty should remove BackgroundShape.
        if value.is_empty:
            self.background_shape = None
            return

        self.background_shape = Shape(self, ShapeType.Rectangle)
        self.background_shape.fill_color = value

        # WORDSNET-9995 The background shape should not have a visible border.
        self.background_shape.stroke.on = False

    def reset_next_annotation_id(self) -> None:
        self._DocumentBase__next_annotation_id = 0

    def set_background_shape_safe(self, shape: 'Shape') -> None:
        self._DocumentBase__background_shape = shape

    def set_next_shape_id(self, value: int) -> None:
        self._DocumentBase__next_shape_id = value

    def update_annotation_id(self) -> None:
        from aspose.words_foss.model.nodes.nodetype import NodeType

        for comment in self.get_child_nodes(NodeType.Comment, True):
            self._DocumentBase__next_annotation_id = max(
                self._DocumentBase__next_annotation_id, comment.id + 1
            )