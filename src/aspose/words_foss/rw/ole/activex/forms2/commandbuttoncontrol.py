from __future__ import annotations

import os
from enum import IntFlag
from typing import overload

from aspose.words_foss.model.drawing.ole.forms2olecontrol import Forms2OleControl
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.ole.activex.forms2 import forms2attr
    from aspose.words_foss.rw.ole.activex.forms2.types.clsidcacheindex import ClsidCacheIndex
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from aspose.words_foss.rw.ole.activex.forms2.types.fonteffects import FontEffects
    from aspose.words_foss.model.drawing.ole.forms2olecontroltype import Forms2OleControlType
    from aspose.words_foss.rw.ole.activex.forms2.forms2prwriter import Forms2PrWriter
    from aspose.words_foss.rw.ole.activex.forms2.forms2textprops import Forms2TextProps
    from aspose.words_foss.rw.ole.activex.forms2.types.olesize import OleSize
    from aspose.words_foss.rw.ole.activex.forms2.types.paragraphalign import ParagraphAlign
else:
    forms2attr = _lazy_import(globals(), 'forms2attr', 'aspose.words_foss.rw.ole.activex.forms2', 'forms2attr')
    ClsidCacheIndex = _lazy_import(globals(), 'ClsidCacheIndex', 'aspose.words_foss.rw.ole.activex.forms2.types.clsidcacheindex', 'ClsidCacheIndex')
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    BinaryWriter = _lazy_import(globals(), 'BinaryWriter', 'dotnet.encoding', 'BinaryWriter')
    FontEffects = _lazy_import(globals(), 'FontEffects', 'aspose.words_foss.rw.ole.activex.forms2.types.fonteffects', 'FontEffects')
    Forms2OleControlType = _lazy_import(globals(), 'Forms2OleControlType', 'aspose.words_foss.model.drawing.ole.forms2olecontroltype', 'Forms2OleControlType')
    Forms2PrWriter = _lazy_import(globals(), 'Forms2PrWriter', 'aspose.words_foss.rw.ole.activex.forms2.forms2prwriter', 'Forms2PrWriter')
    Forms2TextProps = _lazy_import(globals(), 'Forms2TextProps', 'aspose.words_foss.rw.ole.activex.forms2.forms2textprops', 'Forms2TextProps')
    OleSize = _lazy_import(globals(), 'OleSize', 'aspose.words_foss.rw.ole.activex.forms2.types.olesize', 'OleSize')
    ParagraphAlign = _lazy_import(globals(), 'ParagraphAlign', 'aspose.words_foss.rw.ole.activex.forms2.types.paragraphalign', 'ParagraphAlign')


class CommandButtonControl(Forms2OleControl):
    class CommandButtonPropMask(IntFlag):
        ForeColor = 1
        BackColor = 2
        VariousPropertyBits = 4
        Caption = 8
        PicturePosition = 16
        Size = 32
        MousePointer = 64
        Picture = 128
        Accelerator = 256
        TakeFocusOnClick = 512
        MouseIcon = 1024

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, name: str, /) -> None: ...
    def __init__(self, name: str = ..., /) -> None:
        is_public = name is ...
        if is_public:
            name = "CommandButton"
        super().__init__(name)
        self.__default_size: OleSize = OleSize.from_points(72, 24)
        self.size = self.__default_size
        if is_public:
            self.paragraph_align = ParagraphAlign.Center

    @property
    def clsid_cache_index(self) -> ClsidCacheIndex:
        return ClsidCacheIndex.CommandButton

    @property
    def clsid_virtual(self) -> str:
        return self._command_button_control_clsid

    @property
    def font_effects(self) -> FontEffects:
        return FontEffects(self.Pr.fetch_attr(forms2attr.FontEffects))

    @font_effects.setter
    def font_effects(self, value: FontEffects) -> None:
        self.Pr.set_attr(forms2attr.FontEffects, value)

    @property
    def font_height(self) -> int:
        return int(self.Pr.fetch_attr(forms2attr.FontHeight))

    @font_height.setter
    def font_height(self, value: int) -> None:
        self.Pr.set_attr(forms2attr.FontHeight, value)

    @property
    def font_name(self) -> str:
        return self.Pr.fetch_attr(forms2attr.FontName)

    @font_name.setter
    def font_name(self, value: str) -> None:
        self.Pr.set_attr(forms2attr.FontName, value)

    @property
    def paragraph_align(self) -> ParagraphAlign:
        return ParagraphAlign(self.Pr.fetch_attr(forms2attr.ParagraphAlign))

    @paragraph_align.setter
    def paragraph_align(self, value: ParagraphAlign) -> None:
        self.Pr.set_attr(forms2attr.ParagraphAlign, value)

    @overload
    def read(self, reader: BinaryReader, /) -> None: ...
    @overload
    def read(self, storage: MemoryStorage, /) -> None: ...
    def read(self, reader: BinaryReader | MemoryStorage, /) -> None:
        if not isinstance(reader, BinaryReader):
            Forms2OleControl.read(self, reader)
            return
        from aspose.words_foss.rw.ole.activex.forms2.forms2prreader import Forms2PrReader

        mask = CommandButtonControl.CommandButtonPropMask
        version = reader.read_u_int_16()

        reader.read_u_int_16()  # cbCommandButton
        flags = mask(reader.read_u_int_32())

        pr_reader = Forms2PrReader(reader, self.Pr)
        pr_reader.Flags = int(flags)

        # Data block.
        pr_reader.read_data(int(mask.ForeColor), 4, forms2attr.ForegroundColor)
        pr_reader.read_data(int(mask.BackColor), 4, forms2attr.BackgroundColor)
        pr_reader.read_data(int(mask.VariousPropertyBits), 4, forms2attr.VariousPropertyBits)
        c_caption = pr_reader.read_data(int(mask.Caption), 4)
        pr_reader.read_data(int(mask.PicturePosition), 4, forms2attr.PicturePosition)
        pr_reader.read_data(int(mask.MousePointer), 1, forms2attr.MousePointer)
        pr_reader.read_data(int(mask.Picture), 2, forms2attr.Picture)
        pr_reader.read_data(int(mask.Accelerator), 2, forms2attr.Accelerator)
        pr_reader.read_data(int(mask.MouseIcon), 2, forms2attr.MouseIcon)

        self.Pr.set_attr_if_not_default(
            forms2attr.TakeFocusOnClick, (flags & mask.TakeFocusOnClick) == 0
        )

        # Extra block.
        pr_reader.read_string(int(mask.Caption), c_caption, forms2attr.Caption)
        pr_reader.read_bytes(int(mask.Size), 8, forms2attr.Size)

        pr_reader.read_padding(4)

        # Stream data.
        if (flags & mask.Picture) != 0:
            pr_reader.read_guid_and_picture(forms2attr.Picture)
        if (flags & mask.MouseIcon) != 0:
            pr_reader.read_guid_and_picture(forms2attr.MouseIcon)

        # Text props.
        Forms2TextProps.read(reader, self.Pr)

    @property
    def type_(self) -> Forms2OleControlType:
        return Forms2OleControlType.CommandButton

    @overload
    def write(self, writer: BinaryWriter, /) -> int: ...
    @overload
    def write(self, storage: MemoryStorage, /) -> None: ...
    def write(self, writer: BinaryWriter | MemoryStorage, /) -> int | None:
        if not isinstance(writer, BinaryWriter):
            Forms2OleControl.write(self, writer)
            return None

        mask = CommandButtonControl.CommandButtonPropMask
        # (int) cast of the stream position keeps the low 32 bits.
        start_pos = ((writer.base_stream.tell() + 2**31) & 0xFFFFFFFF) - 2**31

        writer.write_u_int_16(self.Forms2Version)

        # The size of data and property flags will be written later.
        writer.seek(2, os.SEEK_CUR)  # cbCommandButton
        writer.seek(4, os.SEEK_CUR)  # PropMask

        pr_writer = Forms2PrWriter(writer, self.Pr)

        flags = 0
        if pr_writer.write(forms2attr.ForegroundColor, 4):
            flags |= int(mask.ForeColor)
        if pr_writer.write(forms2attr.BackgroundColor, 4):
            flags |= int(mask.BackColor)
        if pr_writer.write(forms2attr.VariousPropertyBits, 4):
            flags |= int(mask.VariousPropertyBits)

        caption = pr_writer.write_count_of_bytes_with_compression_flag(self.caption)

        if pr_writer.write(forms2attr.PicturePosition, 4):
            flags |= int(mask.PicturePosition)
        if pr_writer.write(forms2attr.MousePointer, 1):
            flags |= int(mask.MousePointer)
        if pr_writer.write(forms2attr.Picture, 2):
            flags |= int(mask.Picture)
        if pr_writer.write(forms2attr.Accelerator, 2):
            flags |= int(mask.Accelerator)
        if pr_writer.write(forms2attr.MouseIcon, 2):
            flags |= int(mask.MouseIcon)

        if not self.Pr.is_default_value(forms2attr.TakeFocusOnClick):
            flags |= int(mask.TakeFocusOnClick)

        # Write padding to the end, so the size of written data is divisible by 4.
        pr_writer.write_padding(4)

        # Extra data block.
        if pr_writer.write_bytes(caption, 4):
            flags |= int(mask.Caption)
        if pr_writer.write(forms2attr.Size, 8):
            flags |= int(mask.Size)

        # Write padding to the end, so the size of written data is divisible by 4.
        pr_writer.write_padding(4)

        # Write cbLabel and PropMask.
        pr_writer.write_data_size_and_prop_mask(start_pos, flags)

        # Stream data.
        if (mask(flags) & mask.Picture) != 0:
            pr_writer.write_guid_and_picture(self.picture)
        if (mask(flags) & mask.MouseIcon) != 0:
            pr_writer.write_guid_and_picture(self.mouse_icon)

        # Text props.
        Forms2TextProps.write(writer, self.Pr)

        return (writer.base_stream.tell() - start_pos) & 0xFFFFFFFF

    type = type_


from inspect import getattr_static as _static

CommandButtonControl.__init__ = _api.keywords(_static(CommandButtonControl, '__init__'), False, [[], ['name']])
