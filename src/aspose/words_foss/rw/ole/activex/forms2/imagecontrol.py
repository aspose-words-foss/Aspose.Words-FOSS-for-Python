from __future__ import annotations

import os
from enum import IntFlag
from typing import overload

from aspose.words_foss.model.drawing.ole.forms2olecontrol import Forms2OleControl
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.ole.activex.forms2 import forms2attr
    from aspose.words_foss.rw.ole.activex.forms2.types.clsidcacheindex import ClsidCacheIndex
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from aspose.words_foss.model.drawing.ole.forms2olecontroltype import Forms2OleControlType
    from aspose.words_foss.rw.ole.activex.forms2.forms2prwriter import Forms2PrWriter
    from aspose.words_foss.rw.ole.activex.forms2.imagecontrolpr import ImageControlPr
    from aspose.words_foss.model.drawing.ole.olecontrol import OleControl
    from aspose.words_foss.rw.ole.activex.forms2.types.olesize import OleSize
    from aspose.words_foss.rw.ole.activex.forms2.types.picturealignment import PictureAlignment
    from aspose.words_foss.rw.ole.activex.forms2.types.picturesizemode import PictureSizeMode
else:
    forms2attr = _lazy_import(globals(), 'forms2attr', 'aspose.words_foss.rw.ole.activex.forms2', 'forms2attr')
    ClsidCacheIndex = _lazy_import(globals(), 'ClsidCacheIndex', 'aspose.words_foss.rw.ole.activex.forms2.types.clsidcacheindex', 'ClsidCacheIndex')
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    BinaryWriter = _lazy_import(globals(), 'BinaryWriter', 'dotnet.encoding', 'BinaryWriter')
    Forms2OleControlType = _lazy_import(globals(), 'Forms2OleControlType', 'aspose.words_foss.model.drawing.ole.forms2olecontroltype', 'Forms2OleControlType')
    Forms2PrWriter = _lazy_import(globals(), 'Forms2PrWriter', 'aspose.words_foss.rw.ole.activex.forms2.forms2prwriter', 'Forms2PrWriter')
    ImageControlPr = _lazy_import(globals(), 'ImageControlPr', 'aspose.words_foss.rw.ole.activex.forms2.imagecontrolpr', 'ImageControlPr')
    OleControl = _lazy_import(globals(), 'OleControl', 'aspose.words_foss.model.drawing.ole.olecontrol', 'OleControl')
    OleSize = _lazy_import(globals(), 'OleSize', 'aspose.words_foss.rw.ole.activex.forms2.types.olesize', 'OleSize')
    PictureAlignment = _lazy_import(globals(), 'PictureAlignment', 'aspose.words_foss.rw.ole.activex.forms2.types.picturealignment', 'PictureAlignment')
    PictureSizeMode = _lazy_import(globals(), 'PictureSizeMode', 'aspose.words_foss.rw.ole.activex.forms2.types.picturesizemode', 'PictureSizeMode')


class ImageControl(Forms2OleControl):
    class ImagePropMask(IntFlag):
        UnusedBits11 = 1
        UnusedBits12 = 2
        AutoSize = 4
        BorderColor = 8
        BackColor = 16
        BorderStyle = 32
        MousePointer = 64
        PictureSizeMode = 128
        SpecialEffect = 256
        Size = 512
        Picture = 1024
        PictureAlignment = 2048
        PictureTiling = 4096
        VariousPropertyBits = 8192
        MouseIcon = 16384

    def __init__(self, name: str) -> None:
        super().__init__(name, ImageControlPr())
        self.__default_size: OleSize = OleSize.from_points(72, 72)
        self.size = self.__default_size

    @property
    def clsid_cache_index(self) -> ClsidCacheIndex:
        return ClsidCacheIndex.Image

    @property
    def clsid_virtual(self) -> str:
        return OleControl._image_control_clsid

    @property
    def picture_alignment(self) -> PictureAlignment:
        return PictureAlignment(self.Pr.fetch_attr(forms2attr.PictureAlignment))

    @picture_alignment.setter
    def picture_alignment(self, value: PictureAlignment) -> None:
        self.Pr.set_attr(forms2attr.PictureAlignment, value)

    @property
    def picture_size_mode(self) -> PictureSizeMode:
        return PictureSizeMode(self.Pr.fetch_attr(forms2attr.PictureSizeMode))

    @picture_size_mode.setter
    def picture_size_mode(self, value: PictureSizeMode) -> None:
        self.Pr.set_attr(forms2attr.PictureSizeMode, value)

    @property
    def picture_tiling(self) -> bool:
        return bool(self.Pr.fetch_attr(forms2attr.PictureTiling))

    @picture_tiling.setter
    def picture_tiling(self, value: bool) -> None:
        self.Pr.set_attr(forms2attr.PictureTiling, value)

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

        # cbImage
        reader.read_u_int_16()
        flags = ImageControl.ImagePropMask(reader.read_u_int_32())

        prReader = Forms2PrReader(reader, self.Pr)
        prReader.Flags = int(flags)

        # Data block.
        prReader.read_data(int(ImageControl.ImagePropMask.BorderColor), 4, forms2attr.BorderColor)
        prReader.read_data(int(ImageControl.ImagePropMask.BackColor), 4, forms2attr.BackgroundColor)
        prReader.read_data(int(ImageControl.ImagePropMask.BorderStyle), 1, forms2attr.BorderStyle)
        prReader.read_data(int(ImageControl.ImagePropMask.MousePointer), 1, forms2attr.MousePointer)
        prReader.read_data(int(ImageControl.ImagePropMask.PictureSizeMode), 1, forms2attr.PictureSizeMode)
        prReader.read_data(int(ImageControl.ImagePropMask.SpecialEffect), 1, forms2attr.SpecialEffect)
        prReader.read_data(int(ImageControl.ImagePropMask.Picture), 2, forms2attr.Picture)
        prReader.read_data(int(ImageControl.ImagePropMask.PictureAlignment), 1, forms2attr.PictureAlignment)
        prReader.read_data(int(ImageControl.ImagePropMask.VariousPropertyBits), 4, forms2attr.VariousPropertyBits)
        prReader.read_data(int(ImageControl.ImagePropMask.MouseIcon), 2, forms2attr.MouseIcon)
        self.Pr.set_attr(forms2attr.AutoSize, (flags & ImageControl.ImagePropMask.AutoSize) != 0)
        self.Pr.set_attr(forms2attr.PictureTiling, (flags & ImageControl.ImagePropMask.PictureTiling) != 0)

        # Extra block.
        prReader.read_bytes(int(flags & ImageControl.ImagePropMask.Size), 8, forms2attr.Size)

        # Stream data.
        if (flags & ImageControl.ImagePropMask.Picture) != 0:
            prReader.read_guid_and_picture(forms2attr.Picture)

        if (flags & ImageControl.ImagePropMask.MouseIcon) != 0:
            prReader.read_guid_and_picture(forms2attr.MouseIcon)

    @property
    def type_(self) -> Forms2OleControlType:
        return Forms2OleControlType.Image

    @overload
    def write(self, writer: BinaryWriter, /) -> int: ...

    @overload
    def write(self, storage: MemoryStorage, /) -> None: ...

    def write(self, writer: BinaryWriter | MemoryStorage, /) -> int | None:
        if not isinstance(writer, BinaryWriter):
            return Forms2OleControl.write(self, writer)

        startPos = ((writer.base_stream.tell() + 2**31) & 0xFFFFFFFF) - 2**31

        writer.write_int_16(Forms2OleControl.Forms2Version)

        # The size of data and property flags will be written later.
        writer.seek(2, os.SEEK_CUR)  # cbImage
        writer.seek(4, os.SEEK_CUR)  # ImagePropMask

        prWriter = Forms2PrWriter(writer, self.Pr)

        flags = 0
        if prWriter.write(forms2attr.BorderColor, 4):
            flags |= int(ImageControl.ImagePropMask.BorderColor)
        if prWriter.write(forms2attr.BackgroundColor, 4):
            flags |= int(ImageControl.ImagePropMask.BackColor)
        if prWriter.write(forms2attr.BorderStyle, 1):
            flags |= int(ImageControl.ImagePropMask.BorderStyle)
        if prWriter.write(forms2attr.MousePointer, 1):
            flags |= int(ImageControl.ImagePropMask.MousePointer)
        if prWriter.write(forms2attr.PictureSizeMode, 1):
            flags |= int(ImageControl.ImagePropMask.PictureSizeMode)
        if prWriter.write(forms2attr.SpecialEffect, 1):
            flags |= int(ImageControl.ImagePropMask.SpecialEffect)
        if prWriter.write(forms2attr.Picture, 2):
            flags |= int(ImageControl.ImagePropMask.Picture)
        if prWriter.write(forms2attr.PictureAlignment, 1):
            flags |= int(ImageControl.ImagePropMask.PictureAlignment)
        if prWriter.write(forms2attr.VariousPropertyBits, 4):
            flags |= int(ImageControl.ImagePropMask.VariousPropertyBits)
        if prWriter.write(forms2attr.MouseIcon, 2):
            flags |= int(ImageControl.ImagePropMask.MouseIcon)

        if self.auto_size:
            flags |= int(ImageControl.ImagePropMask.AutoSize)
        if self.picture_tiling:
            flags |= int(ImageControl.ImagePropMask.PictureTiling)

        # Write padding to the end, so the size of written data is divisible by 4.
        prWriter.write_padding(4)

        # Extra data block.
        if prWriter.write(forms2attr.Size, 8):
            flags |= int(ImageControl.ImagePropMask.Size)

        # Write padding to the end, so the size of written data is divisible by 4.
        prWriter.write_padding(4)

        # Write cbImage and PropMask.
        prWriter.write_data_size_and_prop_mask(startPos, flags)

        # Stream data.
        if (ImageControl.ImagePropMask(flags) & ImageControl.ImagePropMask.Picture) != 0:
            prWriter.write_guid_and_picture(self.picture)

        if (ImageControl.ImagePropMask(flags) & ImageControl.ImagePropMask.MouseIcon) != 0:
            prWriter.write_guid_and_picture(self.mouse_icon)

        return (writer.base_stream.tell() - startPos) & 0xFFFFFFFF