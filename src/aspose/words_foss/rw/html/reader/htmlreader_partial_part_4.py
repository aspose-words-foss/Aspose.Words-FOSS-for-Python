"""HtmlReader_partial_part_4: the members of HtmlReader in part 4, as a mixin."""
from __future__ import annotations
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.drawing.shape import Shape
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.model.document import convertutil
    from aspose.words_foss.rw.html.reader import htmlimagesizecalculator
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.drawing import shapesizevalidationhelper
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import imageconstants
    from aspose.foundation.base import mathutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.images import imageutil
    from aspose.foundation.images.imagesizecore import ImageSizeCore
    from aspose.words_foss.model.text.paragraphalignment import ParagraphAlignment
    from aspose.words_foss.model.formatting.paraprexpandflags import ParaPrExpandFlags
    from aspose.words_foss.model.drawing.sized import SizeD
else:
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    convertutil = _lazy_import(globals(), 'convertutil', 'aspose.words_foss.model.document', 'convertutil')
    htmlimagesizecalculator = _lazy_import(globals(), 'htmlimagesizecalculator', 'aspose.words_foss.rw.html.reader', 'htmlimagesizecalculator')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    shapesizevalidationhelper = _lazy_import(globals(), 'shapesizevalidationhelper', 'aspose.words_foss.model.drawing', 'shapesizevalidationhelper')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    imageconstants = _lazy_import(globals(), 'imageconstants', 'aspose.foundation.base', 'imageconstants')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    imageutil = _lazy_import(globals(), 'imageutil', 'aspose.foundation.images', 'imageutil')
    ParagraphAlignment = _lazy_import(globals(), 'ParagraphAlignment', 'aspose.words_foss.model.text.paragraphalignment', 'ParagraphAlignment')
    ParaPrExpandFlags = _lazy_import(globals(), 'ParaPrExpandFlags', 'aspose.words_foss.model.formatting.paraprexpandflags', 'ParaPrExpandFlags')
    SizeD = _lazy_import(globals(), 'SizeD', 'aspose.words_foss.model.drawing.sized', 'SizeD')


class HtmlReader_partial_part_4:
    def apply_paragraph_formatting(self) -> None:
        # Indent paragraphs created from <li> elements and reindent them if an <li> element
        # contains other block-level elements (WORDSNET-11567).
        if self.current_list_reader is not None and not self._HtmlReader__settings.ApplyFormattingAsMsWord:
            self.current_list_reader.indent_current_paragraph_as_list_item_if_needed()

        # Apply CSS formatting.
        self._HtmlReader__style_resolver.to_paragraph_format(self._HtmlReader__builder.current_paragraph)

        # WORDSNET-7347: visually ordered RTL paragraphs are declared as LTR paragraphs in HTML.
        if self._HtmlReader__text_is_in_visual_order:
            alignment = self._HtmlReader__builder.paragraph_format.alignment
            if alignment == ParagraphAlignment.Left:
                self._HtmlReader__builder.paragraph_format.alignment = ParagraphAlignment.Right
            elif alignment == ParagraphAlignment.Right:
                self._HtmlReader__builder.paragraph_format.alignment = ParagraphAlignment.Left
            self._HtmlReader__builder.paragraph_format.bidi = True

        # Collapse direct paragraph formatting with the paragraph style and the document defaults.
        if (not self._HtmlReader__use_document_builder_formatting and
                not self._HtmlReader__settings.ApplyFormattingAsMsWord):
            style_para_pr = self._HtmlReader__builder.paragraph_format.style.get_expanded_para_pr(
                ParaPrExpandFlags.DocumentDefaults)
            direct_para_pr = self._HtmlReader__builder.get_para_pr_copy()
            direct_para_pr.collapse(style_para_pr, paraattr.Istd)
            self._HtmlReader__builder.current_paragraph.para_pr = direct_para_pr

    @staticmethod
    def get_container_size(shape: Shape) -> SizeD:
        parent_paragraph = shape.parent_node
        if isinstance(parent_paragraph, Paragraph):
            parent_cell = parent_paragraph.parent_cell
            if parent_cell is not None:
                paragraph_format = parent_paragraph.paragraph_format
                paragraph_indents = paragraph_format.left_indent + paragraph_format.right_indent

                cell_format = parent_cell.cell_format
                cell_width = cell_format.preferred_width
                if cell_width.is_fixed:
                    return SizeD(cell_width.value - paragraph_indents, convertutilcore.MaxSizePoint)

        return None

    def handle_body(self, isStart: bool) -> None:
        if isStart:
            html_block_started = self._HtmlReader__html_block_reader.start_html_block(
                self._HtmlReader__style_resolver.current_element.element_name,
                self._HtmlReader__style_resolver.element_declarations,
                self._HtmlReader__style_resolver.element_display_type)

            # CSS style of <body> affects the whole document, unless an HTML fragment is inserted
            # into an existing document (WORDSNET-9421).
            if self._HtmlReader__apply_document_wide_formatting:
                self._HtmlReader__style_resolver.to_document(
                    self._HtmlReader__builder.document, self.get_background_image_bytes())
                self.apply_paragraph_formatting()

            self._HtmlReader__html_block_reader.update_current_paragraph(html_block_started)
        else:
            self._HtmlReader__html_block_reader.end_html_block(
                self._HtmlReader__style_resolver.current_element.element_name,
                self._HtmlReader__style_resolver.element_declarations,
                self._HtmlReader__bidi_text_arranger)

    @staticmethod
    def image_size_to_size_d(originalSize: ImageSizeCore) -> SizeD:
        if originalSize is None:
            return None

        return SizeD(
            convertutil.pixel_to_point(originalSize.width, imageconstants.StandardResolution),
            convertutil.pixel_to_point(originalSize.height, imageconstants.StandardResolution))

    def is_last_character_space_or_br(self) -> bool:
        cur_node = self._HtmlReader__builder.current_node
        cur_para = self._HtmlReader__builder.current_paragraph

        last_run = None
        prev_last_node = self._HtmlReader__last_node_in_cur_paragraph
        use_prev_last_node = prev_last_node is not None and cur_para is prev_last_node.parent_node
        start_node = prev_last_node if use_prev_last_node else cur_para.first_child

        last_node = None
        node = start_node
        while node is not cur_node:
            last_node = node
            if node.node_type == NodeType.Run:
                last_run = node
            node = node.next_pre_order(cur_para)

        # WORDSNET-2936: an image in the middle of runs must not have the run after it left-trimmed.
        if last_node is not None and last_node.node_type == NodeType.Shape:
            return False

        self._HtmlReader__last_node_in_cur_paragraph = last_run

        result = False
        if last_run is not None:
            text = last_run.get_text()
            if stringutil.has_chars(text):
                # A character outside the BMP ends in a low surrogate in C#, which is none of these controls.
                last_char = text[len(text) - 1]
                result = (last_char == controlchar.SpaceChar or
                          last_char == controlchar.LineBreakChar or
                          last_char == controlchar.PageBreakChar or
                          last_char == controlchar.ColumnBreakChar)

        return result

    def set_shape_size(self, shape: Shape, imageBytes: list[int], svgImageSize: SizeD) -> None:
        # Case in which there is no picture but there is its size and placeholder.
        if imageBytes is None:
            size = htmlimagesizecalculator.HtmlImageSizeCalculator(
                None, None, self._HtmlReader__style_resolver.element_declarations)
            if size.css_width > 0 or size.css_height > 0:
                shape.set_size_safe(size.css_width, size.css_height)
            return

        original_size_info = imageutil.get_image_size(imageBytes)
        original_size = (svgImageSize if svgImageSize is not None
                         else self.image_size_to_size_d(original_size_info))

        container_size = self.get_container_size(shape)
        if container_size is None:
            container_size = shapesizevalidationhelper.get_container_size(
                shape, shape.get_ancestor(NodeType.Paragraph))

        image_size_calculator = htmlimagesizecalculator.HtmlImageSizeCalculator(
            original_size, container_size, self._HtmlReader__style_resolver.element_declarations)
        parent_display_type = self._HtmlReader__style_resolver.parent_element_display_type()
        image_size = image_size_calculator.calculate(parent_display_type)

        if image_size is not None and image_size_calculator.has_any_css_size_properties():
            shape.set_size_safe(image_size.width, image_size.height)
        # WORDSNET-23606: MS Word always uses the original size of the image when importing an alt-chunk document.
        elif self._HtmlReader__settings.ApplyFormattingAsMsWord:
            if (original_size is not None and original_size_info is not None and
                    (not mathutil.are_equal(original_size.width, shape.width, 1.0) or
                     not mathutil.are_equal(original_size.height, shape.height, 1.0))):
                shape.set_size_safe(original_size_info.width_points, original_size_info.height_points)
        # WORDSNET-9671: images with non-standard resolution are resized to the 96 dpi browser size.
        elif (original_size_info is not None and
              (not mathutil.are_equal(original_size_info.horizontal_resolution,
                                      imageconstants.StandardResolution, 1.0) or
               not mathutil.are_equal(original_size_info.vertical_resolution,
                                      imageconstants.StandardResolution, 1.0))):
            shape.set_size_safe(
                convertutilcore.pixel_to_point(original_size_info.width, imageconstants.StandardResolution),
                convertutilcore.pixel_to_point(original_size_info.height, imageconstants.StandardResolution))