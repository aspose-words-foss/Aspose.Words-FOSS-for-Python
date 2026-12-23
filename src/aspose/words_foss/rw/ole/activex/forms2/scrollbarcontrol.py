from __future__ import annotations

import os
from enum import IntFlag
from typing import overload

from aspose.words_foss.rw.ole.activex.forms2.scrollablecontrolbase import ScrollableControlBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.ole.activex.forms2 import forms2attr
    from aspose.words_foss.rw.ole.activex.forms2.types.clsidcacheindex import ClsidCacheIndex
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from aspose.words_foss.model.drawing.ole.forms2olecontrol import Forms2OleControl
    from aspose.words_foss.model.drawing.ole.forms2olecontroltype import Forms2OleControlType
    from aspose.words_foss.rw.ole.activex.forms2.forms2prwriter import Forms2PrWriter
    from aspose.words_foss.rw.ole.activex.forms2.types.formorientation import FormOrientation
    from aspose.words_foss.model.drawing.ole.olecontrol import OleControl
    from aspose.words_foss.rw.ole.activex.forms2.types.olesize import OleSize
    from aspose.words_foss.rw.ole.activex.forms2.types.proportionalthumb import ProportionalThumb
    from aspose.words_foss.rw.ole.activex.forms2.scrollbarcontrolpr import ScrollBarControlPr
else:
    forms2attr = _lazy_import(globals(), 'forms2attr', 'aspose.words_foss.rw.ole.activex.forms2', 'forms2attr')
    ClsidCacheIndex = _lazy_import(globals(), 'ClsidCacheIndex', 'aspose.words_foss.rw.ole.activex.forms2.types.clsidcacheindex', 'ClsidCacheIndex')
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    BinaryWriter = _lazy_import(globals(), 'BinaryWriter', 'dotnet.encoding', 'BinaryWriter')
    Forms2OleControl = _lazy_import(globals(), 'Forms2OleControl', 'aspose.words_foss.model.drawing.ole.forms2olecontrol', 'Forms2OleControl')
    Forms2OleControlType = _lazy_import(globals(), 'Forms2OleControlType', 'aspose.words_foss.model.drawing.ole.forms2olecontroltype', 'Forms2OleControlType')
    Forms2PrWriter = _lazy_import(globals(), 'Forms2PrWriter', 'aspose.words_foss.rw.ole.activex.forms2.forms2prwriter', 'Forms2PrWriter')
    FormOrientation = _lazy_import(globals(), 'FormOrientation', 'aspose.words_foss.rw.ole.activex.forms2.types.formorientation', 'FormOrientation')
    OleControl = _lazy_import(globals(), 'OleControl', 'aspose.words_foss.model.drawing.ole.olecontrol', 'OleControl')
    OleSize = _lazy_import(globals(), 'OleSize', 'aspose.words_foss.rw.ole.activex.forms2.types.olesize', 'OleSize')
    ProportionalThumb = _lazy_import(globals(), 'ProportionalThumb', 'aspose.words_foss.rw.ole.activex.forms2.types.proportionalthumb', 'ProportionalThumb')
    ScrollBarControlPr = _lazy_import(globals(), 'ScrollBarControlPr', 'aspose.words_foss.rw.ole.activex.forms2.scrollbarcontrolpr', 'ScrollBarControlPr')


class ScrollBarControl(ScrollableControlBase):

    class ScrollBarPropMask(IntFlag):
        ForeColor = 1
        BackColor = 2
        VariousPropertyBits = 4
        Size = 8
        MousePointer = 16
        Min = 32
        Max = 64
        Position = 128
        UnusedBits1 = 256
        PrevEnabled = 512
        NextEnabled = 1024
        SmallChange = 2048
        LargeChange = 4096
        Orientation = 8192
        ProportionalThumb = 16384
        Delay = 32768
        MouseIcon = 65536

    def __init__(self, name: str) -> None:
        super().__init__(name, ScrollBarControlPr())
        self.__default_size: OleSize = OleSize.from_points(13, 64)
        self.size = self.__default_size

    @property
    def clsid_cache_index(self) -> ClsidCacheIndex:
        return ClsidCacheIndex.ScrollBar

    @property
    def clsid_virtual(self) -> str:
        return OleControl._scroll_bar_control_clsid

    @property
    def orientation(self) -> FormOrientation:
        return FormOrientation(self.Pr.fetch_attr(forms2attr.Orientation))

    @orientation.setter
    def orientation(self, value: FormOrientation) -> None:
        self.Pr.set_attr(forms2attr.Orientation, value)

    @property
    def proportional_thumb(self) -> ProportionalThumb:
        return ProportionalThumb(self.Pr.fetch_attr(forms2attr.ProportionalThumb))

    @proportional_thumb.setter
    def proportional_thumb(self, value: ProportionalThumb) -> None:
        self.Pr.set_attr(forms2attr.ProportionalThumb, value)

    @overload
    def read(self, reader: BinaryReader, /) -> None: ...
    @overload
    def read(self, storage: MemoryStorage, /) -> None: ...
    def read(self, reader: BinaryReader | MemoryStorage, /) -> None:
        if not isinstance(reader, BinaryReader):
            Forms2OleControl.read(self, reader)
            return
        from aspose.words_foss.rw.ole.activex.forms2.forms2prreader import Forms2PrReader
        version = reader.read_u_int_16()
        reader.read_u_int_16()  # cbScrollBar
        flags = ScrollBarControl.ScrollBarPropMask(reader.read_u_int_32())
        pr_reader = Forms2PrReader(reader, self.Pr)
        pr_reader.Flags = int(flags)

        # Data block.
        pr_reader.read_data(int(ScrollBarControl.ScrollBarPropMask.ForeColor), 4, forms2attr.ForegroundColor)
        pr_reader.read_data(int(ScrollBarControl.ScrollBarPropMask.BackColor), 4, forms2attr.BackgroundColor)
        pr_reader.read_data(int(ScrollBarControl.ScrollBarPropMask.VariousPropertyBits), 4, forms2attr.VariousPropertyBits)

        pr_reader.read_data(int(ScrollBarControl.ScrollBarPropMask.MousePointer), 1, forms2attr.MousePointer)
        pr_reader.read_data(int(ScrollBarControl.ScrollBarPropMask.Min), 4, forms2attr.Min)
        pr_reader.read_data(int(ScrollBarControl.ScrollBarPropMask.Max), 4, forms2attr.Max)
        pr_reader.read_data(int(ScrollBarControl.ScrollBarPropMask.Position), 4, forms2attr.Position)
        pr_reader.read_data(int(ScrollBarControl.ScrollBarPropMask.PrevEnabled), 4, forms2attr.PrevEnabled)
        pr_reader.read_data(int(ScrollBarControl.ScrollBarPropMask.NextEnabled), 4, forms2attr.NextEnabled)
        pr_reader.read_data(int(ScrollBarControl.ScrollBarPropMask.SmallChange), 4, forms2attr.SmallChange)
        pr_reader.read_data(int(ScrollBarControl.ScrollBarPropMask.LargeChange), 4, forms2attr.LargeChange)
        pr_reader.read_data(int(ScrollBarControl.ScrollBarPropMask.Orientation), 4, forms2attr.Orientation)
        pr_reader.read_data(int(ScrollBarControl.ScrollBarPropMask.ProportionalThumb), 2, forms2attr.ProportionalThumb)
        pr_reader.read_data(int(ScrollBarControl.ScrollBarPropMask.Delay), 2, forms2attr.Delay)
        pr_reader.read_data(int(ScrollBarControl.ScrollBarPropMask.MouseIcon), 2, forms2attr.MouseIcon)

        # Extra block
        pr_reader.read_bytes(int(flags & ScrollBarControl.ScrollBarPropMask.Size), 8, forms2attr.Size)

        # Stream data.
        if (flags & ScrollBarControl.ScrollBarPropMask.MouseIcon) != 0:
            pr_reader.read_guid_and_picture(forms2attr.MouseIcon)

    @property
    def type_(self) -> Forms2OleControlType:
        return Forms2OleControlType.ScrollBar

    @overload
    def write(self, writer: BinaryWriter, /) -> int: ...
    @overload
    def write(self, storage: MemoryStorage, /) -> None: ...
    def write(self, writer: BinaryWriter | MemoryStorage, /) -> int | None:
        if not isinstance(writer, BinaryWriter):
            return Forms2OleControl.write(self, writer)
        start_pos = ((writer.base_stream.tell() + 2**31) & 0xFFFFFFFF) - 2**31
        writer.write_u_int_16(Forms2OleControl.Forms2Version)

        # The size of data and property flags will be written later.
        writer.seek(2, os.SEEK_CUR)  # cbScrollBar
        writer.seek(4, os.SEEK_CUR)  # PropMask

        pr_writer = Forms2PrWriter(writer, self.Pr)

        flags = 0
        flags |= int(ScrollBarControl.ScrollBarPropMask.ForeColor) if pr_writer.write(forms2attr.ForegroundColor, 4) else 0
        flags |= int(ScrollBarControl.ScrollBarPropMask.BackColor) if pr_writer.write(forms2attr.BackgroundColor, 4) else 0
        flags |= int(ScrollBarControl.ScrollBarPropMask.VariousPropertyBits) if pr_writer.write(forms2attr.VariousPropertyBits, 4) else 0
        flags |= int(ScrollBarControl.ScrollBarPropMask.MousePointer) if pr_writer.write(forms2attr.MousePointer, 1) else 0
        flags |= int(ScrollBarControl.ScrollBarPropMask.Min) if pr_writer.write(forms2attr.Min, 4) else 0
        flags |= int(ScrollBarControl.ScrollBarPropMask.Max) if pr_writer.write(forms2attr.Max, 4) else 0
        flags |= int(ScrollBarControl.ScrollBarPropMask.Position) if pr_writer.write(forms2attr.Position, 4) else 0
        flags |= int(ScrollBarControl.ScrollBarPropMask.PrevEnabled) if pr_writer.write(forms2attr.PrevEnabled, 4) else 0
        flags |= int(ScrollBarControl.ScrollBarPropMask.NextEnabled) if pr_writer.write(forms2attr.NextEnabled, 4) else 0
        flags |= int(ScrollBarControl.ScrollBarPropMask.SmallChange) if pr_writer.write(forms2attr.SmallChange, 4) else 0
        flags |= int(ScrollBarControl.ScrollBarPropMask.LargeChange) if pr_writer.write(forms2attr.LargeChange, 4) else 0
        flags |= int(ScrollBarControl.ScrollBarPropMask.Orientation) if pr_writer.write(forms2attr.Orientation, 4) else 0
        flags |= int(ScrollBarControl.ScrollBarPropMask.ProportionalThumb) if pr_writer.write(forms2attr.ProportionalThumb, 2) else 0
        flags |= int(ScrollBarControl.ScrollBarPropMask.Delay) if pr_writer.write(forms2attr.Delay, 4) else 0
        flags |= int(ScrollBarControl.ScrollBarPropMask.MouseIcon) if pr_writer.write(forms2attr.MouseIcon, 2) else 0

        # Write padding to the end, so the size of written data is divisible by 4.
        pr_writer.write_padding(4)

        # Extra block.
        flags |= int(ScrollBarControl.ScrollBarPropMask.Size) if pr_writer.write(forms2attr.Size, 8) else 0

        # Write padding to the end, so the size of written data is divisible by 4.
        pr_writer.write_padding(4)

        # Write cbScrollBar and PropMask.
        pr_writer.write_data_size_and_prop_mask(start_pos, flags)

        # Stream data.
        if (ScrollBarControl.ScrollBarPropMask(flags) & ScrollBarControl.ScrollBarPropMask.MouseIcon) != 0:
            pr_writer.write_guid_and_picture(self.mouse_icon)

        return (writer.base_stream.tell() - start_pos) & 0xFFFFFFFF