from __future__ import annotations
import os
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.ss.memorystorage import MemoryStorage
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from dotnet.encoding import MemoryStream
    from aspose.words_foss.rw.ole.activex.forms2 import forms2attr
    from aspose.words_foss.rw.ole.activex.forms2.forms2designextender import Forms2DesignExtender
    from aspose.words_foss.rw.ole.activex.forms2.forms2prwriter import Forms2PrWriter
    from aspose.words_foss.rw.ole.activex.forms2.types.formflags import FormFlags
    from aspose.words_foss.rw.ole.activex.forms2.types.olesize import OleSize
    from aspose.words_foss.rw.ole.activex.forms2.types.siteflag import SiteFlag
else:
    MemoryStorage = _lazy_import(globals(), 'MemoryStorage', 'aspose.foundation.ss.memorystorage', 'MemoryStorage')
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    BinaryWriter = _lazy_import(globals(), 'BinaryWriter', 'dotnet.encoding', 'BinaryWriter')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    forms2attr = _lazy_import(globals(), 'forms2attr', 'aspose.words_foss.rw.ole.activex.forms2', 'forms2attr')
    Forms2DesignExtender = _lazy_import(globals(), 'Forms2DesignExtender', 'aspose.words_foss.rw.ole.activex.forms2.forms2designextender', 'Forms2DesignExtender')
    Forms2PrWriter = _lazy_import(globals(), 'Forms2PrWriter', 'aspose.words_foss.rw.ole.activex.forms2.forms2prwriter', 'Forms2PrWriter')
    FormFlags = _lazy_import(globals(), 'FormFlags', 'aspose.words_foss.rw.ole.activex.forms2.types.formflags', 'FormFlags')
    OleSize = _lazy_import(globals(), 'OleSize', 'aspose.words_foss.rw.ole.activex.forms2.types.olesize', 'OleSize')
    SiteFlag = _lazy_import(globals(), 'SiteFlag', 'aspose.words_foss.rw.ole.activex.forms2.types.siteflag', 'SiteFlag')


class FormControl_partial_part_1:
    def init(self) -> None:
        # Update DesinkPersisted flag.
        form_flags = FormFlags(self.Pr.fetch_attr(forms2attr.BooleanProperties))
        if Forms2DesignExtender.has_all_default_values(self.Pr):
            form_flags = FormFlags(int(form_flags) & ~int(FormFlags.DesinkPersisted))
        else:
            form_flags = FormFlags(int(form_flags) | int(FormFlags.DesinkPersisted))
        self.Pr[forms2attr.BooleanProperties] = form_flags

        # Each Form MUST persist a value for this property.
        # MUST be in the range from 16000 through 1048576.
        if not self.Pr.contains(forms2attr.DrawBuffer):
            self.Pr.set_attr(forms2attr.DrawBuffer, 32000)

        if not self.Pr.contains(forms2attr.LogicalSize):
            self.Pr.set_attr(forms2attr.LogicalSize, OleSize(0, 0))

        # Note, it is very important to set 'PromoteControls' flag for Frame, MultiPage and Page controls,
        # otherwise Word ignores properties of these controls and creates them 'by default'.
        # See [MS-OFORMS] 2.5.4.1 SITE_FLAG.
        if self.Pr.contains(forms2attr.BitFlagsSite):
            site_flag = SiteFlag(self.Pr[forms2attr.BitFlagsSite])
        else:
            site_flag = SiteFlag.AutoSize | SiteFlag.TabStop | SiteFlag.Visible
        self.Pr[forms2attr.BitFlagsSite] = site_flag | SiteFlag.PromoteControls

    @overload
    def read(self, storage: MemoryStorage, /) -> None: ...
    @overload
    def read(self, reader: BinaryReader, /) -> None: ...
    def read(self, storage: MemoryStorage | BinaryReader, /) -> None:
        if isinstance(storage, MemoryStorage):
            self.read_form_control(storage)
            return
        from aspose.words_foss.rw.ole.activex.forms2.forms2prreader import Forms2PrReader
        from aspose.words_foss.rw.ole.activex.forms2.formcontrol import FormControl

        reader = storage
        version = reader.read_u_int_16()

        reader.read_u_int_16()  # cbForms
        flags = reader.read_u_int_32()

        pr_reader = Forms2PrReader(reader, self.Pr)
        pr_reader.Flags = flags

        # Data block.
        pr_reader.read_data(int(FormControl.FormPropMask.BackColor), 4, forms2attr.BackgroundColor)
        pr_reader.read_data(int(FormControl.FormPropMask.ForeColor), 4, forms2attr.ForegroundColor)
        pr_reader.read_data(int(FormControl.FormPropMask.NextAvailableID), 4, forms2attr.NextAvailableID)
        pr_reader.read_data(int(FormControl.FormPropMask.BooleanProperties), 4, forms2attr.BooleanProperties)
        pr_reader.read_data(int(FormControl.FormPropMask.BorderStyle), 1, forms2attr.BorderStyle)
        pr_reader.read_data(int(FormControl.FormPropMask.MousePointer), 1, forms2attr.MousePointer)
        pr_reader.read_data(int(FormControl.FormPropMask.ScrollBars), 1, forms2attr.ScrollBars)
        pr_reader.read_data(int(FormControl.FormPropMask.GroupCnt), 4, forms2attr.GroupCnt)
        pr_reader.skip_data(int(FormControl.FormPropMask.MouseIcon), 2)
        pr_reader.read_data(int(FormControl.FormPropMask.Cycle), 1, forms2attr.Cycle)
        pr_reader.read_data(int(FormControl.FormPropMask.SpecialEffect), 1, forms2attr.SpecialEffect)
        pr_reader.read_data(int(FormControl.FormPropMask.BorderColor), 4, forms2attr.BorderColor)
        c_caption = pr_reader.read_data(int(FormControl.FormPropMask.Caption), 4)
        pr_reader.skip_data(int(FormControl.FormPropMask.Font), 2)
        pr_reader.skip_data(int(FormControl.FormPropMask.Picture), 2)
        pr_reader.read_data(int(FormControl.FormPropMask.Zoom), 4, forms2attr.Zoom)
        pr_reader.read_data(int(FormControl.FormPropMask.PictureAlignment), 1, forms2attr.PictureAlignment)
        pr_reader.read_data(int(FormControl.FormPropMask.PictureSizeMode), 1, forms2attr.PictureSizeMode)
        pr_reader.read_data(int(FormControl.FormPropMask.ShapeCookie), 4, forms2attr.ShapeCookie)
        pr_reader.read_data(int(FormControl.FormPropMask.DrawBuffer), 4, forms2attr.DrawBuffer)

        self.Pr.set_attr(forms2attr.PictureTiling, (flags & FormControl.FormPropMask.PictureTiling) != 0)

        # Extra block
        pr_reader.read_bytes(int(FormControl.FormPropMask.DisplayedSize), 8, forms2attr.Size)
        pr_reader.read_bytes(int(FormControl.FormPropMask.LogicalSize), 8, forms2attr.LogicalSize)
        pr_reader.read_bytes(int(FormControl.FormPropMask.ScrollPosition), 8, forms2attr.ScrollPosition)

        pr_reader.read_string(int(FormControl.FormPropMask.Caption), c_caption, forms2attr.Caption)

        pr_reader.read_padding(4)

        # Stream data.
        if (flags & FormControl.FormPropMask.MouseIcon) != 0:
            pr_reader.read_guid_and_picture(forms2attr.MouseIcon)

        if (flags & FormControl.FormPropMask.Font) != 0:
            pr_reader.read_guid_and_font()

        if (flags & FormControl.FormPropMask.Picture) != 0:
            pr_reader.read_guid_and_picture(forms2attr.Picture)

    def read_form_control(self, storage: MemoryStorage) -> None:
        f_stream = storage.get_stream_zero_positioned("f")
        reader = BinaryReader(f_stream)

        # Read DataBlock, ExtraDataBlock and StreamData.
        self.read(reader)

        # Read SiteData.
        self.read_site_data(reader, storage)

        # Read DesignExData.
        form_flags = FormFlags(self.Pr.fetch_attr(forms2attr.BooleanProperties))
        if (form_flags & FormFlags.DesinkPersisted) != 0:
            Forms2DesignExtender.read(reader, self.Pr)

    @overload
    def write(self, storage: MemoryStorage, /) -> None: ...
    @overload
    def write(self, writer: BinaryWriter, /) -> int: ...
    def write(self, storage: MemoryStorage | BinaryWriter, /) -> None | int:
        if isinstance(storage, MemoryStorage):
            self.write_form_control(storage)
            return None
        from aspose.words_foss.rw.ole.activex.forms2.formcontrol import FormControl

        writer = storage
        start_pos = ((writer.base_stream.tell() + 2**31) & 0xFFFFFFFF) - 2**31
        self.init()

        writer.write_u_int_16(self._FormControl__version)

        # The size of data and property flags will be written later.
        writer.seek(2, os.SEEK_CUR)  # cbForm
        writer.seek(4, os.SEEK_CUR)  # FormPropMask

        pr_writer = Forms2PrWriter(writer, self.Pr)
        flags = 0
        if pr_writer.write(forms2attr.BackgroundColor, 4):
            flags |= int(FormControl.FormPropMask.BackColor)
        if pr_writer.write(forms2attr.ForegroundColor, 4):
            flags |= int(FormControl.FormPropMask.ForeColor)
        if pr_writer.write(forms2attr.NextAvailableID, 4):
            flags |= int(FormControl.FormPropMask.NextAvailableID)
        if pr_writer.write(forms2attr.BooleanProperties, 4):
            flags |= int(FormControl.FormPropMask.BooleanProperties)
        if pr_writer.write(forms2attr.BorderStyle, 1):
            flags |= int(FormControl.FormPropMask.BorderStyle)
        if pr_writer.write(forms2attr.MousePointer, 1):
            flags |= int(FormControl.FormPropMask.MousePointer)
        if pr_writer.write(forms2attr.ScrollBars, 1):
            flags |= int(FormControl.FormPropMask.ScrollBars)
        if pr_writer.write(forms2attr.GroupCnt, 4):
            flags |= int(FormControl.FormPropMask.GroupCnt)
        if pr_writer.write(forms2attr.MouseIcon, 2):
            flags |= int(FormControl.FormPropMask.MouseIcon)
        if pr_writer.write(forms2attr.Cycle, 1):
            flags |= int(FormControl.FormPropMask.Cycle)
        if pr_writer.write(forms2attr.SpecialEffect, 1):
            flags |= int(FormControl.FormPropMask.SpecialEffect)
        if pr_writer.write(forms2attr.BorderColor, 4):
            flags |= int(FormControl.FormPropMask.BorderColor)
        caption = pr_writer.write_count_of_bytes_with_compression_flag(self.caption)
        if pr_writer.write(forms2attr.Font, 2):
            flags |= int(FormControl.FormPropMask.Font)
        if pr_writer.write(forms2attr.Picture, 2):
            flags |= int(FormControl.FormPropMask.Picture)
        if pr_writer.write(forms2attr.Zoom, 4):
            flags |= int(FormControl.FormPropMask.Zoom)
        if pr_writer.write(forms2attr.PictureAlignment, 1):
            flags |= int(FormControl.FormPropMask.PictureAlignment)
        if pr_writer.write(forms2attr.PictureSizeMode, 1):
            flags |= int(FormControl.FormPropMask.PictureSizeMode)
        if pr_writer.write(forms2attr.ShapeCookie, 4):
            flags |= int(FormControl.FormPropMask.ShapeCookie)
        if pr_writer.write(forms2attr.DrawBuffer, 4):
            flags |= int(FormControl.FormPropMask.DrawBuffer)

        if bool(self.Pr.fetch_attr(forms2attr.PictureTiling)):
            flags |= int(FormControl.FormPropMask.PictureTiling)

        # Write padding to the end, so the size of written data is divisible by 4.
        pr_writer.write_padding(4)

        # Extra block.
        if pr_writer.write(forms2attr.Size, 8):
            flags |= int(FormControl.FormPropMask.DisplayedSize)
        if pr_writer.write(forms2attr.LogicalSize, 8):
            flags |= int(FormControl.FormPropMask.LogicalSize)
        if pr_writer.write(forms2attr.ScrollPosition, 8):
            flags |= int(FormControl.FormPropMask.ScrollPosition)
        if pr_writer.write_bytes(caption, 4):
            flags |= int(FormControl.FormPropMask.Caption)

        # Write padding to the end, so the size of written data is divisible by 4.
        pr_writer.write_padding(4)

        # Write cbForm and PropMasks.
        pr_writer.write_data_size_and_prop_mask(start_pos, flags)

        # Stream data.
        if (flags & int(FormControl.FormPropMask.MouseIcon)) != 0:
            pr_writer.write_guid_and_picture(self.mouse_icon)

        if (flags & int(FormControl.FormPropMask.Font)) != 0:
            pr_writer.write_guid_and_font()

        if (flags & int(FormControl.FormPropMask.Picture)) != 0:
            pr_writer.write_guid_and_picture(self.picture)

        return (writer.base_stream.tell() - start_pos) & 0xFFFFFFFF

    def write_form_control(self, storage: MemoryStorage) -> None:
        f_stream = MemoryStream()
        writer = BinaryWriter(f_stream)

        # Write DataBlock, ExtraDataBlock and StreamData.
        self.write(writer)

        # Write ChildControls to a ObjectStream.
        self.write_object_stream(storage)

        # Write SiteData.
        self.write_site_data(writer)

        # Write DesignExData.
        # DesinkPersisted flag has to be updated when we wrote DataBlock, so we can rely on it here.
        form_flags = FormFlags(self.Pr.fetch_attr(forms2attr.BooleanProperties))
        if (form_flags & FormFlags.DesinkPersisted) != 0:
            Forms2DesignExtender.write(writer, self.Pr)

        storage["f"] = f_stream