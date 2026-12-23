from __future__ import annotations

import os
from enum import IntFlag
from typing import overload

from aspose.words_foss.model.drawing.ole.forms2olecontrol import Forms2OleControl
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.ole.activex.forms2 import forms2attr
    from aspose.words_foss.model.drawing.ole import olecontrol
    from aspose.foundation.base import mathutil
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.ole.activex.forms2.types.clsidcacheindex import ClsidCacheIndex
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from aspose.words_foss.model.drawing.ole.forms2olecontroltype import Forms2OleControlType
    from aspose.words_foss.rw.ole.activex.forms2.forms2prwriter import Forms2PrWriter
    from aspose.words_foss.rw.ole.activex.forms2.forms2textprops import Forms2TextProps
    from aspose.words_foss.rw.ole.activex.forms2.types.olesize import OleSize
    from aspose.words_foss.rw.ole.activex.forms2.types.tabflag import TabFlag
    from aspose.words_foss.rw.ole.activex.forms2.tabstriptab import TabStripTab
else:
    forms2attr = _lazy_import(globals(), 'forms2attr', 'aspose.words_foss.rw.ole.activex.forms2', 'forms2attr')
    olecontrol = _lazy_import(globals(), 'olecontrol', 'aspose.words_foss.model.drawing.ole', 'olecontrol')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    ClsidCacheIndex = _lazy_import(globals(), 'ClsidCacheIndex', 'aspose.words_foss.rw.ole.activex.forms2.types.clsidcacheindex', 'ClsidCacheIndex')
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    BinaryWriter = _lazy_import(globals(), 'BinaryWriter', 'dotnet.encoding', 'BinaryWriter')
    Forms2OleControlType = _lazy_import(globals(), 'Forms2OleControlType', 'aspose.words_foss.model.drawing.ole.forms2olecontroltype', 'Forms2OleControlType')
    Forms2PrWriter = _lazy_import(globals(), 'Forms2PrWriter', 'aspose.words_foss.rw.ole.activex.forms2.forms2prwriter', 'Forms2PrWriter')
    Forms2TextProps = _lazy_import(globals(), 'Forms2TextProps', 'aspose.words_foss.rw.ole.activex.forms2.forms2textprops', 'Forms2TextProps')
    OleSize = _lazy_import(globals(), 'OleSize', 'aspose.words_foss.rw.ole.activex.forms2.types.olesize', 'OleSize')
    TabFlag = _lazy_import(globals(), 'TabFlag', 'aspose.words_foss.rw.ole.activex.forms2.types.tabflag', 'TabFlag')
    TabStripTab = _lazy_import(globals(), 'TabStripTab', 'aspose.words_foss.rw.ole.activex.forms2.tabstriptab', 'TabStripTab')


class TabStripControl(Forms2OleControl):

    class TabStripPropMask(IntFlag):
        ListIndex = 1
        BackColor = 2
        ForeColor = 4
        Unused1 = 8
        Size = 16
        Items = 32
        MousePointer = 64
        Unused2 = 128
        TabOrientation = 256
        TabStyle = 512
        MultiRow = 1024
        TabFixedWidth = 2048
        TabFixedHeight = 4096
        Tooltips = 8192
        Unused3 = 16384
        TipStrings = 32768
        Unused4 = 65536
        Names = 131072
        VariousPropertyBits = 262144
        NewVersion = 524288
        TabsAllocated = 1048576
        Tags = 2097152
        TabData = 4194304
        Accelerator = 8388608
        MouseIcon = 16777216

    def __init__(self, name: str) -> None:
        super().__init__(name)
        self.__tabs: list[TabStripTab] = []
        self.__default_size: OleSize = OleSize.from_points(144, 108)
        self.size = self.__default_size
        self.Pr[forms2attr.ListIndex] = 0

    @property
    def accelerators(self) -> list[str]:
        accelerators: list[str] = []
        for tab in self.__tabs:
            accelerator = tab.accelerator if tab.accelerator and ord(tab.accelerator) > 0 else ""
            accelerators.append(accelerator)
        return accelerators

    def add_tabs(self, captions: list[str], tips: list[str], names: list[str], tags: list[str], accelerators: list[str]) -> None:
        tabs_count = mathutil.max([len(captions), len(tips), len(names), len(tags), len(accelerators)])
        for i in range(tabs_count):
            self.__tabs.append(TabStripTab(""))

            if i < len(captions):
                self.__tabs[i].caption = captions[i]

            if i < len(tips):
                self.__tabs[i].tip = tips[i]

            if i < len(names):
                self.__tabs[i].name = names[i]

            if i < len(tags):
                self.__tabs[i].tag = tags[i]

            if i < len(accelerators):
                self.__tabs[i].accelerator = accelerators[i][0] if stringutil.has_chars(accelerators[i]) else "\x00"

    @property
    def clsid_cache_index(self) -> ClsidCacheIndex:
        return ClsidCacheIndex.TabStrip

    @property
    def clsid_virtual(self) -> str:
        return olecontrol.OleControl._tab_strip_control_clsid

    @property
    def items(self) -> list[str]:
        captions: list[str] = []
        for tab in self.__tabs:
            captions.append(tab.caption)
        return captions

    @property
    def list_index(self) -> int:
        return int(self.Pr.fetch_attr(forms2attr.ListIndex))

    @property
    def names(self) -> list[str]:
        names: list[str] = []
        for tab in self.__tabs:
            names.append(tab.name)
        return names

    @overload
    def read(self, reader: BinaryReader, /) -> None: ...
    @overload
    def read(self, storage: MemoryStorage, /) -> None: ...
    def read(self, reader: BinaryReader | MemoryStorage, /) -> None:
        if not isinstance(reader, BinaryReader):
            Forms2OleControl.read(self, reader)
            return

        from aspose.words_foss.rw.ole.activex.forms2.forms2prreader import Forms2PrReader

        prop_mask = TabStripControl.TabStripPropMask

        version = reader.read_u_int_16()

        reader.read_u_int_16()  # cbTabStrip
        flags = prop_mask(reader.read_u_int_32())

        pr_reader = Forms2PrReader(reader, self.Pr)
        pr_reader.Flags = int(flags)

        # Data block.
        pr_reader.read_data(int(prop_mask.ListIndex), 4, forms2attr.ListIndex)
        pr_reader.read_data(int(prop_mask.BackColor), 4, forms2attr.BackgroundColor)
        pr_reader.read_data(int(prop_mask.ForeColor), 4, forms2attr.ForegroundColor)
        items_size = pr_reader.read_data(int(prop_mask.Items), 4)
        pr_reader.read_data(int(prop_mask.MousePointer), 1, forms2attr.MousePointer)
        pr_reader.read_data(int(prop_mask.TabOrientation), 4, forms2attr.TabOrienation)
        pr_reader.read_data(int(prop_mask.TabStyle), 4, forms2attr.TabStyle)
        pr_reader.read_data(int(prop_mask.TabFixedWidth), 4, forms2attr.TabFixedWidth)
        pr_reader.read_data(int(prop_mask.TabFixedHeight), 4, forms2attr.TabFixedHeight)

        tips_size = pr_reader.read_data(int(prop_mask.TipStrings), 4)
        names_size = pr_reader.read_data(int(prop_mask.Names), 4)

        pr_reader.read_data(int(prop_mask.VariousPropertyBits), 4, forms2attr.VariousPropertyBits)

        pr_reader.read_data(int(prop_mask.TabsAllocated), 4, forms2attr.TabsAllocated)
        tags_size = pr_reader.read_data(int(prop_mask.Tags), 4)
        pr_reader.read_data(int(prop_mask.TabData), 4, forms2attr.TabData)
        accels_size = pr_reader.read_data(int(prop_mask.Accelerator), 4)
        pr_reader.read_data(int(prop_mask.MouseIcon), 2, forms2attr.MouseIcon)

        self.Pr.set_attr(forms2attr.MultiRow, (flags & prop_mask.MultiRow) != 0)
        self.Pr.set_attr(forms2attr.NewVersion, prop_mask.NewVersion != 0)

        # Extra block.
        pr_reader.read_bytes(int(prop_mask.Size), 8, forms2attr.Size)

        captions = pr_reader.read_string_array(int(prop_mask.Items), items_size)
        tips = pr_reader.read_string_array(int(prop_mask.TipStrings), tips_size)
        names = pr_reader.read_string_array(int(prop_mask.Names), names_size)
        tags = pr_reader.read_string_array(int(prop_mask.Tags), tags_size)
        accelerators = pr_reader.read_string_array(int(prop_mask.Accelerator), accels_size)

        self.add_tabs(captions, tips, names, tags, accelerators)

        # Stream data.
        if (flags & prop_mask.MouseIcon) != 0:
            pr_reader.read_guid_and_picture(forms2attr.MouseIcon)

        # TextProps.
        Forms2TextProps.read(reader, self.Pr)

        # TabFlag data.
        tab_data = int(self.Pr.fetch_attr(forms2attr.TabData))
        for i in range(tab_data):
            # If Tabs less then tabData, then create missed ones.
            if i >= len(self.__tabs):
                self.__tabs.append(TabStripTab(""))

            self.__tabs[i].tab_flag = TabFlag(pr_reader.read_data(int(prop_mask.TabData), 4))

    @property
    def tabs(self) -> list[TabStripTab]:
        return self.__tabs

    @property
    def tags(self) -> list[str]:
        tags: list[str] = []
        for tab in self.__tabs:
            tags.append(tab.tag)
        return tags

    @property
    def tips(self) -> list[str]:
        tips: list[str] = []
        for tab in self.__tabs:
            tips.append(tab.tip)
        return tips

    @property
    def type_(self) -> Forms2OleControlType:
        return Forms2OleControlType.TabStrip

    @overload
    def write(self, writer: BinaryWriter, /) -> int: ...
    @overload
    def write(self, storage: MemoryStorage, /) -> None: ...
    def write(self, writer: BinaryWriter | MemoryStorage, /) -> int | None:
        if not isinstance(writer, BinaryWriter):
            Forms2OleControl.write(self, writer)
            return None

        prop_mask = TabStripControl.TabStripPropMask

        start_pos = int(writer.base_stream.tell())

        # Update [MS-OFORMS] 2.5.81 TabData.
        self.Pr.set_attr(forms2attr.TabData, len(self.__tabs))

        writer.write_u_int_16(Forms2OleControl.Forms2Version)

        # The size of data and property flags will be written later.
        writer.seek(2, os.SEEK_CUR)  # cbTabStrip
        writer.seek(4, os.SEEK_CUR)  # TabStripPropMask

        pr_writer = Forms2PrWriter(writer, self.Pr)
        # According to [MS-OFORMS] 2.2.9.1 TabStripControl, fSize and fNewVersion MUST be set to 1.
        flags = prop_mask.Size | prop_mask.NewVersion
        if pr_writer.write(forms2attr.ListIndex, 4):
            flags |= prop_mask.ListIndex
        if pr_writer.write(forms2attr.BackgroundColor, 4):
            flags |= prop_mask.BackColor
        if pr_writer.write(forms2attr.ForegroundColor, 4):
            flags |= prop_mask.ForeColor
        items, size = Forms2PrWriter.get_bytes(self.items)
        if size > 0:
            pr_writer.write(size)
        if pr_writer.write(forms2attr.MousePointer, 1):
            flags |= prop_mask.MousePointer
        if pr_writer.write(forms2attr.TabOrienation, 4):
            flags |= prop_mask.TabOrientation
        if pr_writer.write(forms2attr.TabStyle, 4):
            flags |= prop_mask.TabStyle
        if pr_writer.write(forms2attr.TabFixedWidth, 4):
            flags |= prop_mask.TabFixedWidth
        if pr_writer.write(forms2attr.TabFixedHeight, 4):
            flags |= prop_mask.TabFixedHeight
        tips, size = Forms2PrWriter.get_bytes(self.tips)
        if size > 0:
            pr_writer.write(size)
        names, size = Forms2PrWriter.get_bytes(self.names)
        if size > 0:
            pr_writer.write(size)
        if pr_writer.write(forms2attr.VariousPropertyBits, 4):
            flags |= prop_mask.VariousPropertyBits
        if pr_writer.write(forms2attr.TabsAllocated, 4):
            flags |= prop_mask.TabsAllocated
        tags, size = Forms2PrWriter.get_bytes(self.tags)
        if size > 0:
            pr_writer.write(size)
        if pr_writer.write(forms2attr.TabData, 4):
            flags |= prop_mask.TabData
        accelerators, size = Forms2PrWriter.get_bytes(self.accelerators)
        if size > 0:
            pr_writer.write(size)
        if pr_writer.write(forms2attr.MouseIcon, 2):
            flags |= prop_mask.MouseIcon

        # Specifies whether the value of the MultiRow property is NOT the file format default.
        if not self.Pr.is_default_value(forms2attr.MultiRow):
            flags |= prop_mask.MultiRow

        # Write padding to the end, so the size of written data is divisible by 4.
        pr_writer.write_padding(4)

        # Extra block.
        if pr_writer.write(forms2attr.Size, 8):
            flags |= prop_mask.Size

        if pr_writer.write_bytes(items):
            flags |= prop_mask.Items
        if pr_writer.write_bytes(tips):
            flags |= prop_mask.TipStrings
        if pr_writer.write_bytes(names):
            flags |= prop_mask.Names
        if pr_writer.write_bytes(tags):
            flags |= prop_mask.Tags
        if pr_writer.write_bytes(accelerators):
            flags |= prop_mask.Accelerator

        # Write padding to the end, so the size of written data is divisible by 4.
        pr_writer.write_padding(4)

        # Write cbTabStrip and TabStripPropMask.
        pr_writer.write_data_size_and_prop_mask(start_pos, int(flags))

        # Stream data.
        if (flags & prop_mask.MouseIcon) != 0:
            pr_writer.write_guid_and_picture(self.mouse_icon)

        # TextProps.
        Forms2TextProps.write(writer, self.Pr)

        # TabFlag data.
        for tab in self.__tabs:
            pr_writer.write(int(tab.tab_flag))

        return writer.base_stream.tell() - start_pos