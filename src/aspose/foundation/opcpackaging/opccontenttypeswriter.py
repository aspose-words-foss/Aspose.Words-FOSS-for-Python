from aspose.foundation.opcpackaging import opccontenttype
from aspose.foundation.xml.anyxmlbuilder import AnyXmlBuilder
from aspose.foundation.opcpackaging.opcpackagepart import OpcPackagePart
from aspose.foundation.collections.generic.sortedstringlistgeneric import SortedStringListGeneric


def write(opcPackage: "OpcPackage", isPrettyFormat: bool) -> None:
    from aspose.foundation.opcpackaging.opcpackage import OpcPackage

    # This iterates over all parts and collects two lists to write: default and override content types.
    defaultTypes = SortedStringListGeneric()
    overrideTypes = SortedStringListGeneric()

    for part in opcPackage.parts:
        partContentType = part.content_type
        if partContentType == opccontenttype.Relationships:
            # VA Content type for rels is added explicitly in the code below.
            # RK I'm not exactly sure what is the reason, but lets leave it.
            pass
        elif partContentType in (
            opccontenttype.ImageBmp,
            opccontenttype.ImageEmf,
            opccontenttype.ImageGif,
            opccontenttype.ImageJpeg,
            opccontenttype.ImagePictCompressed,
            opccontenttype.ImagePng,
            opccontenttype.ImageWmf,
            opccontenttype.ImageWebP,
            opccontenttype.Odttf,
            opccontenttype.DigitalSignatureOrigin,
            opccontenttype.DigitalSignatureCertificate,
        ):
            defaultTypes[part.extension] = part.content_type
        else:
            # For all other parts, add them as overrides.
            overrideTypes.add(part.name, part.content_type)

    # Create the content types part.
    contentTypesPart = OpcPackagePart("/[Content_Types].xml", "")
    opcPackage.parts.add(contentTypesPart)

    builder = AnyXmlBuilder(contentTypesPart.stream, isPrettyFormat)
    builder.start_document("Types")
    builder.write_attribute_string("xmlns", "http://schemas.openxmlformats.org/package/2006/content-types")

    # Write default content types.
    for entry in defaultTypes:
        write_default_element(entry.key, entry.value, builder)

    write_default_element("rels", opccontenttype.Relationships, builder)
    write_default_element("xml", opccontenttype.Xml, builder)

    # Write overrides for content types.
    for entry in overrideTypes:
        write_override_element(entry.key, entry.value, builder)

    builder.end_document()


def write_default_element(extension: str, contentType: str, builder: AnyXmlBuilder) -> None:
    # Example:
    #   <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml" />
    builder.start_element("Default")
    builder.write_attribute_string("Extension", extension)
    builder.write_attribute_string("ContentType", contentType)
    builder.end_element()


def write_override_element(partName: str, contentType: str, builder: AnyXmlBuilder) -> None:
    # Example:
    #   <Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml" />
    builder.start_element("Override")
    builder.write_attribute_string("PartName", partName)
    builder.write_attribute_string("ContentType", contentType)
    builder.end_element()