from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.navigation.documentposition import DocumentPosition
    from aspose.words_foss.model.fields.fieldcode.fieldcodetoken import FieldCodeToken
    from aspose.words_foss.model.nodes.node import Node


class IFieldCodeTokenizer(ABC):
    @property
    @abstractmethod
    def current_bidi(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def current_char(self) -> str:
        raise NotImplementedError

    @property
    @abstractmethod
    def current_font_name(self) -> str:
        raise NotImplementedError

    @property
    @abstractmethod
    def current_locale_id(self) -> int:
        raise NotImplementedError

    @property
    @abstractmethod
    def current_locale_id_bi(self) -> int:
        raise NotImplementedError

    @property
    @abstractmethod
    def current_locale_id_far_east(self) -> int:
        raise NotImplementedError

    @property
    @abstractmethod
    def current_node(self) -> Node:
        raise NotImplementedError

    @property
    @abstractmethod
    def current_token(self) -> FieldCodeToken:
        raise NotImplementedError

    @abstractmethod
    def get_current_position(self) -> DocumentPosition:
        raise NotImplementedError

    @property
    @abstractmethod
    def is_end_of_token(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def is_eof(self) -> bool:
        raise NotImplementedError

    @abstractmethod
    def move_to_next_token(self) -> bool:
        raise NotImplementedError