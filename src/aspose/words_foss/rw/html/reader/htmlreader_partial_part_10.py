from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.foundation.base import debug
from aspose.foundation.images.pal.cantcreatebitmapexception import CantCreateBitmapException
from aspose.words_foss.model.drawing.horizontalalignment import HorizontalAlignment
from aspose.words_foss.model.document.loadformat import LoadFormat
from aspose.words_foss.model.drawing.relativehorizontalposition import RelativeHorizontalPosition
from aspose.words_foss.model.drawing.relativeverticalposition import RelativeVerticalPosition
from aspose.words_foss.model.drawing.shape import Shape
from aspose.words_foss.model.drawing.verticalalignment import VerticalAlignment
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.rw.html import htmlconstants
    from aspose.words_foss.rw.htmlcommon import htmlutil
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.model.document import warningstrings
    from aspose.foundation.base import arrayutil
    from aspose.foundation.base import mathutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.base import uriutil
    from aspose.foundation.images import imageutil
    from aspose.words_foss.model.text.linespacingrule import LineSpacingRule
    from aspose.words_foss.model.drawing.shapetype import ShapeType
    from aspose.words_foss.model.document.warningtype import WarningType
    from aspose.words_foss.model.drawing.wraptype import WrapType
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    htmlconstants = _lazy_import(globals(), 'htmlconstants', 'aspose.words_foss.rw.html', 'htmlconstants')
    htmlutil = _lazy_import(globals(), 'htmlutil', 'aspose.words_foss.rw.htmlcommon', 'htmlutil')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    uriutil = _lazy_import(globals(), 'uriutil', 'aspose.foundation.base', 'uriutil')
    imageutil = _lazy_import(globals(), 'imageutil', 'aspose.foundation.images', 'imageutil')
    LineSpacingRule = _lazy_import(globals(), 'LineSpacingRule', 'aspose.words_foss.model.text.linespacingrule', 'LineSpacingRule')
    ShapeType = _lazy_import(globals(), 'ShapeType', 'aspose.words_foss.model.drawing.shapetype', 'ShapeType')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')
    WrapType = _lazy_import(globals(), 'WrapType', 'aspose.words_foss.model.drawing.wraptype', 'WrapType')

if TYPE_CHECKING:
    from aspose.words_foss.rw.html.parser.nodes.htmlelementnode import HtmlElementNode


class HtmlReader_partial_part_10:
    @overload
    def process_image(self, imageUri: str, node: HtmlElementNode, /) -> None: ...
    @overload
    def process_image(self, imageBytes: list[int], imageUri: str, element: HtmlElementNode, /) -> None: ...
    def process_image(self, imageUri: str | list[int], node: HtmlElementNode | str, element: HtmlElementNode = ..., /) -> None:
        if element is ...:
            # ProcessImage(string imageUri, HtmlElementNode node)
            uri = imageUri
            loaded_bytes = self._HtmlReader__resource_loader.load_image(self._HtmlReader__base_uri, uri)
            self.process_image(loaded_bytes, uri, node)
            return

        # ProcessImage(byte[] imageBytes, string imageUri, HtmlElementNode element)
        image_bytes = imageUri
        image_uri = node
        svg_image_size = None
        # WORDSNET-7502 If an image is not inline, it must be put into a new paragraph.
        self._HtmlReader__paragraph_arranger.start_para_if_needed()

        # Apply font formatting. According to CSS rules, text decoration is not applied to images. However, we apply
        # text decoration to images that are inserted into a target document that has text decoration, if the
        # user explicitly asks us to keep it.
        self.apply_font_formatting(self._HtmlReader__use_document_builder_formatting)

        if image_bytes is not None:
            # WORDSNET-18329 The exception CantCreateBitmapException occurs when we try to load a malformed image.
            # Replace such image by the red-cross image.
            try:
                # WORDSNET-27384 EXIF attributes related to image orientation should not be considered for MHTML.
                shape = self._HtmlReader__builder.insert_image(
                    image_bytes,
                    RelativeHorizontalPosition.Column,
                    0.0,
                    RelativeVerticalPosition.Paragraph,
                    0.0,
                    -1.0,
                    -1.0,
                    WrapType.Inline,
                    self._HtmlReader__load_format != LoadFormat.Mhtml)
            except CantCreateBitmapException:
                image_bytes = imageutil.get_no_image_bytes()
                shape = self._HtmlReader__builder.insert_image(image_bytes)

            # FOSS: ImageUtil.IsNotImageBytes(byte[]) was removed; inline equivalent check.
            no_image_bytes_ref = imageutil.get_no_image_bytes()
            if (len(image_bytes) == len(no_image_bytes_ref)
                    and arrayutil.compare_bytes(image_bytes, no_image_bytes_ref, len(image_bytes))):
                self.warn(WarningType.DataLoss, warningstrings.ImageReplacedWithPlaceholder)
        else:
            shape = Shape(self._HtmlReader__builder.document, ShapeType.Image)
            shape.wrap_type = WrapType.Inline
            shape.image_data.source_full_name = uriutil.construct_unescaped_absolute_uri(
                self._HtmlReader__base_uri, image_uri)
            self._HtmlReader__builder.insert_node(shape)

        self.set_shape_size(shape, image_bytes, svg_image_size)

        # Here we should have one of the possibilities:
        # 1. Image created from HtmlResourceLoader
        # 2. Image created from uri directly(for corrupt images)
        # 3. Image with "no-image" picture
        # 4. Image created as linked image


        # WORDSNET-8258 Handle 'alt' attribute.
        alt_text = element.attributes.get_attribute_value("alt", "")
        shape.set_shape_attr_internal(shapeattr.ShapeDescription, alt_text)
        # WORDSNET-5710 While converting html to doc, image properties not available.
        if element.attributes["title"] is not None:
            title_text = element.attributes.get_attribute_value("title", "")
            shape.set_shape_attr_internal(shapeattr.ImageTitle, title_text)

        # WORDSNET-21511 Remove border to prevent double border around an image.
        # Image borders are applied to image borders on VML shapes or to stroke on DML shapes. However, when the shape
        # is inserted, from font properties of the document builder are copied to RunPr of the shape, including borders.
        # As a result, the shape ends up with duplicate border: one from shape properties and another from font properties.
        # Since it is uneasy to not apply font borders or to not copy them to shape's RunPr, we decided to remove already
        # applied font borders from shapes afterwards. This fix doesn't look pretty and we might want to improve it later
        # but the results it produces look close to what is rendered in HTML browsers.
        if shape.run_pr.border.is_visible:
            shape.run_pr.remove(fontattr.Border)

        self._HtmlReader__style_resolver.to_shape(shape)

        # WORDSNET-10097 Shape becomes shifted down after DOCX-HTMl-DOCX round-trip.
        wrap_type_value = self._HtmlReader__style_resolver.element_declarations.get_identifier(
            htmlconstants.ImageWrapType)
        wrap_type_parsed = False
        wrap_type = None
        if wrap_type_value != "":
            wrap_type_parsed, wrap_type = htmlutil.parse_wrap_type(wrap_type_value)
        if wrap_type_parsed:
            shape.wrap_type = wrap_type
            rel_h_pos_value = self._HtmlReader__style_resolver.element_declarations.get_identifier(
                htmlconstants.ImageRelativeHPos)
            rel_h_pos_parsed = False
            rel_h_pos = None
            if rel_h_pos_value != "":
                rel_h_pos_parsed, rel_h_pos = htmlutil.parse_relative_horizontal_position(rel_h_pos_value)
            if rel_h_pos_parsed:
                shape.relative_horizontal_position = rel_h_pos
                # WORDSNET-28986 Since shape alignment has higher priority than its relative position, we need to reset
                # its value to default.
                shape.horizontal_alignment = HorizontalAlignment.Default
            rel_v_pos_value = self._HtmlReader__style_resolver.element_declarations.get_identifier(
                htmlconstants.ImageRelativeVPos)
            rel_v_pos_parsed = False
            rel_v_pos = None
            if rel_v_pos_value != "":
                rel_v_pos_parsed, rel_v_pos = htmlutil.parse_relative_vertical_position(rel_v_pos_value)
            if rel_v_pos_parsed:
                shape.relative_vertical_position = rel_v_pos
                # WORDSNET-28986 Since shape alignment has higher priority than its relative position, we need to reset
                # its value to default.
                shape.vertical_alignment = VerticalAlignment.Default
            top_value = self._HtmlReader__style_resolver.element_declarations.get_length(
                htmlconstants.ImageTopPos)
            if not mathutil.is_min_value(top_value):
                shape.top = top_value
            left_value = self._HtmlReader__style_resolver.element_declarations.get_length(
                htmlconstants.ImageLeftPos)
            if not mathutil.is_min_value(left_value):
                shape.left = left_value

        # WORDSNET-10651 Floating images are not affected by hyperlink fields. To make floating images hyperlinked
        # we must set the href of the shape. To find the hyperlink address, here we check only the parent element
        # of the image. Although it is enough for WORDSNET-10651, a more general solution would check all ancestors.
        if not shape.is_inline:
            parent = element.parent
            if parent is not None and parent.name == "a":
                href = htmlutil.validate_uri(parent.attributes.get_attribute_value("href", ""))
                if stringutil.has_chars(href):
                    shape.h_ref = href

        # WORDSNET-16021 Image inside a table cell is cut if para line spacing equals to zero
        # and spacing rule is Multiple.
        current_paragraph = self._HtmlReader__builder.current_paragraph
        if (current_paragraph.is_in_cell
                and mathutil.is_zero(current_paragraph.paragraph_format.line_spacing)
                and current_paragraph.paragraph_format.line_spacing_rule == LineSpacingRule.Multiple):
            # Change line spacing to 'Single'.
            current_paragraph.paragraph_format.line_spacing = 12.0