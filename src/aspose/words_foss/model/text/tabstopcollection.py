from __future__ import annotations

import copy
import math
import struct
from typing import overload

from aspose.words_foss.model.formatting.iexpandableattr import IExpandableAttr
from aspose.words_foss.model.formatting.intern.internablecomplexattr import InternableComplexAttr
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.collections.generic.sortedintegerlistgeneric import SortedIntegerListGeneric
    from dotnet.exceptions import ArgumentNullException
    from aspose.words_foss.model.formatting.icomplexattr import IComplexAttr
    from aspose.words_foss.model.text.tabalignment import TabAlignment
    from aspose.words_foss.model.text.tableader import TabLeader
    from aspose.words_foss.model.text.tabstop import TabStop
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    SortedIntegerListGeneric = _lazy_import(globals(), 'SortedIntegerListGeneric', 'aspose.foundation.collections.generic.sortedintegerlistgeneric', 'SortedIntegerListGeneric')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    TabAlignment = _lazy_import(globals(), 'TabAlignment', 'aspose.words_foss.model.text.tabalignment', 'TabAlignment')
    TabLeader = _lazy_import(globals(), 'TabLeader', 'aspose.words_foss.model.text.tableader', 'TabLeader')
    TabStop = _lazy_import(globals(), 'TabStop', 'aspose.words_foss.model.text.tabstop', 'TabStop')


def _to_single(value: float) -> float:
    # The value of C#'s (float) cast: the nearest float32.
    try:
        return struct.unpack("<f", struct.pack("<f", value))[0]
    except OverflowError:
        return math.copysign(math.inf, value)


class TabStopCollection(InternableComplexAttr, IExpandableAttr):
    def __init__(self) -> None:
        super().__init__()
        self.__items: SortedIntegerListGeneric[TabStop] = SortedIntegerListGeneric()
        self.__has_tolerances: bool = False

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    @overload
    def add(self, tabStop: TabStop, /) -> None: ...
    @overload
    def add(self, position: float, alignment: TabAlignment, leader: TabLeader, /) -> None: ...
    def add(self, tabStop: TabStop | float, alignment: TabAlignment = ..., leader: TabLeader = ..., /) -> None:
        if alignment is ...:
            self.notify_changing()
            if tabStop is None:
                raise ArgumentNullException("tabStop")
            position_twips = tabStop.position_twips
            index = self.__items.index_of_key(position_twips)
            if index >= 0:
                self.__items.remove_at(index)
            self.__items.add(position_twips, tabStop)
        else:
            self.add(TabStop(float(tabStop), alignment, leader))

    def after(self, position: float) -> TabStop:
        position_twips = convertutilcore.point_to_twip(position)
        for i in range(self.count):
            if self.get_position_twips_by_index(i) > position_twips:
                tab_stop = self[i]
                if tab_stop.alignment != TabAlignment.Bar:
                    return tab_stop
        return None

    def before(self, position: float) -> TabStop:
        position_twips = convertutilcore.point_to_twip(position)
        for i in range(self.count - 1, -1, -1):
            if self.get_position_twips_by_index(i) < position_twips:
                tab_stop = self[i]
                if tab_stop.alignment != TabAlignment.Bar:
                    return tab_stop
        return None

    def clear(self) -> None:
        self.notify_changing()
        self.__items.clear()

    def clone(self) -> TabStopCollection:
        lhs = copy.copy(self)
        lhs.__items = SortedIntegerListGeneric()
        for i in range(self.count):
            lhs.__items.add(self.__items.get_key(i), self.__items.get_by_index(i).clone())
        return lhs

    def collapse(self, parentAttr: IExpandableAttr) -> None:
        if parentAttr is None:
            return

        parent_tab_stops = parentAttr
        i = 0
        while i < parent_tab_stops.count:
            parent_tab_stop = parent_tab_stops[i]

            child_tab_stop_index = self.get_index_by_position(parent_tab_stop.position)
            if child_tab_stop_index >= 0:
                # Remove a child tab if a same tab exists in the base.
                child_tab_stop = self[child_tab_stop_index]
                if child_tab_stop.equals(parent_tab_stop):
                    self.remove_by_index(child_tab_stop_index)
            else:
                # If a tab exists in the base, but not in child, add a "clear" tab to the child.
                self.add(parent_tab_stop.position, TabAlignment.Clear, TabLeader.None_)
            i += 1

    @property
    def count(self) -> int:
        return self.__items.count

    def deep_clone_complex_attr(self) -> IComplexAttr:
        lhs = copy.copy(self)
        lhs.__items = SortedIntegerListGeneric()
        for i in range(self.count):
            lhs.__items.add(self.get_position_twips_by_index(i), self[i].clone())
        return lhs

    @overload
    def equals(self, rhs: TabStopCollection, /) -> bool: ...
    @overload
    def equals(self, obj: object, /) -> bool: ...
    def equals(self, rhs: TabStopCollection | object, /) -> bool:
        if rhs is None:
            return False
        if self is rhs:
            return True
        if not isinstance(rhs, TabStopCollection):
            return False

        other = rhs
        if self.__has_tolerances != other.__has_tolerances:
            return False

        if self.count != other.count:
            return False

        for i in range(self.count):
            if not self[i].equals(other[i]):
                return False

        return True

    def expand(self, parentAttr: IExpandableAttr) -> IExpandableAttr:
        if parentAttr is not None:
            dst_tab_stops = parentAttr.deep_clone_complex_attr()
        else:
            dst_tab_stops = TabStopCollection()

        dst_legacy_tab_stop_idx = dst_tab_stops.get_legacy_tab_stop_index()

        # Merge our tab stops into the parent tabstops.
        for i in range(self.count):
            src_tab_stop = self[i]

            # WORDSNET-23264 Override existing legacy TabStop instead of just adding a new one.
            if src_tab_stop.is_legacy_tab and dst_legacy_tab_stop_idx != -1:
                dst_tab_stops.remove_by_index(dst_legacy_tab_stop_idx)
                # We suppose there can be only one legacy TabStop in collection,
                # but lets advance the position just in case to ensure that.
                dst_legacy_tab_stop_idx = dst_tab_stops.count

            # Even if it is a "clear position" tab stop we need to add it to the resulting
            # collection (not delete a tab stop in the specific position) because the
            # output might be used in writing to a DOC file where this command is required.
            dst_tab_stops.add(src_tab_stop.clone())

        dst_tab_stops.remove_clearing_with_tolerance()
        return dst_tab_stops

    def get_bar_tab_positions(self) -> list[float]:
        bar_tab_count = 0
        for i in range(self.count):
            if self[i].alignment == TabAlignment.Bar:
                bar_tab_count += 1

        bar_tab_positions: list[float] = [0.0] * bar_tab_count
        bar_tab_idx = 0

        for tab_idx in range(self.count):
            if self[tab_idx].alignment == TabAlignment.Bar:
                bar_tab_positions[bar_tab_idx] = _to_single(self[tab_idx].position)
                bar_tab_idx += 1

        return bar_tab_positions

    def get_by_position_twips(self, positionTwips: int) -> TabStop:
        return self.__items[positionTwips]

    def get_hash_code(self) -> int:
        value = (self.__items.get_hash_code() * 397) & 0xFFFFFFFF
        value ^= int(self.__has_tolerances)
        return value - 0x100000000 if value >= 0x80000000 else value

    def get_index_by_position(self, position: float) -> int:
        return self.get_index_by_position_twips(convertutilcore.point_to_twip(position))

    def get_index_by_position_twips(self, positionTwips: int) -> int:
        return self.__items.index_of_key(positionTwips)

    def get_legacy_tab_stop_index(self) -> int:
        for i in range(self.count):
            if self[i].is_legacy_tab:
                return i
        return -1

    def get_position_by_index(self, index: int) -> float:
        return convertutilcore.twip_to_point(self.get_position_twips_by_index(index))

    def get_position_twips_by_index(self, index: int) -> int:
        return self.__items.get_key(index)

    @property
    def has_tolerances(self) -> bool:
        if self.__has_tolerances:
            return True

        for i in range(self.count):
            if self[i].tolerance_twips != 0:
                return True
        return False

    @has_tolerances.setter
    def has_tolerances(self, value: bool) -> None:
        self.__has_tolerances = value

    @property
    def is_inherited_complex_attr(self) -> bool:
        # This attribute is never inherited in our model.
        # It basically means if tab stops are defined on a style and you request tab stops on a paragraph,
        # you will get an empty collection of tab stops.
        return False

    @property
    def legacy_tab_stop(self) -> TabStop:
        legacy_tab_stop_index = self.get_legacy_tab_stop_index()

        return self[legacy_tab_stop_index] if legacy_tab_stop_index >= 0 else None

    def remove_by_index(self, index: int) -> None:
        self.notify_changing()
        self.__items.remove_at(index)

    def remove_by_position(self, position: float) -> None:
        self.remove_by_position_twips(convertutilcore.point_to_twip(position))

    def remove_by_position_twips(self, positionTwips: int) -> None:
        self.notify_changing()
        self.__items.remove(positionTwips)

    def remove_clear_tab_stops(self) -> None:
        self.notify_changing()
        for i in range(self.count - 1, -1, -1):
            if self[i].is_clear:
                self.remove_by_index(i)

    def remove_clearing_with_tolerance(self) -> None:
        if self.count == 0:
            return

        self.notify_changing()

        for i in range(self.count - 1, 0, -1):
            tab = self[i]
            prev_tab = self[i - 1]

            # Remove clear tab stop, if it is within 25 twips from the previous clear tab stop.
            if tab.is_clear and prev_tab.is_clear and (tab.position_twips - prev_tab.position_twips <= 25):
                self.remove_by_index(i)

    def __getitem__(self, index: int | float) -> TabStop:
        if isinstance(index, float):
            return self.get_by_position_twips(convertutilcore.point_to_twip(index))
        return self.__items.get_by_index(index)


from inspect import getattr_static as _static

TabStopCollection.add = _api.keywords(_static(TabStopCollection, 'add'), False, [['tabStop'], ['position', 'alignment', 'leader']])
TabStopCollection.equals = _api.keywords(_static(TabStopCollection, 'equals'), False, [['rhs'], ['obj']])
