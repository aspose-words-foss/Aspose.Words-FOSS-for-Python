from __future__ import annotations
import os

from aspose.words_foss.rw.markuplanguage.writer.resourcewriterbase import ResourceWriterBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import File
    from dotnet.encoding import streams
    from aspose.foundation.base.fileformat import FileFormat
    from aspose.foundation.common import fileformatcore
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.rw.markuplanguage.writer.binarycontentpart import BinaryContentPart
    from aspose.words_foss.model.saving.iimagesavingcallback import IImageSavingCallback
    from aspose.words_foss.model.saving.imagesavingargs import ImageSavingArgs
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.rw.markuplanguage.writer.subsidiarycontentpartcollector import SubsidiaryContentPartCollector
else:
    File = _lazy_import(globals(), 'File', 'dotnet.encoding', 'File')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    fileformatcore = _lazy_import(globals(), 'fileformatcore', 'aspose.foundation.common', 'fileformatcore')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    BinaryContentPart = _lazy_import(globals(), 'BinaryContentPart', 'aspose.words_foss.rw.markuplanguage.writer.binarycontentpart', 'BinaryContentPart')
    ImageSavingArgs = _lazy_import(globals(), 'ImageSavingArgs', 'aspose.words_foss.model.saving.imagesavingargs', 'ImageSavingArgs')


class ImageResourceWriter(ResourceWriterBase):
    def __init__(self, fileName: str, subsidiaryContentPartCollector: SubsidiaryContentPartCollector, exportImagesFolder: str, exportImagesFolderAlias: str, messageWhenNoResourceFolder: str, isMakeResourceFolderAbsolute: bool, imageSavingCallback: IImageSavingCallback) -> None:
        super().__init__(fileName, subsidiaryContentPartCollector, exportImagesFolder, exportImagesFolderAlias, messageWhenNoResourceFolder, False, isMakeResourceFolderAbsolute)
        self.__image_saving_callback: IImageSavingCallback = imageSavingCallback
        self.__image_num: int = 0

    def get_next_image_file_name(self, imageType: str) -> str:
        self.__image_num += 1
        base_name = "image" if self.subsidiary_content_part_collector is not None else self.resource_base_name
        return "{}.{}.{}".format(base_name, formatterpal.int_to_str_d_3(self.__image_num), imageType)

    def notify_callback(self, shape: ShapeBase, fileFormat: FileFormat, isImageAvailable: bool) -> None:
        if self.__image_saving_callback is None:
            return

        file_extension = fileformatcore.to_ext(fileFormat)
        short_file_name = self.get_next_image_file_name(file_extension)
        args = ImageSavingArgs(shape, isImageAvailable, short_file_name)
        self.__image_saving_callback.image_saving(args)

        if args.has_user_stream:
            # Make sure we close the user-provided stream if we are told to do so.
            user_stream_wrapper = args.create_user_stream_wrapper()
            user_stream_wrapper.end_user_stream()

    def write_external_image(self, shape: ShapeBase, imageBytes: list[int], offset: int, length: int, fileFormat: FileFormat, isImageAvailable: bool) -> str:
        file_extension = fileformatcore.to_ext(fileFormat)
        short_file_name = self.get_next_image_file_name(file_extension)
        full_file_name = self.get_full_file_name(short_file_name)

        user_stream_wrapper = None
        if self.__image_saving_callback is not None:
            args = ImageSavingArgs(shape, isImageAvailable, short_file_name)
            self.__image_saving_callback.image_saving(args)
            short_file_name = args.image_file_name
            full_file_name = self.get_full_file_name(short_file_name)

            if args.has_user_stream:
                user_stream_wrapper = args.create_user_stream_wrapper()

        if self.subsidiary_content_part_collector is not None:
            # Collect it, don't write files.
            self.subsidiary_content_part_collector.add_part(BinaryContentPart(
                fileformatcore.to_content_type(fileFormat),
                short_file_name,
                imageBytes,
                offset,
                length))
        elif user_stream_wrapper is not None:
            user_stream = user_stream_wrapper.begin_user_stream()
            streams.write(user_stream, imageBytes, offset, length)
        else:
            self.create_folder_if_needed()
            with File.create(full_file_name) as file_stream:
                streams.write(file_stream, imageBytes, offset, length)

        if user_stream_wrapper is not None:
            user_stream_wrapper.end_user_stream()

        return self.map_resource_file_name(full_file_name)