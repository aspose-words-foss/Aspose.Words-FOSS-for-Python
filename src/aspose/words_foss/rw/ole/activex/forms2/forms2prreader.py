from __future__ import annotations
from typing import overload

from aspose.words_foss.rw.ole.activex.forms2 import forms2attr
from aspose.words_foss.rw.ole.activex.forms2.types.borderstyle import BorderStyle
from aspose.words_foss.rw.ole.activex.forms2.types.clickcontrolmode import ClickControlMode
from aspose.words_foss.rw.ole.activex.forms2.types.clsidcacheindex import ClsidCacheIndex
from aspose.words_foss.rw.ole.activex.forms2.types.cycle import Cycle
from aspose.words_foss.rw.ole.activex.forms2.types.dblclickcontrolmode import DblClickControlMode
from aspose.words_foss.rw.ole.activex.forms2.types.designextenderflag import DesignExtenderFlag
from aspose.words_foss.rw.ole.activex.forms2.types.displaystyle import DisplayStyle
from aspose.words_foss.rw.ole.activex.forms2.types.dropbuttonstyle import DropButtonStyle
from aspose.words_foss.rw.ole.activex.forms2.types.formflags import FormFlags
from aspose.words_foss.rw.ole.activex.forms2.types.formorientation import FormOrientation
from aspose.words_foss.rw.ole.activex.forms2.types.liststyle import ListStyle
from aspose.words_foss.rw.ole.activex.forms2.types.matchentry import MatchEntry
from aspose.words_foss.rw.ole.activex.forms2.types.mousepointer import MousePointer
from aspose.words_foss.rw.ole.activex.forms2.types.multiselect import MultiSelect
from aspose.words_foss.rw.ole.activex.forms2.types.paragraphalign import ParagraphAlign
from aspose.words_foss.rw.ole.activex.forms2.types.picturealignment import PictureAlignment
from aspose.words_foss.rw.ole.activex.forms2.types.pictureposition import PicturePosition
from aspose.words_foss.rw.ole.activex.forms2.types.picturesizemode import PictureSizeMode
from aspose.words_foss.rw.ole.activex.forms2.types.proportionalthumb import ProportionalThumb
from aspose.words_foss.rw.ole.activex.forms2.types.scrollbars import ScrollBars
from aspose.words_foss.rw.ole.activex.forms2.types.showdropbuttonwhen import ShowDropButtonWhen
from aspose.words_foss.rw.ole.activex.forms2.types.siteflag import SiteFlag
from aspose.words_foss.rw.ole.activex.forms2.types.specialeffect import SpecialEffect
from aspose.words_foss.rw.ole.activex.forms2.types.taborientation import TabOrientation
from aspose.words_foss.rw.ole.activex.forms2.types.tabstyle import TabStyle
from aspose.words_foss.rw.ole.activex.forms2.types.transitioneffect import TransitionEffect
from aspose.words_foss.rw.ole.activex.forms2.types.variouspropertiesbits import VariousPropertiesBits
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import Encoding
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.drawing.ole import forms2olecontrol
    from aspose.words_foss.rw.ole.activex.forms2 import forms2textprops
    from aspose.words_foss.rw.ole.activex.forms2.forms2pr import Forms2Pr
    from aspose.words_foss.rw.ole.activex.forms2.types import olecolor
    from aspose.words_foss.rw.ole.activex.forms2.types import oleposition
    from aspose.words_foss.rw.ole.activex.forms2.types import olesize
    from aspose.words_foss.rw.ole.activex.forms2.types import stdfont
else:
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    forms2textprops = _lazy_import(globals(), 'forms2textprops', 'aspose.words_foss.rw.ole.activex.forms2', 'forms2textprops')
    olecolor = _lazy_import(globals(), 'olecolor', 'aspose.words_foss.rw.ole.activex.forms2.types', 'olecolor')
    oleposition = _lazy_import(globals(), 'oleposition', 'aspose.words_foss.rw.ole.activex.forms2.types', 'oleposition')
    olesize = _lazy_import(globals(), 'olesize', 'aspose.words_foss.rw.ole.activex.forms2.types', 'olesize')
    stdfont = _lazy_import(globals(), 'stdfont', 'aspose.words_foss.rw.ole.activex.forms2.types', 'stdfont')


def _int32(value: int) -> int:
    """C# (int) of an integer: keeps the low 32 bits, as an unchecked cast does."""
    return ((value + 0x80000000) & 0xFFFFFFFF) - 0x80000000


def _rem(a: int, b: int) -> int:
    """C# % on integers: the sign of the dividend."""
    r = abs(a) % abs(b)
    return -r if a < 0 else r


def _guid_text(raw: list[int]) -> str:
    """new Guid(raw).ToString(): lower-case hexadecimal, the first three groups little-endian."""
    b = bytes(raw)
    a = int.from_bytes(b[0:4], "little")
    g = int.from_bytes(b[4:6], "little")
    h = int.from_bytes(b[6:8], "little")
    return f"{a:08x}-{g:04x}-{h:04x}-{b[8:10].hex()}-{b[10:16].hex()}"


def _read_string_raw(reader: BinaryReader, c_value: int) -> str:
    """ReadString(BinaryReader, uint): the static overload."""
    compressed = (c_value & 0x80000000) != 0
    size = c_value & 0x0FFFFFFF
    raw = reader.read_bytes(size)
    encoding = Encoding.ASCII if compressed else Encoding.unicode
    return encoding.get_string(raw)


# The attributes that HandleValue(int, uint) passes as a colour, an int, a char or an enum.
_COLOR_ATTRS = (
    forms2attr.ForegroundColor,
    forms2attr.BackgroundColor,
    forms2attr.BorderColor,
)
_INT_ATTRS = (
    forms2attr.Min,
    forms2attr.Max,
    forms2attr.Position,
    forms2attr.PrevEnabled,
    forms2attr.NextEnabled,
    forms2attr.SmallChange,
    forms2attr.Delay,
    forms2attr.Zoom,
    forms2attr.ID,
    forms2attr.HelpContextID,
    forms2attr.TabIndex,
    forms2attr.ListIndex,
    forms2attr.PageCount,
    forms2attr.GridX,
    forms2attr.GridY,
)
_ENUM_OF_ATTR = {
    forms2attr.VariousPropertyBits: VariousPropertiesBits,
    forms2attr.MatchEntry: MatchEntry,
    forms2attr.ShowDropButtonWhen: ShowDropButtonWhen,
    forms2attr.DropButtonStyle: DropButtonStyle,
    forms2attr.ListStyle: ListStyle,
    forms2attr.MultiSelect: MultiSelect,
    forms2attr.BorderStyle: BorderStyle,
    forms2attr.DisplayStyle: DisplayStyle,
    forms2attr.ScrollBars: ScrollBars,
    forms2attr.PicturePosition: PicturePosition,
    forms2attr.PictureSizeMode: PictureSizeMode,
    forms2attr.PictureAlignment: PictureAlignment,
    forms2attr.SpecialEffect: SpecialEffect,
    forms2attr.Orientation: FormOrientation,
    forms2attr.ProportionalThumb: ProportionalThumb,
    forms2attr.MousePointer: MousePointer,
    forms2attr.ParagraphAlign: ParagraphAlign,
    forms2attr.Cycle: Cycle,
    forms2attr.BitFlagsSite: SiteFlag,
    forms2attr.BitFlagsDX: DesignExtenderFlag,
    forms2attr.TabOrienation: TabOrientation,
    forms2attr.TabStyle: TabStyle,
    forms2attr.TransitionEffect: TransitionEffect,
    forms2attr.ClickControlMode: ClickControlMode,
    forms2attr.DblClickControlMode: DblClickControlMode,
    forms2attr.ClsidCacheIndex: ClsidCacheIndex,
    forms2attr.BooleanProperties: FormFlags,
}
_SIZE_ATTRS = (forms2attr.Size, forms2attr.LogicalSize)
_POSITION_ATTRS = (forms2attr.ScrollPosition, forms2attr.SitePosition)


class Forms2PrReader:
    def __init__(self, reader: BinaryReader, pr: Forms2Pr) -> None:
        self.Flags: int = 0
        self.__start: int = _int32(reader.base_stream.tell())
        self.__reader: BinaryReader = reader
        self.__pr: Forms2Pr = pr

    @overload
    def handle_value(self, key: int, value: int, /) -> None: ...
    @overload
    def handle_value(self, key: int, value: str, /) -> None: ...
    @overload
    def handle_value(self, key: int, value: list[int], /) -> None: ...
    def handle_value(self, key: int, value: int | str | list[int], /) -> None:
        if isinstance(value, str):
            self.__pr.set_attr(key, value)
        elif isinstance(value, list):
            if key in _SIZE_ATTRS:
                self.__pr.set_attr(key, olesize.OleSize.from_raw(value))
            elif key in _POSITION_ATTRS:
                self.__pr.set_attr(key, oleposition.OlePosition.from_raw(value))
            else:
                self.__pr.set_attr(key, value)
        else:
            if key in _COLOR_ATTRS:
                attr = olecolor.OleColor.from_raw(value)
            elif key in _INT_ATTRS:
                attr = _int32(value)
            elif key == forms2attr.Accelerator:
                attr = chr(value & 0xFFFF)
            elif key in _ENUM_OF_ATTR:
                attr = _ENUM_OF_ATTR[key](value)
            else:
                attr = value
            self.__pr.set_attr(key, attr)

    def read_bytes(self, mask: int, len: int, key: int) -> None:
        if (self.Flags & mask) == 0:
            return
        self.read_padding(4)
        data = self.__reader.read_bytes(len)
        self.handle_value(key, data)

    @overload
    def read_data(self, mask: int, count: int, key: int, /) -> None: ...
    @overload
    def read_data(self, mask: int, count: int, /) -> int: ...
    def read_data(self, mask: int, count: int, key: int = ..., /) -> None | int:
        if key is ...:
            return self.__read_data_value(mask, count)
        if (self.Flags & mask) != 0:
            val = self.__read_data_value(mask, count)
            self.handle_value(key, val)
        return None

    def __read_data_value(self, mask: int, count: int) -> int:
        if (self.Flags & mask) == 0:
            return 0
        self.read_padding(count)
        raw = [0, 0, 0, 0]
        read = self.__reader.read_bytes(count)
        for i in range(count):
            raw[i] = read[i]
        return int.from_bytes(bytes(raw), "little")

    def read_guid_and_font(self) -> None:
        guid = _guid_text(self.__reader.read_bytes(16))
        if guid == stdfont.StdFont.Guid:
            stdfont.StdFont.read(self.__reader, self.__pr)
        elif guid == forms2textprops.Forms2TextProps.Guid:
            forms2textprops.Forms2TextProps.read(self.__reader, self.__pr)
        else:
            raise InvalidOperationException(f"Invalid GuidAndFont GUID: {guid}")

    def read_guid_and_picture(self, key: int) -> None:
        clsid = _guid_text(self.__reader.read_bytes(16))
        preamble = self.__reader.read_int_32()
        size = self.__reader.read_u_int_32()
        self.__pr.set_attr(key, self.__reader.read_bytes(_int32(size)))

    def read_padding(self, val: int) -> None:
        pos = _int32(self.__reader.base_stream.tell()) - self.__start
        div = _rem(pos, val)
        if div == 0 or val == 1:
            return
        pad = val - div
        self.__reader.read_bytes(pad)

    @overload
    def read_string(self, mask: int, cValue: int, key: int, /) -> None: ...
    @overload
    def read_string(self, mask: int, cValue: int, /) -> str: ...
    @overload
    def read_string(reader: BinaryReader, cValue: int, /) -> str: ...
    def read_string(self, mask: int | BinaryReader, cValue: int, key: int = ..., /) -> None | str:
        if not isinstance(self, Forms2PrReader):
            # The static form Forms2PrReader.read_string(<any>, reader, cValue) carries the reader in mask.
            return _read_string_raw(mask, cValue)
        value = self.__read_string_value(mask, cValue)
        if key is ...:
            return value
        if value is not None:
            self.handle_value(key, value)
        return None

    def __read_string_value(self, mask: int, c_value: int) -> None | str:
        if (self.Flags & mask) == 0:
            return None
        self.read_padding(4)
        return _read_string_raw(self.__reader, c_value)

    def read_string_array(self, mask: int, size: int) -> list[str]:
        string_list: list[str] = []
        start_pos = self.__reader.base_stream.tell()
        while start_pos + size > self.__reader.base_stream.tell():
            c_text = self.__read_data_value(mask, 4)
            text = self.__read_string_value(mask, c_text)
            self.read_padding(4)
            string_list.append(text)
        return string_list

    def skip_data(self, mask: int, count: int) -> None:
        if (self.Flags & mask) == 0:
            return
        self.read_padding(count)
        self.__reader.base_stream.seek(count, 1)