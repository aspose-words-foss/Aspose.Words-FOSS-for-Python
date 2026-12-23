from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from dotnet.exceptions import ArgumentException
    from aspose.words_foss.model.nrx import nrxnamespaces
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.rw.html.reader.handlenodeaction import HandleNodeAction
    from aspose.words_foss.rw.html.parser.nodes.htmlelementnode import HtmlElementNode
    from aspose.words_foss.rw.htmlcommon.htmlresourceloader import HtmlResourceLoader
    from aspose.words_foss.rw.html.reader.htmlvmlshapereadercontext import HtmlVmlShapeReaderContext
    from aspose.words_foss.model.drawing.core.shapepr import ShapePr
    from aspose.words_foss.rw.vml.vmlshapereader import VmlShapeReader
    from aspose.words_foss.model.document.warninginfo import WarningInfo
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    nrxnamespaces = _lazy_import(globals(), 'nrxnamespaces', 'aspose.words_foss.model.nrx', 'nrxnamespaces')
    HandleNodeAction = _lazy_import(globals(), 'HandleNodeAction', 'aspose.words_foss.rw.html.reader.handlenodeaction', 'HandleNodeAction')
    HtmlVmlShapeReaderContext = _lazy_import(globals(), 'HtmlVmlShapeReaderContext', 'aspose.words_foss.rw.html.reader.htmlvmlshapereadercontext', 'HtmlVmlShapeReaderContext')
    VmlShapeReader = _lazy_import(globals(), 'VmlShapeReader', 'aspose.words_foss.rw.vml.vmlshapereader', 'VmlShapeReader')
    WarningInfo = _lazy_import(globals(), 'WarningInfo', 'aspose.words_foss.model.document.warninginfo', 'WarningInfo')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class HtmlVmlShapeReader:
    def __init__(self, builder: DocumentBuilder, resourceLoader: HtmlResourceLoader) -> None:

        self.__builder: DocumentBuilder = builder
        self.__resource_loader: HtmlResourceLoader = resourceLoader
        self.__namespaces: dict[str, str] = {}
        self.__shape_templates: dict[str, ShapePr] = {}

    def handle_html(self, node: HtmlElementNode) -> None:

        for attribute in node.attributes:
            if (attribute.value == nrxnamespaces.Office
                    or attribute.value == nrxnamespaces.Vml
                    or attribute.value == nrxnamespaces.Word):
                xmlns_prefix = "xmlns:"
                if attribute.name.startswith(xmlns_prefix):
                    namespace_prefix = attribute.name[len(xmlns_prefix):]
                    if stringutil.has_chars(namespace_prefix) and ":" not in namespace_prefix:
                        if namespace_prefix in self.__namespaces:
                            raise ArgumentException(
                                f"An item with the same key has already been added. Key: {namespace_prefix}")
                        self.__namespaces[namespace_prefix] = attribute.value

    def handle_vml(self, node: HtmlElementNode) -> HandleNodeAction:
        try:
            serialized_xml = node.serialize_to_xml()
            context = HtmlVmlShapeReaderContext(
                self.__builder,
                self.__namespaces,
                self.__shape_templates,
                self.__resource_loader,
                serialized_xml)

            shape = VmlShapeReader.read_shape_level_element(context)
        except Exception:
            # WORDSNET-14901, WORDSNET-13555 Ignore invalid VML.
            document = self.__builder.document
            callback = document.warning_callback
            if callback is not None:
                callback.warning(
                    WarningInfo(WarningType.DataLoss, WarningSource.Html, "Malformed VML shape is ignored"))
            return HandleNodeAction.HandledSkipChildren

        if shape is not None and shape.parent_node is None:
            self.__builder.insert_node(shape)

        return HandleNodeAction.HandledSkipChildren