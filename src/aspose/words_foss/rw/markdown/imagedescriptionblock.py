from __future__ import annotations
from aspose.words_foss.rw.markdown.referenceblock import ReferenceBlock
from aspose.words_foss.model.drawing.shape import Shape

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.block import Block
    from aspose.words_foss.rw.markdown.blocktype import BlockType
    from aspose.words_foss.rw.markdown.delimiter import Delimiter
    from aspose.words_foss.rw.htmlcommon.htmlresourceloader import HtmlResourceLoader
    from aspose.words_foss.rw.markdown.imagedescriptionopeningdelimiter import ImageDescriptionOpeningDelimiter
    from aspose.words_foss.rw.markdown.linktextblock import LinkTextBlock
    from aspose.words_foss.rw.markdown.markdownblocklevel import MarkdownBlockLevel
    from aspose.words_foss.rw.markdown.reader.markdownreadercontext import MarkdownReaderContext
    from aspose.words_foss.model.drawing.shapetype import ShapeType
    from aspose.words_foss.model.drawing.wraptype import WrapType
    from aspose.words_foss.model.drawing.core import shapeattr
else:
    BlockType = _lazy_import(globals(), 'BlockType', 'aspose.words_foss.rw.markdown.blocktype', 'BlockType')
    HtmlResourceLoader = _lazy_import(globals(), 'HtmlResourceLoader', 'aspose.words_foss.rw.htmlcommon.htmlresourceloader', 'HtmlResourceLoader')
    LinkTextBlock = _lazy_import(globals(), 'LinkTextBlock', 'aspose.words_foss.rw.markdown.linktextblock', 'LinkTextBlock')
    MarkdownBlockLevel = _lazy_import(globals(), 'MarkdownBlockLevel', 'aspose.words_foss.rw.markdown.markdownblocklevel', 'MarkdownBlockLevel')
    ShapeType = _lazy_import(globals(), 'ShapeType', 'aspose.words_foss.model.drawing.shapetype', 'ShapeType')
    WrapType = _lazy_import(globals(), 'WrapType', 'aspose.words_foss.model.drawing.wraptype', 'WrapType')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')


class ImageDescriptionBlock(ReferenceBlock):
    OpeningDelimiter: str = "!["
    ClosingDelimiter: str = "]"

    @property
    def block_level(self) -> MarkdownBlockLevel:
        return MarkdownBlockLevel.Inline

    @staticmethod
    def is_valid(opening: ImageDescriptionOpeningDelimiter, closing: Delimiter) -> bool:

        link_text_opening = opening.link_text_opening
        if link_text_opening is None:
            return False

        return LinkTextBlock.is_valid(link_text_opening, closing)

    @property
    def opening_string_delimiter(self) -> str:
        return "!["

    def try_append(self, block: Block) -> bool:

        self.add(block)
        return True

    def try_parse(self, txtLine: str, start: int) -> bool:
        return False

    @property
    def type_(self) -> BlockType:
        return BlockType.ImageDescription

    def write(self, context: MarkdownReaderContext) -> None:
        # why: an unresolved reference (``![foo *bar*][]``) has no destination: its text is written.
        if self.link_destination_block is None:
            super().write(context)
            return

        # FOSS Storing an SVG image the way OOXML does requires a rasterized PNG fallback,
        # which depends on the removed rendering subsystem. Rather than throw while trying to
        # rasterize on load, skip SVG images entirely so they are not added to the model.
        # Full SVG support for Markdown is left as a later feature.
        if self.link_destination_block.is_svg_data_url:
            return

        doc = context.builder.document
        shape = Shape(doc, ShapeType.Image)
        shape.wrap_type = WrapType.Inline
        shape.set_shape_attr_internal(shapeattr.ShapeDescription, self.text)
        shape.image_data.source_full_name = self.link_destination_block.uri
        if self.link_destination_block.title != "":
            shape.set_shape_attr_internal(shapeattr.ImageTitle, self.link_destination_block.title)
        shape.name = self.definition_label

        # WORDSNET-21685 Update shape size from the actual image bytes.
        callback = doc.resource_loading_callback
        if callback is None:
            from aspose.words_foss_bridge.local_images import LocalImagesOnly
            callback = LocalImagesOnly(doc)
        resource_loader = HtmlResourceLoader(callback, doc.warning_callback)
        resource_loader.update_shape(shape)
        shape.image_data.source_full_name = self.link_destination_block.uri  # why: a picture set drops the address (168)

        context.builder.insert_node(shape)
