from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.foundation.drawing.drcolor import DrColor


class IVmlShapeWriterContext(ABC):
    @abstractmethod
    def color_to_vml(self, color: DrColor) -> str:
        raise NotImplementedError

    @abstractmethod
    def get_diagram_member_name(self, key: int) -> str:
        raise NotImplementedError

    @property
    @abstractmethod
    def image_href_attribute_name(self) -> str:
        raise NotImplementedError

    @property
    @abstractmethod
    def image_src_attribute_name(self) -> str:
        raise NotImplementedError

    @property
    @abstractmethod
    def is_docx(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def is_inside_field(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def save_info(self) -> "SaveInfo":
        from aspose.words_foss.model.document.saveinfo import SaveInfo
        raise NotImplementedError

    @property
    @abstractmethod
    def shape_types_written(self) -> list[str]:
        raise NotImplementedError

    @abstractmethod
    def write_image_bin_data(self, imageBytes: list[int]) -> str:
        raise NotImplementedError

    @abstractmethod
    def write_image_link(self, link: str) -> str:
        raise NotImplementedError