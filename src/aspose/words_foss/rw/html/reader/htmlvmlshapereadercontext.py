from __future__ import annotations
from aspose.words_foss.rw.nrx.reader.ivmlshapereadercontext import IVmlShapeReaderContext
from aspose.words_foss.model.document.loadformat import LoadFormat
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.drawing.shape import Shape
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from dotnet.encoding import StringBuilder
    from dotnet.exceptions import NotImplementedException
    from aspose.words_foss.model.document.htmlinsertoptions import HtmlInsertOptions
    from aspose.words_foss.rw.html.reader.htmlreader import HtmlReader
    from aspose.words_foss.model.loading.htmlreadersettings import HtmlReaderSettings
    from aspose.words_foss.rw.htmlcommon.htmlresourceloader import HtmlResourceLoader
    from aspose.words_foss.model.drawing.ole.core.iembeddedobject import IEmbeddedObject
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.drawing.core.shapepr import ShapePr
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    NotImplementedException = _lazy_import(globals(), 'NotImplementedException', 'dotnet.exceptions', 'NotImplementedException')
    HtmlInsertOptions = _lazy_import(globals(), 'HtmlInsertOptions', 'aspose.words_foss.model.document.htmlinsertoptions', 'HtmlInsertOptions')
    HtmlReader = _lazy_import(globals(), 'HtmlReader', 'aspose.words_foss.rw.html.reader.htmlreader', 'HtmlReader')
    HtmlReaderSettings = _lazy_import(globals(), 'HtmlReaderSettings', 'aspose.words_foss.model.loading.htmlreadersettings', 'HtmlReaderSettings')
    NrxXmlReader = _lazy_import(globals(), 'NrxXmlReader', 'aspose.words_foss.model.nrx.nrxxmlreader', 'NrxXmlReader')


class HtmlVmlShapeReaderContext(IVmlShapeReaderContext):
    def __init__(self, builder: DocumentBuilder, namespaces: dict[str, str], shapeTemplates: dict[str, ShapePr], resourceLoader: HtmlResourceLoader, shapeXml: str) -> None:

        self.__builder: DocumentBuilder = builder
        self.__shape_templates: dict[str, ShapePr] = shapeTemplates
        self.__resource_loader: HtmlResourceLoader = resourceLoader
        self.__xml_reader: NrxXmlReader = NrxXmlReader(shapeXml, namespaces)
        self.__group_nesting_level: int = 0

    def add_shape_type(self, id: str, shapePr: ShapePr) -> None:
        if stringutil.has_chars(id):
            self.__shape_templates[id] = shapePr

    def add_to_shape_map(self, shapeId: str, shape: ShapeBase) -> None:
        # Do nothing.
        pass

    def add_to_z_order_list(self, shape: ShapeBase) -> None:
        # Do nothing.
        pass

    @property
    def document(self) -> DocumentBase:
        return self.__builder.document

    def get_bin_data(self, src: str) -> list[int]:
        return self.__resource_loader.load_image(self.__builder.document.base_uri, src)

    def get_embedded_object(self, id: str) -> IEmbeddedObject:
        return None

    def get_missing_source(self, shape: Shape) -> str:
        raise NotImplementedException("This is intended for NrxDocumentReaderBase only so far.")

    def get_relationship_target(self, relId: str) -> str:
        return relId

    def get_shape_by_id(self, shapeId: str) -> ShapeBase:
        return None

    def get_shape_type_pr(self, id: str) -> ShapePr:
        if id.startswith("#"):
            id = id[1:]

        if stringutil.has_chars(id) and id in self.__shape_templates:
            return self.__shape_templates[id]
        return None

    @property
    def group_nesting_level(self) -> int:
        return self.__group_nesting_level

    @group_nesting_level.setter
    def group_nesting_level(self, value: int) -> None:
        self.__group_nesting_level = value

    def is_external_image(self, src: str) -> bool:
        image_bytes = self.__resource_loader.load_image(self.__builder.document.base_uri, src)
        return image_bytes is None

    def mark_missing_source(self, shape: Shape, src: str) -> None:
        raise NotImplementedException("This is intended for NrxDocumentReaderBase only so far.")

    def read_bin_data(self) -> None:
        # Do nothing.
        pass

    def read_textbox_content(self, shape: ShapeBase) -> bool:

        para = Paragraph(self.__builder.document)
        shape.append_child(para)

        current_paragraph = self.__builder.current_paragraph
        self.__builder.move_to(para)

        outer_html = StringBuilder()
        # Only plain HTML is allowed as textbox content (no nested VML shapes), so we don't write namespace declarations
        # on the root HTML element.
        outer_html.append("<html>")
        while not self.__xml_reader.is_end_element("textbox") and self.__xml_reader.read_child("textbox"):
            outer_html.append(self.__xml_reader.read_outer_xml())
        outer_html.append("</html>")

        html_reader = HtmlReader(HtmlReaderSettings(), LoadFormat.Html, self.__resource_loader)
        html_reader.read(outer_html.to_string(), self.__builder, HtmlInsertOptions.None_, True)

        self.__builder.move_to(current_paragraph)

        return False

    @property
    def xml_reader(self) -> NrxXmlReader:
        return self.__xml_reader