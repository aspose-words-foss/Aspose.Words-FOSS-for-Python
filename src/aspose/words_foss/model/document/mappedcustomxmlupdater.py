from __future__ import annotations
from typing import TYPE_CHECKING

from dotnet.exceptions import Exception
from aspose.words_foss.model.nodes.inodechangingcallback import INodeChangingCallback
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.document.saveformat import SaveFormat
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from dotnet.globalization import CompareOptions
    from dotnet.globalization import CultureInfo
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.model.markup import customxmlutil
    from aspose.words_foss.model.markup.markuplevel import MarkupLevel
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.nodechangingargs import NodeChangingArgs
    from aspose.words_foss.model.saving.ooxmlsaveoptions import OoxmlSaveOptions
    from aspose.words_foss.model.markup.sdt.sdttype import SdtType
    from aspose.words_foss.model.document.suspendmappedcustomxmlupdatedocument import SuspendMappedCustomXmlUpdateDocument
    from aspose.words_foss.model.markup.sdt.xmlmappingcontext import XmlMappingContext
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    customxmlutil = _lazy_import(globals(), 'customxmlutil', 'aspose.words_foss.model.markup', 'customxmlutil')
    MarkupLevel = _lazy_import(globals(), 'MarkupLevel', 'aspose.words_foss.model.markup.markuplevel', 'MarkupLevel')
    OoxmlSaveOptions = _lazy_import(globals(), 'OoxmlSaveOptions', 'aspose.words_foss.model.saving.ooxmlsaveoptions', 'OoxmlSaveOptions')
    SdtType = _lazy_import(globals(), 'SdtType', 'aspose.words_foss.model.markup.sdt.sdttype', 'SdtType')
    SuspendMappedCustomXmlUpdateDocument = _lazy_import(globals(), 'SuspendMappedCustomXmlUpdateDocument', 'aspose.words_foss.model.document.suspendmappedcustomxmlupdatedocument', 'SuspendMappedCustomXmlUpdateDocument')
    XmlMappingContext = _lazy_import(globals(), 'XmlMappingContext', 'aspose.words_foss.model.markup.sdt.xmlmappingcontext', 'XmlMappingContext')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.document import Document


class MappedCustomXmlUpdater(INodeChangingCallback):

    def __init__(self, doc: 'Document') -> None:
        self.__doc: 'Document' = doc

    @staticmethod
    def is_mapped_as_document(sdt: StructuredDocumentTag) -> bool:
        # AM. Check for MarkupLevel.Cell to pass Test26381.
        # It seems some rework is needed here.
        return (
            sdt.sdt_type != SdtType.PlainText
            and sdt.level != MarkupLevel.Cell
            and sdt.sdt_type != SdtType.Date
        )

    def node_inserted(self, args: NodeChangingArgs) -> None:
        if not self.__doc.is_mapped_custom_xml_update_suspended:
            self.update_mapped_custom_xml(args.new_parent)

    def node_inserting(self, args: NodeChangingArgs) -> None:
        # Nothing to do.
        pass

    def node_removed(self, args: NodeChangingArgs) -> None:
        if not self.__doc.is_mapped_custom_xml_update_suspended:
            self.update_mapped_custom_xml(args.old_parent)

    def node_removing(self, args: NodeChangingArgs) -> None:
        # Nothing to do.
        pass

    def update_mapped_custom_xml(self, parentNode: Node) -> None:
        # Look for nearest outer SDT.
        if parentNode.node_type == NodeType.StructuredDocumentTag:
            outer_sdt = parentNode
        else:
            ancestor = parentNode.get_ancestor(NodeType.StructuredDocumentTag)
            outer_sdt = ancestor if isinstance(ancestor, StructuredDocumentTag) else None

        # Update found and all ancestor markup.
        while outer_sdt is not None:
            self.update_mapped_custom_xml_core(outer_sdt)

            # Look for next outer SDT.
            ancestor = outer_sdt.get_ancestor(NodeType.StructuredDocumentTag)
            outer_sdt = ancestor if isinstance(ancestor, StructuredDocumentTag) else None

    def update_mapped_custom_xml_core(self, sdt: StructuredDocumentTag) -> None:
        # SDT is not mapped, nothing to update.
        if not sdt.xml_mapping.is_mapped:
            return

        xml_nodes = sdt.xml_mapping.get_bound_xml_nodes(XmlMappingContext())
        mapped_content = customxmlutil.get_overall_inner_text(xml_nodes)

        # Resiliently update mapped content.
        try:
            # Update content either Document or simple content.
            if self.is_mapped_as_document(sdt):
                from aspose.words_foss.rw.docx.writer.opcdocumentfragmentwriter import OpcDocumentFragmentWriter

                with SuspendMappedCustomXmlUpdateDocument(self.__doc):
                    so = OoxmlSaveOptions(SaveFormat.FlatOpc)
                    so.update_xml_mapping = False
                    opc_writer = OpcDocumentFragmentWriter(so)

                    word_open_xml = opc_writer.save_to_string(sdt)
                    sdt.xml_mapping.set_value(word_open_xml)
            else:
                new_content = sdt.get_text()

                # WORDSNET-26381 Remove the end-of-cell character if the SDT is at the cell level, otherwise
                # MS Word will throw an error when opening the document.
                if stringutil.has_chars(new_content) and (sdt.level == MarkupLevel.Cell):
                    # C# removes one UTF-16 unit; a code point outside the BMP is a surrogate pair.
                    last = ord(new_content[-1])
                    head = new_content[:-1]
                    if last > 0xFFFF:
                        head += chr(0xD800 + ((last - 0x10000) >> 10))
                    new_content = head

                    # Fix Java Error with "\x0007" whitespace
                    new_content = new_content.replace(controlchar.Cell, " ")

                # Section end character is not allowed in mapped content.
                new_content = new_content.rstrip("\f")

                sdt.xml_mapping.set_value(new_content)
        except Exception as e:
            pass
