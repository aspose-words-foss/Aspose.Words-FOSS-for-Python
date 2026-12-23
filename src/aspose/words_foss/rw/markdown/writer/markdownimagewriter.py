from __future__ import annotations

from typing import overload

from aspose.foundation.base import debug
from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.saving.iimagesavingcallback import IImageSavingCallback
from aspose.words_foss.model.saving.markdownsaveoptions import MarkdownSaveOptions
from aspose.words_foss.model.drawing.shape import Shape
from aspose.words_foss.model.warnings.warningutil import warn
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import uriutil
    from dotnet.encoding import streams
    from aspose.words_foss.model.drawing.core.imagedatautil import open_stream_unsafe
    from aspose.words_foss.rw.markdown.imagedescriptionblock import ImageDescriptionBlock
    from aspose.words_foss.rw.markuplanguage.writer.imageresourcewriter import ImageResourceWriter
    from aspose.words_foss.model.saving.imagesavingargs import ImageSavingArgs
    from aspose.words_foss.model.saving.iresourcesavingcallback import IResourceSavingCallback
    from aspose.words_foss.rw.markdown.linkdestinationblock import LinkDestinationBlock
    from aspose.words_foss.rw.markdown.writer.markdownlinkdefinitionwriter import MarkdownLinkDefinitionWriter
    from aspose.words_foss.model.saving.markdownlinkexportmode import MarkdownLinkExportMode
    from aspose.words_foss.rw.markdown.markdownutil import replace_with_hex_ref
    from aspose.words_foss.rw.markuplanguage.writer.markuplanguageshapewriter import is_shape_renderable
    from aspose.words_foss.model.saving.resourcesavingargs import ResourceSavingArgs
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    uriutil = _lazy_import(globals(), 'uriutil', 'aspose.foundation.base', 'uriutil')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    open_stream_unsafe = _lazy_import(globals(), 'open_stream_unsafe', 'aspose.words_foss.model.drawing.core.imagedatautil', 'open_stream_unsafe')
    ImageDescriptionBlock = _lazy_import(globals(), 'ImageDescriptionBlock', 'aspose.words_foss.rw.markdown.imagedescriptionblock', 'ImageDescriptionBlock')
    ImageResourceWriter = _lazy_import(globals(), 'ImageResourceWriter', 'aspose.words_foss.rw.markuplanguage.writer.imageresourcewriter', 'ImageResourceWriter')
    LinkDestinationBlock = _lazy_import(globals(), 'LinkDestinationBlock', 'aspose.words_foss.rw.markdown.linkdestinationblock', 'LinkDestinationBlock')
    MarkdownLinkExportMode = _lazy_import(globals(), 'MarkdownLinkExportMode', 'aspose.words_foss.model.saving.markdownlinkexportmode', 'MarkdownLinkExportMode')
    replace_with_hex_ref = _lazy_import(globals(), 'replace_with_hex_ref', 'aspose.words_foss.rw.markdown.markdownutil', 'replace_with_hex_ref')
    is_shape_renderable = _lazy_import(globals(), 'is_shape_renderable', 'aspose.words_foss.rw.markuplanguage.writer.markuplanguageshapewriter', 'is_shape_renderable')
    ResourceSavingArgs = _lazy_import(globals(), 'ResourceSavingArgs', 'aspose.words_foss.model.saving.resourcesavingargs', 'ResourceSavingArgs')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class MarkdownImageWriter:
    def __init__(self, fileName: str, saveOptions: MarkdownSaveOptions, linkDefinitionWriter: MarkdownLinkDefinitionWriter) -> None:
        self.__shape: ShapeBase | None = None
        self.__shape_destination: str | None = None
        self.__save_options: MarkdownSaveOptions = saveOptions
        self.__link_definition_writer: MarkdownLinkDefinitionWriter = linkDefinitionWriter

        self.__image_saving_callback: IImageSavingCallback = (
            MarkdownImageWriter.SavingCallbackProxy(
                self.__save_options.resource_saving_callback,
                self.__save_options.image_saving_callback)
            if self.__save_options.resource_saving_callback is not None
            else self.__save_options.image_saving_callback)

        image_resource_writer = ImageResourceWriter(
            fileName,
            None,
            self.__save_options.images_folder,
            self.__save_options.images_folder_alias,
            "",
            False,
            self.__image_saving_callback)

        # FOSS

    @staticmethod
    def is_image_accessible(shape: Shape) -> bool:
        if shape.image_data is None:
            return False

        if not shape.image_data.is_link_only:
            return True

        doc = shape.document
        if isinstance(doc, Document):
            try:
                with open_stream_unsafe(shape.image_data.source_full_name, doc) as stream:
                    return streams.length(stream) != 0
            except Exception:
                # Mute exception
                pass

        return False

    @overload
    def on_shape(self, shapeBase: ShapeBase, /) -> bool: ...
    @overload
    def on_shape(self, shape: Shape, /) -> bool: ...
    def on_shape(self, shapeBase: ShapeBase | Shape, /) -> bool:
        if isinstance(shapeBase, Shape):
            shape = shapeBase

            if not is_shape_renderable(shape):
                return False

            # WORDSNET-22787 We don't want to get NoImage as an output, just leave inaccessible SourceFullName unchanged.
            if shape.document.resource_loading_callback is None and not MarkdownImageWriter.is_image_accessible(shape):
                self.__shape = shape

                warn(
                    shape.document.warning_callback,
                    WarningType.DataLossCategory,
                    WarningSource.Image,
                    f"The image is not available: {shape.image_data.source_full_name}.")

                self.__shape_destination = shape.image_data.source_full_name
                self.__link_definition_writer.on_shape(self.__shape, self.__shape_destination)

                return True

            # Falls through to the ShapeBase overload: OnShape((ShapeBase)shape)
            shapeBase = shape


        if not is_shape_renderable(shapeBase):
            return False

        self.__shape = shapeBase

        # FOSS
        return False

    @property
    def text(self) -> str:
        reference_label = self.__link_definition_writer.get_reference_string(self.__shape, self.__shape_destination)
        image_title = self.title
        title_text = f' "{image_title}"' if image_title else ""

        # Local and remote paths including ImageFolder shall be correct URI paths.
        uri = (self.__shape_destination
               if self.__save_options.export_images_as_base_64
               else uriutil.href_to_uri(self.__shape_destination))

        # Exported as Inline if the corresponding option is set or if the reference link could not have been resolved.
        is_export_as_inline = (
            self.__save_options.link_export_mode == MarkdownLinkExportMode.Inline
            or not self.__link_definition_writer.has_collapsed_link_definition(self.__shape_destination, self.title)
        )

        # WORDSNET-28748 Replace some characters with their hexadecimal references in Alt text.
        alt_text = replace_with_hex_ref(self.__shape.alternative_text, "\r\n")

        result_text = (f"{ImageDescriptionBlock.OpeningDelimiter}{alt_text}{ImageDescriptionBlock.ClosingDelimiter}"
                       f"{LinkDestinationBlock.OpeningDelimiter}{uri}{title_text}{LinkDestinationBlock.ClosingDelimiter}")

        if not is_export_as_inline:
            # Exported as a shortcut if referenceLabel is empty or matches the alternative text of the current Shape.
            is_export_as_shortcut = (alt_text == "") or (
                (reference_label != "") and (reference_label[1:-1] == self.__shape.alternative_text))
            result_text = (f"!{reference_label}"
                           if is_export_as_shortcut
                           else f"{ImageDescriptionBlock.OpeningDelimiter}{alt_text}{ImageDescriptionBlock.ClosingDelimiter}{reference_label}")

        return result_text

    @property
    def title(self) -> str:
        shape = self.__shape if isinstance(self.__shape, Shape) else None
        return shape.image_data.title if shape is not None else self.__shape.title

    class SavingCallbackProxy(IImageSavingCallback):
        def __init__(self, resourceSavingCallback: IResourceSavingCallback, imageSavingCallback: IImageSavingCallback) -> None:
            self.__args: ResourceSavingArgs | None = None
            self.__resource_saving_callback: IResourceSavingCallback = resourceSavingCallback
            self.__image_saving_callback: IImageSavingCallback = imageSavingCallback

        @property
        def has_user_resource_file_uri(self) -> bool:
            return self.__args.has_user_resource_file_uri

        def image_saving(self, args: ImageSavingArgs) -> None:
            # Process ResourceSavingCallback.
            if self.__resource_saving_callback is not None:
                self.__args = ResourceSavingArgs(args.document, args.image_file_name, "")
                self.__resource_saving_callback.resource_saving(self.__args)

                args.image_file_name = self.__args.resource_file_name
                args.image_stream = self.__args.resource_stream
                args.keep_image_stream_open = self.__args.keep_resource_stream_open

            # Process ImageSavingCallback.
            if self.__image_saving_callback is not None:
                self.__image_saving_callback.image_saving(args)

        @property
        def resource_file_uri(self) -> str:
            return self.__args.resource_file_uri