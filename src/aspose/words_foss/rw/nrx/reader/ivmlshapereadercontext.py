from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.ole.core.iembeddedobject import IEmbeddedObject

if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.drawing.shape import Shape
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.drawing.core.shapepr import ShapePr


class IVmlShapeReaderContext(ABC):
    @abstractmethod
    def add_shape_type(self, id: str, shapePr: "ShapePr") -> None:
        raise NotImplementedError

    @abstractmethod
    def add_to_shape_map(self, shapeId: str, shape: "ShapeBase") -> None:
        raise NotImplementedError

    @abstractmethod
    def add_to_z_order_list(self, shape: "ShapeBase") -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def document(self) -> "DocumentBase":
        raise NotImplementedError

    @abstractmethod
    def get_bin_data(self, src: str) -> list[int]:
        raise NotImplementedError

    @abstractmethod
    def get_embedded_object(self, id: str) -> IEmbeddedObject:
        raise NotImplementedError

    @abstractmethod
    def get_missing_source(self, shape: "Shape") -> str:
        raise NotImplementedError

    @abstractmethod
    def get_relationship_target(self, relId: str) -> str:
        raise NotImplementedError

    @abstractmethod
    def get_shape_by_id(self, shapeId: str) -> "ShapeBase":
        raise NotImplementedError

    @abstractmethod
    def get_shape_type_pr(self, id: str) -> "ShapePr":
        raise NotImplementedError

    @property
    @abstractmethod
    def group_nesting_level(self) -> int:
        raise NotImplementedError

    @group_nesting_level.setter
    @abstractmethod
    def group_nesting_level(self, value: int) -> None:
        raise NotImplementedError

    @abstractmethod
    def is_external_image(self, src: str) -> bool:
        raise NotImplementedError

    @abstractmethod
    def mark_missing_source(self, shape: "Shape", src: str) -> None:
        raise NotImplementedError

    @abstractmethod
    def read_bin_data(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def read_textbox_content(self, shape: "ShapeBase") -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def xml_reader(self) -> "NrxXmlReader":
        raise NotImplementedError