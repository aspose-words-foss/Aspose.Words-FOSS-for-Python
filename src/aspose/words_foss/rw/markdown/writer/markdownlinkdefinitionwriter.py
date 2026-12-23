from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import arrayutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.crypto import hashutil
    from aspose.foundation.crypto.digestalgorithm import DigestAlgorithm
    from dotnet.exceptions import InvalidOperationException
    from dotnet.globalization import CompareOptions
    from dotnet.globalization import CultureInfo
    from dotnet.globalization import NumberFormatting
    from aspose.words_foss.model.fields.fieldcode.fieldcodehyperlink import FieldCodeHyperlink
    from aspose.words_foss.model.fields.fields.linksandreferences.fieldhyperlink import FieldHyperlink
    from aspose.words_foss.rw.markdown.linktextblock import LinkTextBlock
    from aspose.words_foss.model.saving.markdownlinkexportmode import MarkdownLinkExportMode
    from aspose.words_foss.model.nodes.nodecollection import NodeCollection
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
else:
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    hashutil = _lazy_import(globals(), 'hashutil', 'aspose.foundation.crypto', 'hashutil')
    DigestAlgorithm = _lazy_import(globals(), 'DigestAlgorithm', 'aspose.foundation.crypto.digestalgorithm', 'DigestAlgorithm')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    CompareOptions = _lazy_import(globals(), 'CompareOptions', 'dotnet.globalization', 'CompareOptions')
    CultureInfo = _lazy_import(globals(), 'CultureInfo', 'dotnet.globalization', 'CultureInfo')
    NumberFormatting = _lazy_import(globals(), 'NumberFormatting', 'dotnet.globalization', 'NumberFormatting')
    FieldCodeHyperlink = _lazy_import(globals(), 'FieldCodeHyperlink', 'aspose.words_foss.model.fields.fieldcode.fieldcodehyperlink', 'FieldCodeHyperlink')
    FieldHyperlink = _lazy_import(globals(), 'FieldHyperlink', 'aspose.words_foss.model.fields.fields.linksandreferences.fieldhyperlink', 'FieldHyperlink')
    LinkTextBlock = _lazy_import(globals(), 'LinkTextBlock', 'aspose.words_foss.rw.markdown.linktextblock', 'LinkTextBlock')
    MarkdownLinkExportMode = _lazy_import(globals(), 'MarkdownLinkExportMode', 'aspose.words_foss.model.saving.markdownlinkexportmode', 'MarkdownLinkExportMode')

if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.writer.markdownwriter import MarkdownWriter


class MarkdownLinkDefinitionWriter:
    class LinkDefinition:
        def __init__(self, reference: str, destination: str, title: str) -> None:
            self.Reference: str = reference
            self.Destination: str = destination
            self.Title: str = title

    def __init__(self, writer: 'MarkdownWriter') -> None:
        self.__shape_collection: NodeCollection = None
        self.__group_shape_collection: NodeCollection = None
        self.__link_definitions: list[MarkdownLinkDefinitionWriter.LinkDefinition] = []
        self.__writer: 'MarkdownWriter' = writer
        self.__shape_bytes_map: dict[ShapeBase, list[int]] = {}
        self.__shape_reference_name_generator: int = 0

    @staticmethod
    def format_reference_string(referenceLabel: str) -> str:
        label = '' if referenceLabel is None else referenceLabel
        return LinkTextBlock.OpeningDelimiter + label + LinkTextBlock.ClosingDelimiter

    def generate_shape_reference(self) -> str:
        self.__shape_reference_name_generator += 1
        for shape in self.shapes:
            name = shape.name
            if name is not None and name.lower() == 'ref' + NumberFormatting.int32(self.__shape_reference_name_generator):
                self.__shape_reference_name_generator += 1
        return 'ref' + NumberFormatting.int32(self.__shape_reference_name_generator)

    def get_collapsed_link_definition(self, destination: str, title: str) -> MarkdownLinkDefinitionWriter.LinkDefinition:
        for link_definition in self.__link_definitions:
            if link_definition.Title == title and link_definition.Destination == destination:
                return link_definition
        return None

    def get_full_reference_link_definition(self, reference: str, destination: str, title: str) -> MarkdownLinkDefinitionWriter.LinkDefinition:
        for link_definition in self.__link_definitions:
            if (reference != '' and link_definition.Reference == reference
                    and link_definition.Title == title and link_definition.Destination == destination):
                return link_definition
        return None

    @overload
    def get_reference_string(self, shape: ShapeBase, shapeDestination: str, /) -> str: ...
    @overload
    def get_reference_string(hyperlink: FieldCodeHyperlink, /) -> str: ...
    def get_reference_string(self, shape: ShapeBase | FieldCodeHyperlink = ..., shapeDestination: str = ..., /) -> str:
        if not isinstance(self, MarkdownLinkDefinitionWriter):
            # Static form: the hyperlink is the first argument, which arrives as self.
            hyperlink = self
            doc_location = hyperlink.doc_location
            return doc_location if MarkdownLinkDefinitionWriter.is_reference(doc_location) else ''
        if isinstance(shape, FieldCodeHyperlink):
            return MarkdownLinkDefinitionWriter.get_reference_string(shape)
        if MarkdownLinkDefinitionWriter.is_reference(shape.name):
            return shape.name
        link_definition = self.get_collapsed_link_definition(shapeDestination, shape.title)
        return '' if link_definition is None else link_definition.Reference

    def get_shape_bytes_hash(self, shapeBase: ShapeBase) -> list[int]:
        if shapeBase in self.__shape_bytes_map:
            return self.__shape_bytes_map[shapeBase]

        image_bytes = (shapeBase.image_data.image_bytes
                       if shapeBase.node_type == NodeType.Shape
                       else None)

        # FOSS: non-image shapes were rendered to a PNG to obtain bytes for content comparison.
        # Rendering is unavailable, so treat shapes without image bytes as having no comparable
        # content (empty hash) instead of dereferencing a null byte array.
        if image_bytes is not None and len(image_bytes) != 0:
            result = hashutil.compute_hash(DigestAlgorithm.MD5, image_bytes)
        else:
            result = []
        self.__shape_bytes_map[shapeBase] = result
        return result

    @property
    def group_shapes(self) -> NodeCollection:
        if self.__group_shape_collection is None:
            self.__group_shape_collection = self.__writer.document.get_child_nodes(NodeType.GroupShape, True)
        return self.__group_shape_collection

    def has_collapsed_link_definition(self, destination: str, title: str) -> bool:
        return self.get_collapsed_link_definition(destination, title) is not None

    def has_full_reference_link_definition(self, reference: str, destination: str, title: str) -> bool:
        return self.get_full_reference_link_definition(reference, destination, title) is not None

    @staticmethod
    def is_reference(text: str) -> bool:
        # Length counts UTF-16 code units, as C# does: more than two units.
        return (len(text.encode('utf-16-le', 'surrogatepass')) > 4
                and CultureInfo.invariant_culture.compare_info.is_prefix(text, '[', CompareOptions.None_)
                and CultureInfo.invariant_culture.compare_info.is_suffix(text, ']', CompareOptions.None_))

    def on_hyperlink(self, hyperlink: FieldCodeHyperlink) -> None:
        if not self.reference_needed(hyperlink):
            return

        reference = self.get_reference_string(hyperlink)
        destination = hyperlink.h_ref.to_string(False)

        if reference == '':
            link_definition = self.get_collapsed_link_definition(destination, hyperlink.screen_tip)
        else:
            link_definition = self.get_full_reference_link_definition(reference, destination, hyperlink.screen_tip)

        if link_definition is None:
            self.__link_definitions.append(
                MarkdownLinkDefinitionWriter.LinkDefinition(reference, destination, hyperlink.screen_tip))
        elif not stringutil.has_chars(hyperlink.doc_location):
            hyperlink.doc_location = link_definition.Reference

    def on_shape(self, shapeBase: ShapeBase, shapeDestination: str) -> None:
        if not self.reference_needed(shapeBase):
            return

        reference = self.get_reference_string(shapeBase, shapeDestination)

        title = shapeBase.title
        if shapeBase.node_type == NodeType.Shape and not stringutil.has_chars(title):
            title = shapeBase.image_data.title

        if reference == '':
            link_definition = self.get_collapsed_link_definition(shapeDestination, title)
        else:
            link_definition = self.get_full_reference_link_definition(reference, shapeDestination, title)

        if not stringutil.has_chars(reference):
            if stringutil.has_chars(shapeBase.alternative_text):
                reference = MarkdownLinkDefinitionWriter.format_reference_string(shapeBase.alternative_text)
            else:
                reference = MarkdownLinkDefinitionWriter.format_reference_string(self.generate_shape_reference())

        if link_definition is None:
            self.__link_definitions.append(
                MarkdownLinkDefinitionWriter.LinkDefinition(reference, shapeDestination, title))

    @overload
    def reference_needed(self, shapeBase: ShapeBase, /) -> bool: ...
    @overload
    def reference_needed(self, hyperlink: FieldCodeHyperlink, /) -> bool: ...
    def reference_needed(self, shapeBase: ShapeBase | FieldCodeHyperlink, /) -> bool:
        mode = self.__writer.save_options.link_export_mode

        if isinstance(shapeBase, FieldCodeHyperlink):
            hyperlink = shapeBase
            if mode == MarkdownLinkExportMode.Reference:
                return True
            if mode == MarkdownLinkExportMode.Auto:
                if len(self.get_reference_string(hyperlink)) > 0:
                    return True

                # The counter of links similar to the hyperlink.
                link_count = 0

                doc = self.__writer.document.fetch_document()
                for field in doc.range.fields:
                    if not isinstance(field, FieldHyperlink):
                        continue
                    hyperlink_field = field
                    if (hyperlink_field.address == hyperlink.h_ref.to_string(False)
                            and hyperlink_field.screen_tip == hyperlink.screen_tip):
                        link_count += 1
                    if link_count > 1:
                        return True

                return False
            if mode == MarkdownLinkExportMode.Inline:
                return False
            raise InvalidOperationException('Unexpected link export mode.')

        if mode == MarkdownLinkExportMode.Inline:
            return False
        if mode == MarkdownLinkExportMode.Reference:
            return True

        if len(self.get_reference_string(shapeBase, '')) > 0:
            return True

        # The counter of shapes similar to shapeBase.
        link_count = 0

        if shapeBase.node_type == NodeType.Shape:
            shape = shapeBase
            for shape_node in self.shapes:
                if (shape_node.image_data.title != shape.image_data.title
                        or shape_node.title != shape.title):
                    continue

                if (shape_node.image_data.image_bytes is not None
                        and shape.image_data.image_bytes is not None
                        and len(shape_node.image_data.image_bytes) != len(shape.image_data.image_bytes)):
                    continue

                if (stringutil.has_chars(shape_node.image_data.source_full_name)
                        and shape_node.image_data.source_full_name == shape.image_data.source_full_name):
                    link_count += 1
                elif (not shape_node.image_data.is_link_only
                        and arrayutil.is_array_equal(self.get_shape_bytes_hash(shape_node),
                                                     self.get_shape_bytes_hash(shape))):
                    link_count += 1

                if link_count > 1:
                    return True

        if shapeBase.node_type == NodeType.GroupShape:
            group = shapeBase
            for group_node in self.group_shapes:
                if group_node.title != group.title:
                    continue

                if arrayutil.is_array_equal(self.get_shape_bytes_hash(group_node),
                                            self.get_shape_bytes_hash(group)):
                    link_count += 1

                if link_count > 1:
                    return True

        return False

    def set_reference(self, reference: str, destination: str, title: str) -> None:
        definition = self.get_collapsed_link_definition(destination, title)
        if definition is not None:
            definition.Reference = reference

    @property
    def shapes(self) -> NodeCollection:
        if self.__shape_collection is None:
            self.__shape_collection = self.__writer.document.get_child_nodes(NodeType.Shape, True)
        return self.__shape_collection

    def write_definitions(self, writer: 'MarkdownWriter') -> None:
        new_line = stringutil.new_line()

        # Adds a newline if it hasn't been added yet.
        if (len(self.__link_definitions) > 0
                and not CultureInfo.invariant_culture.compare_info.is_suffix(
                    writer.builder.to_string(), new_line + new_line, CompareOptions.None_)):
            writer.builder.append_line()

        # Writes reference link definitions.
        for link_data in self.__link_definitions:
            label = link_data.Reference
            # Spaces in the explicit form or in the form of a Url-code in link definitions are detected
            # as the end of the link. Therefore such link shall be enclosed in angle brackets <...>.
            destination = link_data.Destination
            h_ref = (f'<{destination}>'
                     if (stringutil.index_of_whitespace(destination) > -1
                         or stringutil.contains(destination, '%20', True))
                     else destination)
            title = link_data.Title
            if len(title) > 0:
                title = f' "{title}"'
            writer.builder.append_line(f'{label}: {h_ref}{title}')