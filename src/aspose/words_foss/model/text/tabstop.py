from __future__ import annotations

import copy
from typing import overload

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
    from aspose.words_foss.model.lists.listtrailingcharacter import ListTrailingCharacter
    from aspose.words_foss.model.text.tabalignment import TabAlignment
    from aspose.words_foss.model.text.tableader import TabLeader
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    ListTrailingCharacter = _lazy_import(globals(), 'ListTrailingCharacter', 'aspose.words_foss.model.lists.listtrailingcharacter', 'ListTrailingCharacter')
    TabAlignment = _lazy_import(globals(), 'TabAlignment', 'aspose.words_foss.model.text.tabalignment', 'TabAlignment')
    TabLeader = _lazy_import(globals(), 'TabLeader', 'aspose.words_foss.model.text.tableader', 'TabLeader')


def _wrap_int32(value: int) -> int:
    return ((value + 0x80000000) & 0xFFFFFFFF) - 0x80000000


class TabStop:
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, position: float, /) -> None: ...
    @overload
    def __init__(self, position: float, alignment: TabAlignment, leader: TabLeader, /) -> None: ...
    @overload
    def __init__(self, positionTwips: int, alignment: TabAlignment, leader: TabLeader, /) -> None: ...
    def __init__(self, position: float | int = ..., alignment: TabAlignment = ..., leader: TabLeader = ..., /) -> None:
        self.__position_twips: int = 0
        self.__alignment: TabAlignment = TabAlignment(0)
        self.__leader: TabLeader = TabLeader(0)
        self.__tolerance_twips: int = 0
        self.__undocumented_40: bool = False
        self.__trailing_character: ListTrailingCharacter = ListTrailingCharacter(0)
        self.__is_legacy_tab: bool = False
        if position is ...:
            return
        # The one-argument form is TabStop(double) and always takes points.
        points_only = alignment is ...
        if points_only:
            alignment = TabAlignment.Left
        if leader is ...:
            leader = TabLeader.None_
        if not points_only and isinstance(position, int):
            self.__position_twips = position
        else:
            self.__position_twips = convertutilcore.point_to_twip(position)
        self.__alignment = alignment
        self.__leader = leader

    @property
    def alignment(self) -> TabAlignment:
        return self.__alignment

    @alignment.setter
    def alignment(self, value: TabAlignment) -> None:
        self.__alignment = value

    def clone(self) -> TabStop:
        return copy.copy(self)

    @staticmethod
    def create_legacy_tab_stop(position: float, trailingCharacter: ListTrailingCharacter) -> TabStop:
        tab_stop = TabStop(float(position), TabAlignment.List, TabLeader.None_)
        tab_stop.is_legacy_tab = True
        tab_stop.__trailing_character = trailingCharacter
        return tab_stop

    def equals(self, rhs: TabStop) -> bool:
        if not isinstance(rhs, TabStop):
            return False
        return (
            self.__position_twips == rhs.__position_twips
            and self.__alignment == rhs.__alignment
            and self.__leader == rhs.__leader
            and self.__tolerance_twips == rhs.__tolerance_twips
            and self.__undocumented_40 == rhs.__undocumented_40
        )

    def get_hash_code(self) -> int:
        hash_code = _wrap_int32(self.__position_twips)
        hash_code = _wrap_int32(hash_code * 397) ^ int(self.__alignment)
        hash_code = _wrap_int32(hash_code * 397) ^ int(self.__leader)
        hash_code = _wrap_int32(hash_code * 397) ^ _wrap_int32(self.__tolerance_twips)
        hash_code = _wrap_int32(hash_code * 397) ^ int(self.__undocumented_40)
        return hash_code

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def is_clear(self) -> bool:
        return self.__alignment == TabAlignment.Clear

    @property
    def is_legacy_tab(self) -> bool:
        return self.__is_legacy_tab

    @is_legacy_tab.setter
    def is_legacy_tab(self, value: bool) -> None:
        self.__is_legacy_tab = value

    @property
    def leader(self) -> TabLeader:
        return self.__leader

    @leader.setter
    def leader(self, value: TabLeader) -> None:
        self.__leader = value

    @property
    def legacy_list_trailing_character(self) -> ListTrailingCharacter:
        return self.__trailing_character

    @property
    def position(self) -> float:
        return convertutilcore.twip_to_point(self.__position_twips)

    @property
    def position_twips(self) -> int:
        return self.__position_twips

    @position_twips.setter
    def position_twips(self, value: int) -> None:
        self.__position_twips = value

    @property
    def tolerance_twips(self) -> int:
        return self.__tolerance_twips

    @tolerance_twips.setter
    def tolerance_twips(self, value: int) -> None:
        self.__tolerance_twips = value

    @property
    def undocumented_40(self) -> bool:
        return self.__undocumented_40

    @undocumented_40.setter
    def undocumented_40(self, value: bool) -> None:
        self.__undocumented_40 = value


from inspect import getattr_static as _static

TabStop.__init__ = _api.keywords(_static(TabStop, '__init__'), False, [[], ['position'], ['position', 'alignment', 'leader'], ['positionTwips', 'alignment', 'leader']])
