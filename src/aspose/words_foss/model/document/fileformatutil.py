from __future__ import annotations
import typing
from typing import overload

from dotnet.exceptions import Exception


from aspose.words_foss.model.document.loadformat import LoadFormat
from aspose.words_foss.model.document.saveformat import SaveFormat
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import File
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import EndOfStreamException
    from dotnet.exceptions import FormatException
    from dotnet.exceptions import IndexOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from dotnet.exceptions import NullReferenceException
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.base.fileformat import FileFormat
    from aspose.foundation.collections import dictionaryextension
    from aspose.foundation.common import fileformatcore
    from aspose.foundation.common.zipexception import ZipException
    from aspose.words_foss.model.document.filecorruptedexception import FileCorruptedException
    from aspose.words_foss.rw.factories.fileformatdetector import FileFormatDetector
    from aspose.words_foss.model.document.fileformatinfo import FileFormatInfo
    from aspose.words_foss.model.drawing.imagetype import ImageType
    from aspose.words_foss.model.document.loadformattest import LoadFormatTest
else:
    File = _lazy_import(globals(), 'File', 'dotnet.encoding', 'File')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    EndOfStreamException = _lazy_import(globals(), 'EndOfStreamException', 'dotnet.exceptions', 'EndOfStreamException')
    FormatException = _lazy_import(globals(), 'FormatException', 'dotnet.exceptions', 'FormatException')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    NullReferenceException = _lazy_import(globals(), 'NullReferenceException', 'dotnet.exceptions', 'NullReferenceException')
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    FileFormat = _lazy_import(globals(), 'FileFormat', 'aspose.foundation.base.fileformat', 'FileFormat')
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    fileformatcore = _lazy_import(globals(), 'fileformatcore', 'aspose.foundation.common', 'fileformatcore')
    ZipException = _lazy_import(globals(), 'ZipException', 'aspose.foundation.common.zipexception', 'ZipException')
    FileCorruptedException = _lazy_import(globals(), 'FileCorruptedException', 'aspose.words_foss.model.document.filecorruptedexception', 'FileCorruptedException')
    FileFormatDetector = _lazy_import(globals(), 'FileFormatDetector', 'aspose.words_foss.rw.factories.fileformatdetector', 'FileFormatDetector')
    ImageType = _lazy_import(globals(), 'ImageType', 'aspose.words_foss.model.drawing.imagetype', 'ImageType')
    LoadFormatTest = _lazy_import(globals(), 'LoadFormatTest', 'aspose.words_foss.model.document.loadformattest', 'LoadFormatTest')


__from_load_format: dict[LoadFormat, FileFormat] = {}
__from_save_format: dict[SaveFormat, FileFormat] = {}
__from_image_type: dict[ImageType, FileFormat] = {}
__to_load_format: dict[FileFormat, LoadFormat] = {}
__to_save_format: dict[FileFormat, SaveFormat] = {}
__to_image_type: dict[FileFormat, ImageType] = {}


def _static_init() -> None:
    add_map(FileFormat.Doc, SaveFormat.Doc, LoadFormat.Doc, ImageType.Unknown)
    add_map(FileFormat.Doc, SaveFormat.Unknown, LoadFormat.Auto, ImageType.Unknown)
    add_map(FileFormat.Dot, SaveFormat.Dot, LoadFormat.Dot, ImageType.Unknown)
    add_map(FileFormat.Docx, SaveFormat.Docx, LoadFormat.Docx, ImageType.Unknown)
    add_map(FileFormat.Docx, SaveFormat.Unknown, LoadFormat(int(LoadFormatTest.TestDocxDml)), ImageType.Unknown)
    add_map(FileFormat.Docm, SaveFormat.Docm, LoadFormat.Docm, ImageType.Unknown)
    add_map(FileFormat.Dotx, SaveFormat.Dotx, LoadFormat.Dotx, ImageType.Unknown)
    add_map(FileFormat.Dotm, SaveFormat.Dotm, LoadFormat.Dotm, ImageType.Unknown)

    add_map(FileFormat.FlatOpc, SaveFormat.FlatOpc, LoadFormat.FlatOpc, ImageType.Unknown)
    add_map(FileFormat.FlatOpcMacroEnabled, SaveFormat.FlatOpcMacroEnabled, LoadFormat.FlatOpcMacroEnabled, ImageType.Unknown)
    add_map(FileFormat.FlatOpcTemplate, SaveFormat.FlatOpcTemplate, LoadFormat.FlatOpcTemplate, ImageType.Unknown)
    add_map(FileFormat.FlatOpcTemplateMacroEnabled, SaveFormat.FlatOpcTemplateMacroEnabled, LoadFormat.FlatOpcTemplateMacroEnabled, ImageType.Unknown)

    add_map(FileFormat.Rtf, SaveFormat.Rtf, LoadFormat.Rtf, ImageType.Unknown)
    add_map(FileFormat.WordML, SaveFormat.WordML, LoadFormat.WordML, ImageType.Unknown)

    add_map(FileFormat.Html, SaveFormat.Html, LoadFormat.Html, ImageType.Unknown)
    add_map(FileFormat.HtmlFixed, SaveFormat.HtmlFixed, LoadFormat.Unknown, ImageType.Unknown)
    add_map(FileFormat.Mhtml, SaveFormat.Mhtml, LoadFormat.Mhtml, ImageType.Unknown)
    add_map(FileFormat.Mobi, SaveFormat.Mobi, LoadFormat.Mobi, ImageType.Unknown)
    add_map(FileFormat.Chm, SaveFormat.Unknown, LoadFormat.Chm, ImageType.Unknown)
    add_map(FileFormat.Azw3, SaveFormat.Azw3, LoadFormat.Azw3, ImageType.Unknown)

    add_map(FileFormat.Odt, SaveFormat.Odt, LoadFormat.Odt, ImageType.Unknown)
    add_map(FileFormat.Ott, SaveFormat.Ott, LoadFormat.Ott, ImageType.Unknown)

    add_map(FileFormat.Pdf, SaveFormat.Pdf, LoadFormat.Pdf, ImageType.Unknown)
    add_map(FileFormat.Ps, SaveFormat.Ps, LoadFormat.Unknown, ImageType.Unknown)
    add_map(FileFormat.Pcl, SaveFormat.Pcl, LoadFormat.Unknown, ImageType.Unknown)
    add_map(FileFormat.Xps, SaveFormat.Xps, LoadFormat.Unknown, ImageType.Unknown)
    add_map(FileFormat.OpenXps, SaveFormat.OpenXps, LoadFormat.Unknown, ImageType.Unknown)
    add_map(FileFormat.XamlFixed, SaveFormat.XamlFixed, LoadFormat.Unknown, ImageType.Unknown)

    add_map(FileFormat.Svg, SaveFormat.Svg, LoadFormat.Unknown, ImageType.Unknown)
    add_map(FileFormat.Epub, SaveFormat.Epub, LoadFormat.Epub, ImageType.Unknown)
    add_map(FileFormat.Txt, SaveFormat.Text, LoadFormat.Text, ImageType.Unknown)
    add_map(FileFormat.Markdown, SaveFormat.Markdown, LoadFormat.Markdown, ImageType.Unknown)
    add_map(FileFormat.XamlFlow, SaveFormat.XamlFlow, LoadFormat.Unknown, ImageType.Unknown)
    add_map(FileFormat.Tiff, SaveFormat.Tiff, LoadFormat.Unknown, ImageType.Unknown)
    add_map(FileFormat.Gif, SaveFormat.Gif, LoadFormat.Unknown, ImageType.Gif)
    add_map(FileFormat.Png, SaveFormat.Png, LoadFormat.Unknown, ImageType.Png)
    add_map(FileFormat.Bmp, SaveFormat.Bmp, LoadFormat.Unknown, ImageType.Bmp)
    add_map(FileFormat.Jpeg, SaveFormat.Jpeg, LoadFormat.Unknown, ImageType.Jpeg)
    add_map(FileFormat.Pict, SaveFormat.Unknown, LoadFormat.Unknown, ImageType.Pict)
    add_map(FileFormat.Wmf, SaveFormat.Unknown, LoadFormat.Unknown, ImageType.Wmf)
    add_map(FileFormat.XamlFlowPack, SaveFormat.XamlFlowPack, LoadFormat.Unknown, ImageType.Unknown)
    add_map(FileFormat.Emf, SaveFormat.Emf, LoadFormat.Unknown, ImageType.Emf)
    add_map(FileFormat.Eps, SaveFormat.Eps, LoadFormat.Unknown, ImageType.Eps)
    add_map(FileFormat.Xlsx, SaveFormat.Xlsx, LoadFormat.Unknown, ImageType.Unknown)
    add_map(FileFormat.Docling, SaveFormat.Docling, LoadFormat.Unknown, ImageType.Unknown)
    add_map(FileFormat.WebP, SaveFormat.WebP, LoadFormat.Unknown, ImageType.WebP)
    add_map(FileFormat.MsWorks, SaveFormat.Unknown, LoadFormat.MsWorks, ImageType.Unknown)


def add_map(fileFormat: FileFormat, saveFormat: SaveFormat, loadFormat: LoadFormat, imageType: ImageType) -> None:
    if saveFormat != SaveFormat.Unknown:
        __to_save_format[fileFormat] = saveFormat
        __from_save_format[saveFormat] = fileFormat

    if loadFormat != LoadFormat.Unknown:
        if fileFormat not in __to_load_format:
            __to_load_format[fileFormat] = loadFormat
        __from_load_format[loadFormat] = fileFormat

    if imageType != ImageType.Unknown:
        __to_image_type[fileFormat] = imageType
        __from_image_type[imageType] = fileFormat


def content_type_to_load_format(contentType: str) -> LoadFormat:
    load_format = to_load_format(fileformatcore.from_content_type(contentType))
    if load_format != LoadFormat.Unknown:
        return load_format
    raise ArgumentException("Cannot convert this content type to a load format.")


def content_type_to_save_format(contentType: str) -> SaveFormat:
    save_format = to_save_format(fileformatcore.from_content_type(contentType))
    if save_format != SaveFormat.Unknown:
        return save_format
    raise ArgumentException("Cannot convert this content type to a save format.")


def convert_and_rethrow_load_exception(e: Exception) -> None:
    # This could be thrown by our readers when they detect invalid data and cannot recover.
    # But not all invalid data can be easily detected, therefore see all other exceptions below.
    if isinstance(e, InvalidOperationException):
        raise FileCorruptedException(e)

    # This could be thrown by in binary reader when pointer or length is causing
    # to read beyond end of file.
    if isinstance(e, EndOfStreamException):
        raise FileCorruptedException(e)

    # This could be thrown by .NET when binary reader parses a document and accesses
    # a buffer or PLCF items beyond valid range.
    if isinstance(e, IndexOutOfRangeException):
        raise FileCorruptedException(e)

    # This could be thrown by .NET or by readers when invalid data is caught at function boundaries.
    if isinstance(e, ArgumentException):
        raise FileCorruptedException(e)

    # The file must be so screwed so our reader fails with null reference exception somewhere.
    if isinstance(e, NullReferenceException):
        raise FileCorruptedException(e)

    # ODT throws when some date formatting pattern is specified incorrectly.
    if isinstance(e, FormatException):
        raise FileCorruptedException(e)

    # If zip date is corrupted inside a document, we could have this.
    if isinstance(e, ZipException):
        raise FileCorruptedException(e)

    raise e


def convert_load_exception(e: Exception) -> Exception:
    # This could be thrown by our readers when they detect invalid data and cannot recover.
    # But not all invalid data can be easily detected, therefore see all other exceptions below.
    if isinstance(e, InvalidOperationException):
        return FileCorruptedException(e)

    # This could be thrown by in binary reader when pointer or length is causing
    # to read beyond end of file.
    if isinstance(e, EndOfStreamException):
        return FileCorruptedException(e)

    # This could be thrown by .NET when binary reader parses a document and accesses
    # a buffer or PLCF items beyond valid range.
    if isinstance(e, IndexOutOfRangeException):
        return FileCorruptedException(e)

    # This could be thrown by .NET or by readers when invalid data is caught at function boundaries.
    if isinstance(e, ArgumentException):
        return FileCorruptedException(e)

    # The file must be so screwed so our reader fails with null reference exception somewhere.
    if isinstance(e, NullReferenceException):
        return FileCorruptedException(e)

    # ODT throws when some date formatting pattern is specified incorrectly.
    if isinstance(e, FormatException):
        return FileCorruptedException(e)

    # If zip date is corrupted inside a document, we could have this.
    if isinstance(e, ZipException):
        return FileCorruptedException(e)

    return e


@overload
def detect_file_format(fileName: str, /) -> FileFormatInfo: ...
@overload
def detect_file_format(stream: typing.IO[bytes], /) -> FileFormatInfo: ...
def detect_file_format(fileName: str | typing.IO[bytes], /) -> FileFormatInfo:
    if isinstance(fileName, str) or fileName is None:
        argumentutil.check_has_chars(fileName, "fileName")
        with File.open_read(fileName) as stream:
            return detect_file_format(stream)

    try:
        detector = FileFormatDetector()
        return detector.detect(fileName)
    except Exception as e:
        # Same approach as in the loading of a document.
        raise convert_load_exception(e)


def extension_to_save_format(extension: str) -> SaveFormat:
    if extension is None:
        raise ArgumentNullException("extension")

    return to_save_format(fileformatcore.from_ext(extension))


def from_image_type(imageType: ImageType) -> FileFormat:
    return dictionaryextension.get_value_or_default(__from_image_type, imageType, FileFormat.Unknown)


def from_load_format(loadFormat: LoadFormat) -> FileFormat:
    return dictionaryextension.get_value_or_default(__from_load_format, loadFormat, FileFormat.Unknown)


def from_save_format(saveFormat: SaveFormat) -> FileFormat:
    return dictionaryextension.get_value_or_default(__from_save_format, saveFormat, FileFormat.Unknown)


def image_type_to_extension(imageType: ImageType) -> str:
    if imageType in (ImageType.Unknown, ImageType.NoImage):
        raise ArgumentException("Cannot convert this image type to a file extension.")
    return "." + fileformatcore.to_ext(from_image_type(imageType))


def is_fixed_format(saveFormat: SaveFormat) -> bool:
    return saveFormat in (
        SaveFormat.Pdf,
        SaveFormat.WebP,
        SaveFormat.Emf,
        SaveFormat.Tiff,
        SaveFormat.Png,
        SaveFormat.Bmp,
        SaveFormat.Jpeg,
        SaveFormat.Svg,
        SaveFormat.Gif,
        SaveFormat.Eps,
        SaveFormat.Xps,
        SaveFormat.Pcl,
        SaveFormat.OpenXps,
        SaveFormat.HtmlFixed,
    )


def is_image_format(saveFormat: SaveFormat) -> bool:
    return saveFormat in (
        SaveFormat.Emf,
        SaveFormat.WebP,
        SaveFormat.Tiff,
        SaveFormat.Png,
        SaveFormat.Bmp,
        SaveFormat.Jpeg,
        SaveFormat.Svg,
        SaveFormat.Gif,
        SaveFormat.Eps,
    )


def is_page_setup_applicable(format: LoadFormat) -> bool:
    return format == LoadFormat.Html


def is_xml_based_format(format: LoadFormat) -> bool:
    return format in (
        LoadFormat.Docx,
        LoadFormat.Docm,
        LoadFormat.Dotx,
        LoadFormat.Dotm,
        LoadFormat.FlatOpc,
        LoadFormat.FlatOpcMacroEnabled,
        LoadFormat.FlatOpcTemplate,
        LoadFormat.FlatOpcTemplateMacroEnabled,
        LoadFormat.WordML,
    )


def load_format_to_extension(loadFormat: LoadFormat) -> str:
    if loadFormat == LoadFormat.DocPreWord60:
        loadFormat = LoadFormat.Doc

    ext = fileformatcore.to_ext(from_load_format(loadFormat))
    if stringutil.has_chars(ext):
        return "." + ext
    raise ArgumentException("Cannot convert this load format to a file extension.")


def load_format_to_save_format(loadFormat: LoadFormat) -> SaveFormat:
    save_format = to_save_format(from_load_format(loadFormat))
    if save_format != SaveFormat.Unknown:
        return save_format
    raise ArgumentException("Cannot convert this load format to a save format.")


def save_format_to_extension(saveFormat: SaveFormat) -> str:
    ext = fileformatcore.to_ext(from_save_format(saveFormat))
    if stringutil.has_chars(ext):
        return "." + ext
    raise ArgumentException("Cannot convert this save format to a file extension.")


def save_format_to_load_format(saveFormat: SaveFormat) -> LoadFormat:
    load_format = to_load_format(from_save_format(saveFormat))
    if load_format != LoadFormat.Unknown:
        return load_format
    raise ArgumentException("Cannot convert this save format to a load format.")


def save_format_to_string(saveFormat: SaveFormat) -> str:
    return fileformatcore.to_string(from_save_format(saveFormat))


def to_image_type(fileFormat: FileFormat) -> ImageType:
    if fileFormat in __to_image_type:
        return __to_image_type[fileFormat]
    return ImageType.Unknown


def to_load_format(fileFormat: FileFormat) -> LoadFormat:
    return dictionaryextension.get_value_or_default(__to_load_format, fileFormat, LoadFormat.Unknown)


def to_save_format(fileFormat: FileFormat) -> SaveFormat:
    if fileFormat in __to_save_format:
        return __to_save_format[fileFormat]
    return SaveFormat.Unknown


_static_init()


content_type_to_load_format = _api.keywords(content_type_to_load_format, True, [['contentType']])
content_type_to_save_format = _api.keywords(content_type_to_save_format, True, [['contentType']])
detect_file_format = _api.keywords(detect_file_format, True, [['fileName'], ['stream']])
image_type_to_extension = _api.keywords(image_type_to_extension, True, [['imageType']])
load_format_to_extension = _api.keywords(load_format_to_extension, True, [['loadFormat']])
load_format_to_save_format = _api.keywords(load_format_to_save_format, True, [['loadFormat']])
save_format_to_extension = _api.keywords(save_format_to_extension, True, [['saveFormat']])
save_format_to_load_format = _api.keywords(save_format_to_load_format, True, [['saveFormat']])
