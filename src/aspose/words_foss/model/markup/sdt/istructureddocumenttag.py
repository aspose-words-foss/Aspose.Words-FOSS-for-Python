from __future__ import annotations
from abc import ABC, abstractmethod

from dotnet.drawing import Color
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.buildingblocks.buildingblock import BuildingBlock
    from aspose.words_foss.model.markup.markuplevel import MarkupLevel
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.nodecollection import NodeCollection
    from aspose.words_foss.model.markup.sdt.sdtappearance import SdtAppearance
    from aspose.words_foss.model.markup.sdt.sdttype import SdtType


class IStructuredDocumentTag(ABC):
    @property
    @abstractmethod
    def appearance(self) -> SdtAppearance:
        raise NotImplementedError

    @appearance.setter
    @abstractmethod
    def appearance(self, value: SdtAppearance) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def color(self) -> Color:
        raise NotImplementedError

    @color.setter
    @abstractmethod
    def color(self, value: Color) -> None:
        raise NotImplementedError

    @abstractmethod
    def get_child_nodes(self, nodeType: NodeType, isDeep: bool) -> NodeCollection:
        raise NotImplementedError

    @property
    @abstractmethod
    def id(self) -> int:
        raise NotImplementedError

    @property
    @abstractmethod
    def is_multi_section(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def is_showing_placeholder_text(self) -> bool:
        raise NotImplementedError

    @is_showing_placeholder_text.setter
    @abstractmethod
    def is_showing_placeholder_text(self, value: bool) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def level(self) -> MarkupLevel:
        raise NotImplementedError

    @property
    @abstractmethod
    def lock_content_control(self) -> bool:
        raise NotImplementedError

    @lock_content_control.setter
    @abstractmethod
    def lock_content_control(self, value: bool) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def lock_contents(self) -> bool:
        raise NotImplementedError

    @lock_contents.setter
    @abstractmethod
    def lock_contents(self, value: bool) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def node(self) -> Node:
        raise NotImplementedError

    @property
    @abstractmethod
    def placeholder(self) -> BuildingBlock:
        raise NotImplementedError

    @property
    @abstractmethod
    def placeholder_name(self) -> str:
        raise NotImplementedError

    @placeholder_name.setter
    @abstractmethod
    def placeholder_name(self, value: str) -> None:
        raise NotImplementedError

    @abstractmethod
    def remove_self_only(self) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def sdt_type(self) -> SdtType:
        raise NotImplementedError

    @property
    @abstractmethod
    def tag(self) -> str:
        raise NotImplementedError

    @tag.setter
    @abstractmethod
    def tag(self, value: str) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def title(self) -> str:
        raise NotImplementedError

    @title.setter
    @abstractmethod
    def title(self, value: str) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def word_open_xml(self) -> str:
        raise NotImplementedError

    @property
    @abstractmethod
    def xml_mapping(self) -> "XmlMapping":
        from aspose.words_foss.model.markup.sdt.xmlmapping import XmlMapping

        raise NotImplementedError