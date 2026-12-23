from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.rw.nrx.reader.ivmlshapereadercontext import IVmlShapeReaderContext
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nrx import nrxnamespaces
    from dotnet.exceptions import NotImplementedException
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
else:
    nrxnamespaces = _lazy_import(globals(), 'nrxnamespaces', 'aspose.words_foss.model.nrx', 'nrxnamespaces')
    NotImplementedException = _lazy_import(globals(), 'NotImplementedException', 'dotnet.exceptions', 'NotImplementedException')
    NrxXmlReader = _lazy_import(globals(), 'NrxXmlReader', 'aspose.words_foss.model.nrx.nrxxmlreader', 'NrxXmlReader')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.drawing.ole.core.iembeddedobject import IEmbeddedObject
    from aspose.words_foss.model.drawing.core.shapepr import ShapePr


class VmlShapeTypeReaderContext(IVmlShapeReaderContext):
    __shape_type_namespaces: dict[str, str]

    @classmethod
    def _static_init(cls) -> None:
        cls.__shape_type_namespaces = {}
        cls.__shape_type_namespaces["v"] = nrxnamespaces.Vml
        cls.__shape_type_namespaces["o"] = nrxnamespaces.Office

    def __init__(self, shapeTypeXml: str) -> None:
        self.__group_nesting_level: int = 0
        self.__xml_reader: NrxXmlReader = NrxXmlReader(
            shapeTypeXml, VmlShapeTypeReaderContext.__shape_type_namespaces
        )

    def add_shape_type(self, id: str, shapePr: "ShapePr") -> None:
        pass

    def add_to_shape_map(self, shapeId: str, shape: "ShapeBase") -> None:
        pass

    def add_to_z_order_list(self, shape: "ShapeBase") -> None:
        pass

    @property
    def document(self) -> "DocumentBase":
        return None

    def get_bin_data(self, src: str) -> list[int]:
        return None

    def get_embedded_object(self, id: str) -> "IEmbeddedObject":
        return None

    def get_missing_source(self, shape: "Shape") -> str:
        raise NotImplementedException("This is intended for NrxDocumentReaderBase only so far.")

    def get_relationship_target(self, relId: str) -> str:
        return None

    def get_shape_by_id(self, shapeId: str) -> "ShapeBase":
        return None

    def get_shape_type_pr(self, id: str) -> "ShapePr":
        return None

    @property
    def group_nesting_level(self) -> int:
        return self.__group_nesting_level

    @group_nesting_level.setter
    def group_nesting_level(self, value: int) -> None:
        self.__group_nesting_level = value

    def is_external_image(self, src: str) -> bool:
        return False

    def mark_missing_source(self, shape: "Shape", src: str) -> None:
        raise NotImplementedException("This is intended for NrxDocumentReaderBase only so far.")

    def read_bin_data(self) -> None:
        pass

    def read_textbox_content(self, shape: "ShapeBase") -> bool:
        return False

    @property
    def xml_reader(self) -> NrxXmlReader:
        return self.__xml_reader


VmlShapeTypeReaderContext._static_init()