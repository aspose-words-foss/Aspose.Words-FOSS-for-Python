from __future__ import annotations

import uuid
from typing import overload

from aspose.foundation.base import debug
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import arrayutil
    from aspose.foundation.base import stringutil
    from dotnet.encoding import BinaryWriter
    from dotnet.encoding import Encoding
    from aspose.words_foss.rw.ole.activex.forms2.forms2pr import Forms2Pr
    from aspose.words_foss.rw.ole.activex.forms2 import forms2attr
    from aspose.words_foss.model.drawing.ole import forms2olecontrol
    from aspose.words_foss.rw.ole.activex.forms2 import forms2textprops
    from aspose.words_foss.rw.ole.activex.forms2.types import stdfont
else:
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    forms2attr = _lazy_import(globals(), 'forms2attr', 'aspose.words_foss.rw.ole.activex.forms2', 'forms2attr')
    forms2olecontrol = _lazy_import(globals(), 'forms2olecontrol', 'aspose.words_foss.model.drawing.ole', 'forms2olecontrol')
    forms2textprops = _lazy_import(globals(), 'forms2textprops', 'aspose.words_foss.rw.ole.activex.forms2', 'forms2textprops')
    stdfont = _lazy_import(globals(), 'stdfont', 'aspose.words_foss.rw.ole.activex.forms2.types', 'stdfont')


def _int32(value: int) -> int:
    return ((value + 0x80000000) & 0xFFFFFFFF) - 0x80000000


def _guid_bytes(text: str) -> list[int]:
    # Guid.ToByteArray: the first three fields little-endian, as uuid's bytes_le
    return list(uuid.UUID(text).bytes_le)


def _string_bytes(value: str) -> list[int]:
    encoding = Encoding.ASCII if stringutil.contains_only_ascii(value) else Encoding.unicode
    item_bytes = encoding.get_bytes(value)
    count_of_bytes = len(item_bytes) & 0x0FFFFFFF
    compression_flag = 0x80000000 if (encoding.equals(Encoding.ASCII) and count_of_bytes > 0) else 0x0
    count_bytes = Forms2PrWriter.get_bytes_uint(compression_flag | count_of_bytes, 4)
    length = len(count_bytes) + len(item_bytes)
    pad = 0 if length % 4 == 0 else 4 - (length % 4)
    result = [0] * (length + pad)
    result[0:4] = count_bytes
    result[4:4 + len(item_bytes)] = item_bytes
    return result


class Forms2PrWriter:
    __padding: list[int] = [0, 0, 0, 0]

    def __init__(self, writer: BinaryWriter, pr: Forms2Pr) -> None:
        self.__start: int = _int32(writer.base_stream.tell())
        self.__writer: BinaryWriter = writer
        self.__pr: Forms2Pr = pr

    @overload
    @staticmethod
    def get_bytes(list: list[str], /) -> tuple[list[list[int]], int]: ...
    @overload
    @staticmethod
    def get_bytes(value: str, /) -> list[int]: ...
    @overload
    @staticmethod
    def get_bytes(value: int, size: int, /) -> list[int]: ...
    @staticmethod
    def get_bytes(list: list[str] | str | int, size: int = ..., /) -> list[list[int]] | list[int]:
        if isinstance(list, str):
            # GetBytes(string value)
            return _string_bytes(list)
        if isinstance(list, int):
            # GetBytes(int value, int size)
            return Forms2PrWriter.get_bytes_uint(list & 0xFFFFFFFF, size)
        # GetBytes(IList<string> list, out uint size)
        result: list[list[int]] = []
        total = 0
        for item in list:
            item_bytes = _string_bytes(item)
            result.append(item_bytes)
            total = (total + len(item_bytes)) & 0xFFFFFFFF
        return result, total

    @staticmethod
    def get_bytes_uint(value: int, size: int) -> list[int]:
        value = value & 0xFFFFFFFF
        raw = [value & 0xFF, (value >> 8) & 0xFF, (value >> 16) & 0xFF, (value >> 24) & 0xFF]
        if size == 4:
            return raw
        val = [0] * size
        n = min(size, 4)
        val[0:n] = raw[0:n]
        return val

    def get_raw_value(self, key: int, valueSize: int) -> list[int]:
        # Special check for Font as it can be of two types: StdFont and TextProps.
        if key == forms2attr.Font:
            if not self.has_font():
                return None
        elif self.__pr.is_default_value(key):
            # We should not write default values.
            return None

        if key in (forms2attr.ForegroundColor, forms2attr.BackgroundColor, forms2attr.BorderColor):
            return Forms2PrWriter.get_bytes_uint(self.__pr[key].to_raw(), 4)
        if key in (forms2attr.Size, forms2attr.LogicalSize):
            return self.__pr[key].to_raw()
        if key in (forms2attr.ScrollPosition, forms2attr.SitePosition):
            return self.__pr[key].to_raw()
        if key in (forms2attr.Value, forms2attr.Caption, forms2attr.GroupName):
            val = self.__pr[key]
            encoding = Encoding.ASCII if stringutil.contains_only_ascii(val) else Encoding.unicode
            return encoding.get_bytes(val)
        if key in (forms2attr.MouseIcon, forms2attr.Picture, forms2attr.Font):
            return Forms2PrWriter.get_bytes_uint(0xFFFF, 2)
        if key in (
            forms2attr.MatchEntry,
            forms2attr.ShowDropButtonWhen,
            forms2attr.DropButtonStyle,
            forms2attr.BorderStyle,
            forms2attr.DisplayStyle,
            forms2attr.ScrollBars,
            forms2attr.PicturePosition,
            forms2attr.PictureSizeMode,
            forms2attr.PictureAlignment,
            forms2attr.PictureTiling,
            forms2attr.SpecialEffect,
            forms2attr.MousePointer,
            forms2attr.ParagraphAlign,
            forms2attr.ClsidCacheIndex,
            forms2attr.Min,
            forms2attr.Max,
            forms2attr.Position,
            forms2attr.PrevEnabled,
            forms2attr.NextEnabled,
            forms2attr.SmallChange,
            forms2attr.Delay,
            forms2attr.Cycle,
            forms2attr.Zoom,
            forms2attr.ID,
            forms2attr.HelpContextID,
            forms2attr.TabIndex,
            forms2attr.ListIndex,
            forms2attr.TabOrienation,
            forms2attr.TabStyle,
            forms2attr.TabData,
            forms2attr.PageCount,
            forms2attr.GridX,
            forms2attr.GridY,
            forms2attr.ClickControlMode,
            forms2attr.DblClickControlMode,
            forms2attr.MultiSelect,
        ):
            return Forms2PrWriter.get_bytes(self.__pr[key], valueSize)
        if key == forms2attr.Accelerator:
            return Forms2PrWriter.get_bytes(ord(self.__pr[key]), valueSize)
        if key == forms2attr.ProportionalThumb:
            return Forms2PrWriter.get_bytes(self.__pr[key], valueSize)
        return Forms2PrWriter.get_bytes_uint(self.__pr[key], valueSize)

    def has_font(self) -> bool:
        return (not stdfont.StdFont.has_default_value(self.__pr)) or (
            not forms2textprops.Forms2TextProps.has_all_default_values(self.__pr)
        )

    @overload
    def write(self, value: int, /) -> None: ...
    @overload
    def write(self, key: int, valueSize: int, /) -> bool: ...
    def write(self, value: int, valueSize: int = ..., /) -> None | bool:
        if valueSize is ...:
            # Write(uint value)
            raw = Forms2PrWriter.get_bytes_uint(value, 4)
            self.write_padding(4)
            self.__writer.write_bytes(raw, 0, 4)
            return None
        # Write(int key, int valueSize)
        raw = self.get_raw_value(value, valueSize)
        if raw is None:
            return False
        self.write_bytes(raw, valueSize)
        return True

    @overload
    def write_bytes(self, raw: list[int], paddingSize: int, /) -> bool: ...
    @overload
    def write_bytes(self, raw: list[list[int]], /) -> bool: ...
    @overload
    def write_bytes(self, raw: list[int], /) -> None: ...
    def write_bytes(self, raw: list[int] | list[list[int]], paddingSize: int = ..., /) -> bool | None:
        if paddingSize is not ...:
            # WriteBytes(byte[] raw, int paddingSize)
            if not arrayutil.has_data(raw):
                return False
            self.write_padding(paddingSize)
            self.__writer.write_bytes(raw)
            return True
        if raw is None or len(raw) == 0 or isinstance(raw[0], list):
            # WriteBytes(byte[][] raw)
            if raw is None or len(raw) == 0:
                return False
            for item in raw:
                self.write_bytes(item)
            return True
        # private WriteBytes(byte[] raw), which is WriteBytes(raw, 1)
        self.write_bytes(raw, 1)
        return None

    def write_count_of_bytes_with_compression_flag(self, value: str) -> list[int]:
        if not stringutil.has_chars(value):
            return None
        encoding = Encoding.ASCII if stringutil.contains_only_ascii(value) else Encoding.unicode
        raw = encoding.get_bytes(value)
        count_of_bytes = len(raw) & 0x0FFFFFFF
        compression_flag = 0x80000000 if (encoding.equals(Encoding.ASCII) and count_of_bytes > 0) else 0x0
        self.write(compression_flag | count_of_bytes)
        return raw

    def write_data_size_and_prop_mask(self, startPos: int, propMask: int) -> None:
        self.write_data_size_and_prop_masks(startPos, propMask, 0xFFFFFFFF)

    def write_data_size_and_prop_masks(self, startPos: int, propMask1: int, propMask2: int) -> None:
        size_offset = _int32(startPos + 2)
        position = self.__writer.base_stream.tell()
        # (short) cast of the difference
        size = ((position - 2 - size_offset + 0x8000) & 0xFFFF) - 0x8000
        self.__writer.seek(size_offset, 0)  # SeekOrigin.Begin

        self.__writer.write_int_16(size)
        self.__writer.write_u_int_32(propMask1)
        if propMask2 != 0xFFFFFFFF:
            self.__writer.write_u_int_32(propMask2)

        self.__writer.seek(0, 2)  # SeekOrigin.End

    def write_guid_and_font(self) -> None:
        # The font must be either StdFont or TextProps.

        if not stdfont.StdFont.has_default_value(self.__pr):
            # Write GUID and StdFont.
            self.__writer.write_bytes(_guid_bytes(stdfont.StdFont.Guid))
            font = self.__pr[forms2attr.Font]
            font.write(self.__writer)
        else:
            # Write GUID and TextProps.
            self.__writer.write_bytes(_guid_bytes(forms2textprops.Forms2TextProps.Guid))
            forms2textprops.Forms2TextProps.write(self.__writer, self.__pr)

    def write_guid_and_picture(self, imageBytes: list[int]) -> None:

        # Write CLSID_StdPicture.
        self.write_bytes(_guid_bytes(forms2olecontrol.Forms2OleControl.ClsidStdPicture))

        # Write StdPicture.
        self.write_without_padding(forms2olecontrol.Forms2OleControl.StdPicturePreamble)
        self.write_without_padding(len(imageBytes) & 0xFFFFFFFF)
        self.write_bytes(imageBytes)

    def write_padding(self, size: int) -> None:
        if size == 1:
            return

        # Padding size cannot be greater 4 by spec.
        pad_size = min(4, size)

        pos = _int32(_int32(self.__writer.base_stream.tell()) - self.__start)

        # C# remainder: takes the sign of the dividend
        div = abs(pos) % pad_size
        if pos < 0:
            div = -div
        if div == 0:
            return

        self.__writer.write_bytes(self.__padding, 0, pad_size - div)

    def write_without_padding(self, value: int) -> None:
        raw = Forms2PrWriter.get_bytes_uint(value, 4)
        self.__writer.write_bytes(raw, 0, 4)