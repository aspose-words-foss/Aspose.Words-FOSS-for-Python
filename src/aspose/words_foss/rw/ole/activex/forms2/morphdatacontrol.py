from __future__ import annotations

from enum import IntFlag
from typing import overload

from aspose.words_foss.model.drawing.ole.forms2olecontrol import Forms2OleControl
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.ole.activex.forms2 import forms2attr
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from aspose.words_foss.rw.ole.activex.forms2.types.displaystyle import DisplayStyle
    from aspose.words_foss.rw.ole.activex.forms2.forms2prwriter import Forms2PrWriter
    from aspose.words_foss.rw.ole.activex.forms2.forms2textprops import Forms2TextProps
    from aspose.words_foss.rw.ole.activex.forms2.morphdatacontrolpr import MorphDataControlPr
else:
    forms2attr = _lazy_import(globals(), 'forms2attr', 'aspose.words_foss.rw.ole.activex.forms2', 'forms2attr')
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    BinaryWriter = _lazy_import(globals(), 'BinaryWriter', 'dotnet.encoding', 'BinaryWriter')
    DisplayStyle = _lazy_import(globals(), 'DisplayStyle', 'aspose.words_foss.rw.ole.activex.forms2.types.displaystyle', 'DisplayStyle')
    Forms2PrWriter = _lazy_import(globals(), 'Forms2PrWriter', 'aspose.words_foss.rw.ole.activex.forms2.forms2prwriter', 'Forms2PrWriter')
    Forms2TextProps = _lazy_import(globals(), 'Forms2TextProps', 'aspose.words_foss.rw.ole.activex.forms2.forms2textprops', 'Forms2TextProps')
    MorphDataControlPr = _lazy_import(globals(), 'MorphDataControlPr', 'aspose.words_foss.rw.ole.activex.forms2.morphdatacontrolpr', 'MorphDataControlPr')


class MorphDataControl(Forms2OleControl):
    class MorphDataPropMask1(IntFlag):
        VariousPropertyBits = 1
        BackColor = 2
        ForeColor = 4
        MaxLength = 8
        BorderStyle = 16
        ScrollBars = 32
        DisplayStyle = 64
        MousePointer = 128
        Size = 256
        PasswordChar = 512
        ListWidth = 1024
        BoundColumn = 2048
        TextColumn = 4096
        ColumnCount = 8192
        ListRows = 16384
        ColumnInfo = 32768
        MatchEntry = 65536
        ListStyle = 131072
        ShowDropButtonWhen = 262144
        UnusedBits1 = 524288
        DropButtonStyle = 1048576
        MultiSelect = 2097152
        Value = 4194304
        Caption = 8388608
        PicturePosition = 16777216
        BorderColor = 33554432
        SpecialEffect = 67108864
        MouseIcon = 134217728
        Picture = 268435456
        Accelerator = 536870912
        UnusedBits2 = 1073741824
        Reserved = 2147483648

    class MorphDataPropMask2(IntFlag):
        GroupName = 1

    def __init__(self, name: str) -> None:
        Forms2OleControl.__init__(self, name, MorphDataControlPr())

    @property
    def display_style(self) -> DisplayStyle:
        return DisplayStyle(self.Pr.fetch_attr(forms2attr.DisplayStyle))

    @display_style.setter
    def display_style(self, value: DisplayStyle) -> None:
        self.Pr.set_attr(forms2attr.DisplayStyle, value)

    @overload
    def read(self, reader: BinaryReader, /) -> None: ...
    @overload
    def read(self, storage: MemoryStorage, /) -> None: ...
    def read(self, reader: BinaryReader | MemoryStorage, /) -> None:
        if not isinstance(reader, BinaryReader):
            Forms2OleControl.read(self, reader)
            return

        from aspose.words_foss.rw.ole.activex.forms2.forms2prreader import Forms2PrReader

        version = reader.read_int_16()

        reader.read_int_16()  # cbMorphData
        flags1 = MorphDataControl.MorphDataPropMask1(reader.read_u_int_32())
        flags2 = MorphDataControl.MorphDataPropMask2(reader.read_u_int_32())

        pr_reader = Forms2PrReader(reader, self.Pr)
        pr_reader.Flags = int(flags1)

        pr_reader.read_data(int(MorphDataControl.MorphDataPropMask1.VariousPropertyBits), 4, forms2attr.VariousPropertyBits)
        pr_reader.read_data(int(MorphDataControl.MorphDataPropMask1.BackColor), 4, forms2attr.BackgroundColor)
        pr_reader.read_data(int(MorphDataControl.MorphDataPropMask1.ForeColor), 4, forms2attr.ForegroundColor)
        pr_reader.read_data(int(MorphDataControl.MorphDataPropMask1.MaxLength), 4, forms2attr.MaxLength)
        pr_reader.read_data(int(MorphDataControl.MorphDataPropMask1.BorderStyle), 1, forms2attr.BorderStyle)
        pr_reader.read_data(int(MorphDataControl.MorphDataPropMask1.ScrollBars), 1, forms2attr.ScrollBars)
        pr_reader.read_data(int(MorphDataControl.MorphDataPropMask1.DisplayStyle), 1, forms2attr.DisplayStyle)
        pr_reader.read_data(int(MorphDataControl.MorphDataPropMask1.MousePointer), 1, forms2attr.MousePointer)
        pr_reader.read_data(int(MorphDataControl.MorphDataPropMask1.PasswordChar), 2, forms2attr.PasswordChar)
        pr_reader.read_data(int(MorphDataControl.MorphDataPropMask1.ListWidth), 4, forms2attr.ListWidth)
        pr_reader.read_data(int(MorphDataControl.MorphDataPropMask1.BoundColumn), 2, forms2attr.BoundColumn)
        pr_reader.read_data(int(MorphDataControl.MorphDataPropMask1.TextColumn), 2, forms2attr.TextColumn)
        pr_reader.read_data(int(MorphDataControl.MorphDataPropMask1.ColumnCount), 2, forms2attr.ColumnCount)
        pr_reader.read_data(int(MorphDataControl.MorphDataPropMask1.ListRows), 2, forms2attr.ListRows)
        pr_reader.read_data(int(MorphDataControl.MorphDataPropMask1.ColumnInfo), 2, forms2attr.ColumnInfo)
        pr_reader.read_data(int(MorphDataControl.MorphDataPropMask1.MatchEntry), 1, forms2attr.MatchEntry)
        pr_reader.read_data(int(MorphDataControl.MorphDataPropMask1.ListStyle), 1, forms2attr.ListStyle)
        pr_reader.read_data(int(MorphDataControl.MorphDataPropMask1.ShowDropButtonWhen), 1, forms2attr.ShowDropButtonWhen)
        pr_reader.read_data(int(MorphDataControl.MorphDataPropMask1.DropButtonStyle), 1, forms2attr.DropButtonStyle)
        pr_reader.read_data(int(MorphDataControl.MorphDataPropMask1.MultiSelect), 1, forms2attr.MultiSelect)
        c_value = pr_reader.read_data(int(MorphDataControl.MorphDataPropMask1.Value), 4)
        c_caption = pr_reader.read_data(int(MorphDataControl.MorphDataPropMask1.Caption), 4)
        pr_reader.read_data(int(MorphDataControl.MorphDataPropMask1.PicturePosition), 4, forms2attr.PicturePosition)
        pr_reader.read_data(int(MorphDataControl.MorphDataPropMask1.BorderColor), 4, forms2attr.BorderColor)
        pr_reader.read_data(int(MorphDataControl.MorphDataPropMask1.SpecialEffect), 4, forms2attr.SpecialEffect)
        pr_reader.read_data(int(MorphDataControl.MorphDataPropMask1.MouseIcon), 2, forms2attr.MouseIcon)
        pr_reader.read_data(int(MorphDataControl.MorphDataPropMask1.Picture), 2, forms2attr.Picture)
        pr_reader.read_data(int(MorphDataControl.MorphDataPropMask1.Accelerator), 2, forms2attr.Accelerator)

        pr_reader.Flags = int(flags2)
        c_group_name = pr_reader.read_data(int(MorphDataControl.MorphDataPropMask2.GroupName), 4)

        # Extra block.
        pr_reader.Flags = int(flags1)
        pr_reader.read_bytes(int(MorphDataControl.MorphDataPropMask1.Size), 8, forms2attr.Size)
        pr_reader.read_string(int(MorphDataControl.MorphDataPropMask1.Value), c_value, forms2attr.Value)
        pr_reader.read_string(int(MorphDataControl.MorphDataPropMask1.Caption), c_caption, forms2attr.Caption)

        pr_reader.Flags = int(flags2)
        pr_reader.read_string(int(MorphDataControl.MorphDataPropMask2.GroupName), c_group_name, forms2attr.GroupName)

        pr_reader.read_padding(4)

        # Stream data.
        if (flags1 & MorphDataControl.MorphDataPropMask1.MouseIcon) != 0:
            pr_reader.read_guid_and_picture(forms2attr.MouseIcon)

        if (flags1 & MorphDataControl.MorphDataPropMask1.Picture) != 0:
            pr_reader.read_guid_and_picture(forms2attr.Picture)

        # TextProps.
        Forms2TextProps.read(reader, self.Pr)

    @overload
    def write(self, writer: BinaryWriter, /) -> int: ...
    @overload
    def write(self, storage: MemoryStorage, /) -> None: ...
    def write(self, writer: BinaryWriter | MemoryStorage, /) -> int | None:
        if not isinstance(writer, BinaryWriter):
            Forms2OleControl.write(self, writer)
            return None

        # (int) cast of a long: keeps the low 32 bits, signed.
        start_pos = ((writer.base_stream.tell() + 2**31) & 0xFFFFFFFF) - 2**31

        writer.write_int_16(self.Forms2Version)

        # The size of data and property flags will be written later.
        writer.seek(2, 1)  # cbMorphData, SeekOrigin.Current
        writer.seek(4, 1)  # MorphDataPropMask1, SeekOrigin.Current
        writer.seek(4, 1)  # MorphDataPropMask2, SeekOrigin.Current

        pr_writer = Forms2PrWriter(writer, self.Pr)
        # According to [MS-OFORMS] 2.2.5.2, Reserved bit MUST be set to 1 and MUST be ignored.
        flags1 = int(MorphDataControl.MorphDataPropMask1.Reserved)
        flags1 |= (int(MorphDataControl.MorphDataPropMask1.VariousPropertyBits) if pr_writer.write(forms2attr.VariousPropertyBits, 4) else 0)
        flags1 |= (int(MorphDataControl.MorphDataPropMask1.BackColor) if pr_writer.write(forms2attr.BackgroundColor, 4) else 0)
        flags1 |= (int(MorphDataControl.MorphDataPropMask1.ForeColor) if pr_writer.write(forms2attr.ForegroundColor, 4) else 0)
        flags1 |= (int(MorphDataControl.MorphDataPropMask1.MaxLength) if pr_writer.write(forms2attr.MaxLength, 4) else 0)
        flags1 |= (int(MorphDataControl.MorphDataPropMask1.BorderStyle) if pr_writer.write(forms2attr.BorderStyle, 1) else 0)
        flags1 |= (int(MorphDataControl.MorphDataPropMask1.ScrollBars) if pr_writer.write(forms2attr.ScrollBars, 1) else 0)
        flags1 |= (int(MorphDataControl.MorphDataPropMask1.DisplayStyle) if pr_writer.write(forms2attr.DisplayStyle, 1) else 0)
        flags1 |= (int(MorphDataControl.MorphDataPropMask1.MousePointer) if pr_writer.write(forms2attr.MousePointer, 1) else 0)
        flags1 |= (int(MorphDataControl.MorphDataPropMask1.PasswordChar) if pr_writer.write(forms2attr.PasswordChar, 2) else 0)
        flags1 |= (int(MorphDataControl.MorphDataPropMask1.ListWidth) if pr_writer.write(forms2attr.ListWidth, 4) else 0)
        flags1 |= (int(MorphDataControl.MorphDataPropMask1.BoundColumn) if pr_writer.write(forms2attr.BoundColumn, 2) else 0)
        flags1 |= (int(MorphDataControl.MorphDataPropMask1.TextColumn) if pr_writer.write(forms2attr.TextColumn, 2) else 0)
        flags1 |= (int(MorphDataControl.MorphDataPropMask1.ColumnCount) if pr_writer.write(forms2attr.ColumnCount, 2) else 0)
        flags1 |= (int(MorphDataControl.MorphDataPropMask1.ListRows) if pr_writer.write(forms2attr.ListRows, 2) else 0)
        flags1 |= (int(MorphDataControl.MorphDataPropMask1.ColumnInfo) if pr_writer.write(forms2attr.ColumnInfo, 2) else 0)
        flags1 |= (int(MorphDataControl.MorphDataPropMask1.MatchEntry) if pr_writer.write(forms2attr.MatchEntry, 1) else 0)
        flags1 |= (int(MorphDataControl.MorphDataPropMask1.ListStyle) if pr_writer.write(forms2attr.ListStyle, 1) else 0)
        flags1 |= (int(MorphDataControl.MorphDataPropMask1.ShowDropButtonWhen) if pr_writer.write(forms2attr.ShowDropButtonWhen, 1) else 0)
        flags1 |= (int(MorphDataControl.MorphDataPropMask1.DropButtonStyle) if pr_writer.write(forms2attr.DropButtonStyle, 1) else 0)
        flags1 |= (int(MorphDataControl.MorphDataPropMask1.MultiSelect) if pr_writer.write(forms2attr.MultiSelect, 1) else 0)

        value = pr_writer.write_count_of_bytes_with_compression_flag(self.value)
        caption = pr_writer.write_count_of_bytes_with_compression_flag(self.caption)

        flags1 |= (int(MorphDataControl.MorphDataPropMask1.PicturePosition) if pr_writer.write(forms2attr.PicturePosition, 4) else 0)
        flags1 |= (int(MorphDataControl.MorphDataPropMask1.BorderColor) if pr_writer.write(forms2attr.BorderColor, 4) else 0)
        flags1 |= (int(MorphDataControl.MorphDataPropMask1.SpecialEffect) if pr_writer.write(forms2attr.SpecialEffect, 4) else 0)
        flags1 |= (int(MorphDataControl.MorphDataPropMask1.MouseIcon) if pr_writer.write(forms2attr.MouseIcon, 2) else 0)
        flags1 |= (int(MorphDataControl.MorphDataPropMask1.Picture) if pr_writer.write(forms2attr.Picture, 2) else 0)
        flags1 |= (int(MorphDataControl.MorphDataPropMask1.Accelerator) if pr_writer.write(forms2attr.Accelerator, 2) else 0)
        group_name = pr_writer.write_count_of_bytes_with_compression_flag(self.group_name)

        # Write padding to the end, so the size of written data is divisible by 4.
        pr_writer.write_padding(4)

        # Extra block.
        flags1 |= (int(MorphDataControl.MorphDataPropMask1.Size) if pr_writer.write(forms2attr.Size, 8) else 0)

        flags1 |= (int(MorphDataControl.MorphDataPropMask1.Value) if pr_writer.write_bytes(value, 4) else 0)
        flags1 |= (int(MorphDataControl.MorphDataPropMask1.Caption) if pr_writer.write_bytes(caption, 4) else 0)

        flags2 = (int(MorphDataControl.MorphDataPropMask2.GroupName) if pr_writer.write_bytes(group_name, 4) else 0)

        # Write padding to the end, so the size of written data is divisible by 4.
        pr_writer.write_padding(4)

        # Write cbMorphData and PropMasks.
        pr_writer.write_data_size_and_prop_masks(start_pos, flags1, flags2)

        # Stream data.
        if (flags1 & MorphDataControl.MorphDataPropMask1.MouseIcon) != 0:
            pr_writer.write_guid_and_picture(self.mouse_icon)

        if (flags1 & MorphDataControl.MorphDataPropMask1.Picture) != 0:
            pr_writer.write_guid_and_picture(self.picture)

        # TextProps.
        Forms2TextProps.write(writer, self.Pr)

        return (writer.base_stream.tell() - start_pos) & 0xFFFFFFFF