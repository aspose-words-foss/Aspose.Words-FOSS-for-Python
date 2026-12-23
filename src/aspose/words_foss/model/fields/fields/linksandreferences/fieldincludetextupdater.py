from __future__ import annotations

import typing

from lxml import etree

from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.fields.fields.linksandreferences.fieldincludetextupdater_partial_part_1 import FieldIncludeTextUpdater_partial_part_1
from aspose.words_foss.model.fields.fields.linksandreferences.fieldincludetextupdater_partial_part_2 import FieldIncludeTextUpdater_partial_part_2
from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
from aspose.words_foss.model.document.loadformat import LoadFormat
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document import fileformatutil
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
    from aspose.foundation.xml import xmlutilpal
    from dotnet.encoding import MemoryStream
    from dotnet.encoding import StreamReader
    from dotnet.encoding import StreamWriter
    from dotnet.xml import XmlNodeType
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.model.document.documentctormode import DocumentCtorMode
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.loading.htmlloadoptions import HtmlLoadOptions
    from aspose.words_foss.model.fields.fields.linksandreferences.ifieldincludetextcode import IFieldIncludeTextCode
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.loading.txtleadingspacesoptions import TxtLeadingSpacesOptions
    from aspose.words_foss.model.loading.txtloadoptions import TxtLoadOptions
else:
    fileformatutil = _lazy_import(globals(), 'fileformatutil', 'aspose.words_foss.model.document', 'fileformatutil')
    StringToObjDictionary = _lazy_import(globals(), 'StringToObjDictionary', 'aspose.foundation.collections.auto.stringtoobjdictionary', 'StringToObjDictionary')
    xmlutilpal = _lazy_import(globals(), 'xmlutilpal', 'aspose.foundation.xml', 'xmlutilpal')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    StreamReader = _lazy_import(globals(), 'StreamReader', 'dotnet.encoding', 'StreamReader')
    StreamWriter = _lazy_import(globals(), 'StreamWriter', 'dotnet.encoding', 'StreamWriter')
    XmlNodeType = _lazy_import(globals(), 'XmlNodeType', 'dotnet.xml', 'XmlNodeType')
    DocumentBuilder = _lazy_import(globals(), 'DocumentBuilder', 'aspose.words_foss.model.document.documentbuilder', 'DocumentBuilder')
    DocumentCtorMode = _lazy_import(globals(), 'DocumentCtorMode', 'aspose.words_foss.model.document.documentctormode', 'DocumentCtorMode')
    HtmlLoadOptions = _lazy_import(globals(), 'HtmlLoadOptions', 'aspose.words_foss.model.loading.htmlloadoptions', 'HtmlLoadOptions')
    TxtLeadingSpacesOptions = _lazy_import(globals(), 'TxtLeadingSpacesOptions', 'aspose.words_foss.model.loading.txtleadingspacesoptions', 'TxtLeadingSpacesOptions')
    TxtLoadOptions = _lazy_import(globals(), 'TxtLoadOptions', 'aspose.words_foss.model.loading.txtloadoptions', 'TxtLoadOptions')


class FieldIncludeTextUpdater(FieldIncludeTextUpdater_partial_part_1, FieldIncludeTextUpdater_partial_part_2):
    def __init__(self, field: Field, fieldCode: IFieldIncludeTextCode) -> None:
        self.__field: Field = field
        self.__field_code: IFieldIncludeTextCode = fieldCode

    @staticmethod
    def load_html_document(stream: typing.IO[bytes]) -> Document:
        load_options = HtmlLoadOptions()
        load_options.load_format = LoadFormat.Html
        return Document(stream, load_options, False)

    @staticmethod
    def load_monospace_text_document(stream: typing.IO[bytes]) -> Document:
        load_options = TxtLoadOptions()
        load_options.leading_spaces_options = TxtLeadingSpacesOptions.Preserve
        load_options.load_format = LoadFormat.Text
        return Document(stream, load_options, False)

    @staticmethod
    def load_plain_text_as_html_document(stream: typing.IO[bytes]) -> Document:
        reader = StreamReader(stream)
        text = reader.read_to_end()
        with MemoryStream() as html_stream:
            writer = StreamWriter(html_stream)
            writer.write('<?xml version="1.0" encoding="UTF-8"?><html>')
            writer.write(text)
            writer.write("</html>")
            writer.flush()
            html_stream.seek(0)
            return FieldIncludeTextUpdater.load_html_document(html_stream)

    def load_source_document(self, stream: typing.IO[bytes]) -> Document:
        # Only include Aspose.Words documents.
        load_format = fileformatutil.detect_file_format(stream).load_format
        if load_format == LoadFormat.Unknown:
            return None

        text_converter = self.__field_code.text_converter
        if text_converter is not None:
            text_converter = text_converter.lower()

        if load_format == LoadFormat.Html:
            if text_converter == "xml" and not FieldIncludeTextUpdater.starts_with(stream, "<!doctype"):
                return FieldIncludeTextUpdater.load_xml_document(stream)
            return FieldIncludeTextUpdater.load_html_document(stream)
        if load_format == LoadFormat.Text:
            if text_converter == "html":
                return FieldIncludeTextUpdater.load_plain_text_as_html_document(stream)
            return FieldIncludeTextUpdater.load_monospace_text_document(stream)
        if load_format == LoadFormat.Xml:
            return FieldIncludeTextUpdater.load_xml_content(stream, text_converter)

        return Document(stream, None, False)

    @staticmethod
    def load_xml_content(stream: typing.IO[bytes], textConverter: str) -> Document:
        # MS Word does not treat document without XML declaration as XML document.
        if not textConverter and not FieldIncludeTextUpdater.starts_with(stream, "<?xml"):
            return FieldIncludeTextUpdater.load_monospace_text_document(stream)

        if textConverter == "html":
            return FieldIncludeTextUpdater.load_html_document(stream)
        return FieldIncludeTextUpdater.load_xml_document(stream)

    @staticmethod
    def load_xml_document(stream: typing.IO[bytes]) -> Document:
        xml_doc = xmlutilpal.load_xml(stream, False)
        builder = DocumentBuilder(Document(DocumentCtorMode.BlankDocumentNode))

        FieldIncludeTextUpdater.load_xml_node(builder, xml_doc.getroot(), 0)

        return builder.document

    @staticmethod
    def load_xml_node(builder: DocumentBuilder, node: etree._Element | etree._ElementUnicodeResult, depth: int) -> None:
        child_nodes = [] if isinstance(node, str) else node.xpath("node()")
        if len(child_nodes) == 0:
            builder.current_paragraph.paragraph_format.left_indent = depth * 18
            value = node if isinstance(node, str) else node.text
            builder.writeln(value.strip())
        else:
            if len(child_nodes) == 1 and xmlutilpal.is_node_type(child_nodes[0], XmlNodeType.Text):
                FieldIncludeTextUpdater.load_xml_node(builder, child_nodes[0], depth)
                return

            builder.current_paragraph.paragraph_format.left_indent = depth * 18
            builder.writeln()

            for child_node in child_nodes:
                if not xmlutilpal.is_node_type(child_node, XmlNodeType.Whitespace):
                    FieldIncludeTextUpdater.load_xml_node(builder, child_node, depth + 1)

            builder.current_paragraph.paragraph_format.left_indent = depth * 18
            builder.writeln()

    @staticmethod
    def load_xsl_transformed_document(stream: typing.IO[bytes]) -> Document:
        # Only include Aspose.Words documents.
        load_format = fileformatutil.detect_file_format(stream).load_format
        if load_format == LoadFormat.Unknown:
            return None

        if load_format == LoadFormat.Html:
            return FieldIncludeTextUpdater.load_html_document(stream)
        if load_format == LoadFormat.Text:
            return FieldIncludeTextUpdater.load_monospace_text_document(stream)
        if load_format == LoadFormat.Xml:
            return FieldIncludeTextUpdater.load_xml_document(stream)
        return Document(stream, None, False)

    @staticmethod
    def starts_with(stream: typing.IO[bytes], value: str) -> bool:
        try:
            reader = StreamReader(stream)
            for c in value:
                if reader.read() != ord(c):
                    return False
            return True
        finally:
            stream.seek(0)

    class UnpairedBookmarkNodeRemover(INodeCloningListener):
        def __init__(self) -> None:
            self.__starts: StringToObjDictionary[Node] = StringToObjDictionary()
            self.__ends: StringToObjDictionary[Node] = StringToObjDictionary()

        def notify_node_cloned(self, source: Node, clone: Node) -> None:
            if clone.node_type == NodeType.BookmarkStart:
                self.__starts[clone.name] = clone
            elif clone.node_type == NodeType.BookmarkEnd:
                self.__ends[clone.name] = clone

        def remove_unpaired_bookmark_nodes(self) -> None:
            for key in self.__starts.keys:
                if self.__ends.contains_key(key):
                    self.__ends.remove(key)
                else:
                    self.__starts[key].remove()

            for node in self.__ends.values:
                node.remove()