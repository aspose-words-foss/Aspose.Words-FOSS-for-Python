from aspose.foundation.base import stringutil
from aspose.foundation.base.fileformat import FileFormat
from aspose.foundation.collections.generic.sortedintegerlistgeneric import SortedIntegerListGeneric
from aspose.foundation.collections.generic.sortedstringlistgeneric import SortedStringListGeneric

__to_string: SortedIntegerListGeneric[str] = SortedIntegerListGeneric(50)
__from_content_type: SortedStringListGeneric[FileFormat] = SortedStringListGeneric(False)
__from_extension: SortedStringListGeneric[FileFormat] = SortedStringListGeneric(False)
__to_content_type: SortedIntegerListGeneric[str] = SortedIntegerListGeneric()
__to_extension: SortedIntegerListGeneric[str] = SortedIntegerListGeneric()


def from_content_type(contentType: str) -> FileFormat:
    if not stringutil.has_chars(contentType):
        return FileFormat.Unknown

    return __from_content_type.get_safe(contentType, FileFormat.Unknown)


def from_ext(extension: str) -> FileFormat:
    if not stringutil.has_chars(extension):
        return FileFormat.Unknown

    if extension.startswith("."):
        extension = extension[1:]

    return __from_extension.get_safe(extension, FileFormat.Unknown)


def init_map(fileFormat: FileFormat, name: str, contentType: str, ext: str) -> None:
    if not __to_string.contains_key(int(fileFormat)):
        __to_string.add(int(fileFormat), name)

    # Null Content Type is used to define several extensions for a file format.
    if contentType is not None:
        if not __to_content_type.contains_key(int(fileFormat)):
            __to_content_type.add(int(fileFormat), contentType)

        # First appearance of a content type in the list defines conversion to file format.
        if not __from_content_type.contains_key(contentType):
            __from_content_type.add(contentType, fileFormat)

    if ext is not None:
        # First appearance of a file format in the list defines conversion to extension.
        if not __to_extension.contains_key(int(fileFormat)):
            __to_extension.add(int(fileFormat), ext)

        # First appearance of an extension in the list define conversion to file format.
        if not __from_extension.contains_key(ext):
            __from_extension.add(ext, fileFormat)


def to_content_type(fileFormat: FileFormat) -> str:
    contentType = __to_content_type[int(fileFormat)]
    return contentType


def to_ext(fileFormat: FileFormat) -> str:
    extension = __to_extension[int(fileFormat)]
    return extension


def to_string(fileFormat: FileFormat) -> str:
    name = __to_string[int(fileFormat)]
    return name


def _static_init() -> None:
    # WORDSNET-22697 We can't associate the 'xml' file extension with the XML file format,
    # because WordML documents use that extension too.
    init_map(FileFormat.Xml, "Xml", "text/xml", None)
    init_map(FileFormat.Xml, "Xml", "application/xml", None)
    init_map(FileFormat.Tiff, "Tiff", "image/tiff", "tif")
    init_map(FileFormat.Tiff, "Tiff", None, "tiff")
    init_map(FileFormat.Bmp, "Bmp", "image/bmp", "bmp")
    init_map(FileFormat.Png, "Png", "image/png", "png")
    init_map(FileFormat.Jpeg, "Jpeg", "image/jpeg", "jpeg")
    init_map(FileFormat.Jpeg, "Jpeg", None, "jpg")
    init_map(FileFormat.Emf, "Emf", "image/x-emf", "emf")
    init_map(FileFormat.Wmf, "Wmf", "image/x-wmf", "wmf")
    init_map(FileFormat.Pict, "Pict", "image/x-pict", "pict")
    init_map(FileFormat.Pict, "Pict", None, "pct")
    init_map(FileFormat.Gif, "Gif", "image/gif", "gif")
    init_map(FileFormat.WebP, "WebP", "image/webp", "webp")

    init_map(FileFormat.Xps, "Xps", "application/vnd.ms-xpsdocument", "xps")
    init_map(FileFormat.OpenXps, "Oxps", "application/oxps", "oxps")
    init_map(FileFormat.Pdf, "Pdf", "application/pdf", "pdf")
    init_map(FileFormat.Ps, "Ps", "application/postscript", "ps")
    init_map(FileFormat.Eps, "Eps", "image/x-eps", "eps")
    init_map(FileFormat.Pcl, "Pcl", "application/pcl", "pcl")
    init_map(FileFormat.Svg, "Svg", "image/svg+xml", "svg")
    init_map(FileFormat.Epub, "Epub", "application/epub+zip", "epub")
    init_map(FileFormat.Azw3, "Azw3", "application/x-mobi8-ebook", "azw3")
    init_map(FileFormat.Html, "Html", "text/html", "html")
    init_map(FileFormat.Html, "Html", None, "htm")
    init_map(FileFormat.Html, "Html", None, "xhtml")
    init_map(FileFormat.HtmlFixed, "HtmlFixed", None, "html")
    init_map(FileFormat.Txt, "Txt", "text/plain", "txt")

    init_map(FileFormat.Markdown, "Md", "text/markdown", "md")
    init_map(FileFormat.Markdown, "Md", None, "markdown")
    init_map(FileFormat.Markdown, "Md", None, "markdn")
    init_map(FileFormat.Markdown, "Md", None, "mdown")
    init_map(FileFormat.Markdown, "Md", None, "mdwn")
    init_map(FileFormat.Markdown, "Md", None, "mkdn")
    init_map(FileFormat.Markdown, "Md", None, "mkd")

    init_map(FileFormat.Doc, "Doc", "application/msword", "doc")
    init_map(FileFormat.Dot, "Dot", "application/msword", "dot")
    init_map(FileFormat.DocPreWord97, "DocPreWord97", None, "doc")
    init_map(FileFormat.Rtf, "Rtf", "application/rtf", "rtf")
    init_map(FileFormat.WordML, "WordML", "text/xml", "wml")
    init_map(FileFormat.WordML, "WordML", None, "wordml")
    init_map(FileFormat.WordML, "WordML", None, "xml")
    init_map(FileFormat.Mhtml, "Mhtml", "multipart/related", "mht")
    init_map(FileFormat.Mhtml, "Mhtml", None, "mhtml")
    init_map(FileFormat.Mhtml, "Mhtml", None, "mhtm")
    init_map(FileFormat.Mhtml, "Mhtml", None, "msg")
    init_map(FileFormat.Mhtml, "Mhtml", None, "eml")

    init_map(FileFormat.Mobi, "Mobi", "application/x-mobipocket-ebook", "mobi")
    init_map(FileFormat.Mobi, "Mobi", None, "prc")

    init_map(FileFormat.Chm, "Chm", "application/vnd.ms-htmlhelp", "chm")

    init_map(
        FileFormat.Docx,
        "Docx",
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        "docx",
    )
    init_map(FileFormat.Docm, "Docm", "application/vnd.ms-word.document.macroEnabled.12", "docm")
    init_map(
        FileFormat.Dotx,
        "Dotx",
        "application/vnd.openxmlformats-officedocument.wordprocessingml.template",
        "dotx",
    )
    init_map(FileFormat.Dotm, "Dotm", "application/vnd.ms-word.template.macroEnabled.12", "dotm")
    init_map(FileFormat.Odt, "Odt", "application/vnd.oasis.opendocument.text", "odt")
    init_map(FileFormat.Ott, "Ott", "application/vnd.oasis.opendocument.text-template", "ott")

    # AM. I'm not sure about .fopc extension here. Word uses .xml for any FlatOpc.
    init_map(
        FileFormat.FlatOpc,
        "FlatOpc",
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document+xml",
        "fopc",
    )
    init_map(
        FileFormat.FlatOpcMacroEnabled,
        "FlatOpcMacroEnabled",
        "application/vnd.ms-word.document.macroEnabled.main+xml",
        "fopc",
    )
    init_map(
        FileFormat.FlatOpcTemplate,
        "FlatOpcTemplate",
        "application/vnd.openxmlformats-officedocument.wordprocessingml.template.main+xml",
        "fopc",
    )
    init_map(
        FileFormat.FlatOpcTemplateMacroEnabled,
        "FlatOpcTemplateMacroEnabled",
        "application/vnd.ms-word.template.macroEnabledTemplate.main+xml",
        "fopc",
    )

    init_map(FileFormat.XamlFlow, "XamlFlow", "application/xaml+xml", "xaml")
    init_map(FileFormat.XamlFlowPack, "XamlFlowPack", "application/xaml+xml", "xamlpack")
    init_map(FileFormat.XamlFixed, "XamlFixed", "application/xml", "xaml")

    init_map(FileFormat.Mov, "QuickTimeMovie", "application/movie", "mov")
    init_map(FileFormat.Ico, "Ico", "image/x-icon", "ico")
    init_map(
        FileFormat.Odttf,
        "Odttf",
        "application/vnd.openxmlformats-officedocument.obfuscatedFont",
        "odttf",
    )

    init_map(
        FileFormat.Xlsx,
        "Xlsx",
        "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        "xlsx",
    )

    init_map(FileFormat.MsWorks, "Wps", None, "wps")

    init_map(FileFormat.Docling, "Docling", "application/json", "json")


_static_init()