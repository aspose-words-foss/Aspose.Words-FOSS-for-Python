from __future__ import annotations
import re

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.words_foss.model.nodes.node import Node
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')


class ReplacingArgs:
    def __init__(self, match: re.Match[str], matchOffset: int, matchStartNode: Node, matchEndNode: Node, replacement: str) -> None:
        self.__match: re.Match[str] = match
        self.__match_node: Node = matchStartNode
        self.__match_end_node: Node = matchEndNode
        self.__match_offset: int = matchOffset
        self.__replacement: str = replacement
        self.__group_index: int = 0
        self.__group_name: str = None

    @property
    def group_index(self) -> int:
        return self.__group_index

    @group_index.setter
    def group_index(self, value: int) -> None:
        self.__group_index = value

    @property
    def group_name(self) -> str:
        return self.__group_name

    @group_name.setter
    def group_name(self, value: str) -> None:
        self.__group_name = value

    @property
    def match_(self) -> re.Match[str]:
        return self.__match

    @property
    def match_end_node(self) -> Node:
        return self.__match_end_node

    @property
    def match_node(self) -> Node:
        return self.__match_node

    @property
    def match_offset(self) -> int:
        return self.__match_offset

    @property
    def replacement(self) -> str:
        return self.__replacement

    @replacement.setter
    def replacement(self, value: str) -> None:
        argumentutil.check_not_null(value, "value")
        self.__replacement = value


from inspect import getattr_static as _static

ReplacingArgs.__init__ = _api.keywords(_static(ReplacingArgs, '__init__'), False, [['match', 'matchOffset', 'matchStartNode', 'matchEndNode', 'replacement']])
