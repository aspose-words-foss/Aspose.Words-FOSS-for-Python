from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.ole.forms2olecontrol import Forms2OleControl
    from aspose.words_foss.model.drawing.ole.forms2olecontrolcollection import Forms2OleControlCollection
    from aspose.words_foss.model.drawing.ole.forms2olecontroltype import Forms2OleControlType
    from aspose.words_foss.rw.ole.activex.forms2.tabstripcontrol import TabStripControl
    from aspose.words_foss.rw.ole.activex.forms2.tabstriptab import TabStripTab
else:
    Forms2OleControlType = _lazy_import(globals(), 'Forms2OleControlType', 'aspose.words_foss.model.drawing.ole.forms2olecontroltype', 'Forms2OleControlType')
    TabStripControl = _lazy_import(globals(), 'TabStripControl', 'aspose.words_foss.rw.ole.activex.forms2.tabstripcontrol', 'TabStripControl')
    TabStripTab = _lazy_import(globals(), 'TabStripTab', 'aspose.words_foss.rw.ole.activex.forms2.tabstriptab', 'TabStripTab')

if TYPE_CHECKING:
    from aspose.words_foss.rw.ole.activex.forms2.formcontrol import FormControl


class PageCollection:
    def __init__(self, source: Forms2OleControlCollection) -> None:
        self.__items: list[Forms2OleControl] = source.items

    def add(self, page: 'FormControl') -> 'FormControl':
        # MultiPage should have TabStrip control, that organizes tabs on it.
        tab_strip_control = self.get_tab_strip_control()
        if tab_strip_control is None:
            tab_strip_control = TabStripControl("")
            self.__items.append(tab_strip_control)

        # Add new tab.
        tab = TabStripTab(page.get_name())
        tab_strip_control.tabs.append(tab)

        # Add new page.
        self.__items.append(page)
        return page

    @property
    def count(self) -> int:
        count = 0
        for control in self.__items:
            if control.type_ == Forms2OleControlType.Form:
                count += 1

        return count

    def get_tab_strip_control(self) -> TabStripControl:
        for item in self.__items:
            if item.type_ == Forms2OleControlType.TabStrip:
                return item

        return None

    def index_of(self, page: 'FormControl') -> int:
        index = 0
        for control in self.__items:
            if control.type_ == Forms2OleControlType.Form:
                if control == page:
                    return index

                index += 1

        return -1

    def remove(self, page: 'FormControl') -> None:
        index = self.index_of(page)
        if index != -1:
            tab_strip_control = self.get_tab_strip_control()
            # If there are pages in the collection, then there must be a corresponding TabStripControl.
            del tab_strip_control.tabs[index]

            self.__items.remove(page)

    def __getitem__(self, index: int) -> 'FormControl':
        cur_index = -1
        for control in self.__items:
            if control.type_ == Forms2OleControlType.Form:
                cur_index += 1
                if cur_index == index:
                    return control

        return None