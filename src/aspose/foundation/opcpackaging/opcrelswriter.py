from aspose.foundation.opcpackaging import opccontenttype
from aspose.foundation.xml.anyxmlbuilder import AnyXmlBuilder
from aspose.foundation.opcpackaging.opcpackagebase import OpcPackageBase
from aspose.foundation.opcpackaging.opcpackagepart import OpcPackagePart
from aspose.foundation.opcpackaging.opcrelationshipcollection import OpcRelationshipCollection


def get_rels_uri(uri: str) -> str:
    # Build URI for relationships.
    last_slash_index = uri.rfind("/")
    path = uri[: last_slash_index + 1]
    name = uri[last_slash_index + 1 :]
    # AN: Relationship part names should start with a slash. If there is no slash at the beginning of the part name,
    # we should add it. This is needed to write Flat Opc packages correctly.
    rels_uri = "{0}{1}_rels/{2}.rels".format(
        "" if path.startswith("/") else "/",
        path,
        name,
    )

    return rels_uri


def write(package: OpcPackageBase, isPrettyFormat: bool) -> None:
    write_core(package, package.rels, "", isPrettyFormat)

    parts_with_rels: list[OpcPackagePart] = []

    for part in package.parts:
        if part.rels.count > 0:
            parts_with_rels.append(part)

    for part in parts_with_rels:
        write_core(package, part.rels, part.name, isPrettyFormat)


def write_core(package: OpcPackageBase, rels: OpcRelationshipCollection, uri: str, isPrettyFormat: bool) -> None:
    part = OpcPackagePart(get_rels_uri(uri), opccontenttype.Relationships)
    builder = AnyXmlBuilder(part.stream, isPrettyFormat)

    builder.start_document("Relationships")
    builder.write_attribute_string("xmlns", "http://schemas.openxmlformats.org/package/2006/relationships")

    for rel in rels:
        builder.start_element("Relationship")

        builder.write_attribute_string("Id", rel.id)
        builder.write_attribute_string("Type", rel.type_)
        builder.write_attribute_string("Target", rel.target)

        if rel.is_external:
            builder.write_attribute_string("TargetMode", "External")

        builder.end_element()

    builder.end_document()

    package.parts.add(part)