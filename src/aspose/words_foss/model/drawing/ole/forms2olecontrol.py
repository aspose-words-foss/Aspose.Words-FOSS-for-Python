from __future__ import annotations
from aspose.words_foss.model.drawing.ole.forms2olecontrol_partial_part_1 import Forms2OleControl_partial_part_1

from typing import overload

from aspose.words_foss.rw.ole.ole2.clipboardformat import ClipboardFormat
from dotnet.drawing import Color
from aspose.words_foss.model.drawing.ole.olecontrol import OleControl
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.ole.activex.forms2 import forms2attr
    from aspose.foundation.base import argumentutil
    from aspose.foundation.ss.memorystorage import MemoryStorage
    from aspose.words_foss.rw.ole.activex.forms2.types.borderstyle import BorderStyle
    from aspose.words_foss.rw.ole.activex.forms2.types.clsidcacheindex import ClsidCacheIndex
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from dotnet.encoding import MemoryStream
    from aspose.words_foss.model.drawing.ole.forms2olecontrolcollection import Forms2OleControlCollection
    from aspose.words_foss.rw.ole.activex.forms2.forms2pr import Forms2Pr
    from aspose.words_foss.rw.ole.activex.forms2.types.mousepointer import MousePointer
    from aspose.words_foss.rw.ole.activex.forms2.types.olecolor import OleColor
    from aspose.words_foss.rw.ole.activex.forms2.types.oleposition import OlePosition
    from aspose.words_foss.rw.ole.activex.forms2.types.olesize import OleSize
    from aspose.words_foss.rw.ole.activex.forms2.types.specialeffect import SpecialEffect
    from aspose.words_foss.rw.ole.activex.forms2.types.variouspropertiesbits import VariousPropertiesBits
else:
    forms2attr = _lazy_import(globals(), 'forms2attr', 'aspose.words_foss.rw.ole.activex.forms2', 'forms2attr')
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    BinaryWriter = _lazy_import(globals(), 'BinaryWriter', 'dotnet.encoding', 'BinaryWriter')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    Forms2Pr = _lazy_import(globals(), 'Forms2Pr', 'aspose.words_foss.rw.ole.activex.forms2.forms2pr', 'Forms2Pr')
    OleColor = _lazy_import(globals(), 'OleColor', 'aspose.words_foss.rw.ole.activex.forms2.types.olecolor', 'OleColor')


class Forms2OleControl(Forms2OleControl_partial_part_1, OleControl):
    ClsidStdPicture: str = "0be35204-8f91-11ce-9de3-00aa004bb851"
    StdPicturePreamble: int = 0x746C
    Forms2Version: int = 0x0200
    __clipboard_format: ClipboardFormat = ClipboardFormat("Embedded Object")

    def __init__(self, name: str, pr: Forms2Pr | None = None) -> None:
        super().__init__(name)
        self.Pr: Forms2Pr = pr if pr is not None else Forms2Pr()

    @property
    def accelerator(self) -> str:
        return self.Pr.fetch_attr(forms2attr.Accelerator)

    @accelerator.setter
    def accelerator(self, value: str) -> None:
        self.Pr.set_attr(forms2attr.Accelerator, value)

    @property
    def auto_size(self) -> bool:
        return self.Pr.fetch_attr(forms2attr.AutoSize)

    @auto_size.setter
    def auto_size(self, value: bool) -> None:
        self.Pr.set_attr(forms2attr.AutoSize, value)

    @property
    def back_color(self) -> Color:
        return self.back_color_internal.color

    @back_color.setter
    def back_color(self, value: Color) -> None:
        self.back_color_internal = OleColor.from_color(value)

    @property
    def back_color_internal(self) -> OleColor:
        return self.Pr.fetch_attr(forms2attr.BackgroundColor)

    @back_color_internal.setter
    def back_color_internal(self, value: OleColor) -> None:
        self.Pr.set_attr(forms2attr.BackgroundColor, value)

    @property
    def border_color(self) -> Color:
        return self.border_color_internal.color

    @border_color.setter
    def border_color(self, value: Color) -> None:
        self.border_color_internal = OleColor.from_color(value)

    @property
    def border_color_internal(self) -> OleColor:
        return self.Pr.fetch_attr(forms2attr.BorderColor)

    @border_color_internal.setter
    def border_color_internal(self, value: OleColor) -> None:
        self.Pr.set_attr(forms2attr.BorderColor, value)

    @property
    def border_style(self) -> BorderStyle:
        return self.Pr.fetch_attr(forms2attr.BorderStyle)

    @border_style.setter
    def border_style(self, value: BorderStyle) -> None:
        self.Pr.set_attr(forms2attr.BorderStyle, value)

    @property
    def caption(self) -> str:
        return self.Pr.fetch_attr(forms2attr.Caption)

    @caption.setter
    def caption(self, value: str) -> None:
        self.Pr.set_attr(forms2attr.Caption, value)

    @property
    def child_nodes(self) -> Forms2OleControlCollection:
        return None

    @property
    def clipboard_format(self) -> ClipboardFormat:
        return Forms2OleControl.__clipboard_format

    @property
    def clsid_cache_index(self) -> ClsidCacheIndex:
        raise NotImplementedError

    @property
    def control_source(self) -> str:
        return self.Pr.fetch_attr(forms2attr.ControlSource)

    @property
    def fore_color(self) -> Color:
        return self.fore_color_internal.color

    @fore_color.setter
    def fore_color(self, value: Color) -> None:
        self.fore_color_internal = OleColor.from_color(value)

    @property
    def fore_color_internal(self) -> OleColor:
        return self.Pr.fetch_attr(forms2attr.ForegroundColor)

    @fore_color_internal.setter
    def fore_color_internal(self, value: OleColor) -> None:
        self.Pr.set_attr(forms2attr.ForegroundColor, value)

    @property
    def group_name(self) -> str:
        return self.Pr.fetch_attr(forms2attr.GroupName)

    @group_name.setter
    def group_name(self, value: str) -> None:
        argumentutil.check_not_null(value, "GroupName")
        self.Pr.set_attr(forms2attr.GroupName, value)

    @property
    def id_internal(self) -> int:
        return self.Pr.fetch_attr(forms2attr.ID)

    @id_internal.setter
    def id_internal(self, value: int) -> None:
        self.Pr.set_attr(forms2attr.ID, value)

    @property
    def is_composite(self) -> bool:
        return False

    @property
    def mouse_icon(self) -> list[int]:
        return self.Pr.fetch_attr(forms2attr.MouseIcon)

    @mouse_icon.setter
    def mouse_icon(self, value: list[int]) -> None:
        self.Pr.set_attr(forms2attr.MouseIcon, value)

    @property
    def mouse_pointer(self) -> MousePointer:
        return self.Pr.fetch_attr(forms2attr.MousePointer)

    @mouse_pointer.setter
    def mouse_pointer(self, value: MousePointer) -> None:
        self.Pr.set_attr(forms2attr.MousePointer, value)

    @property
    def object_stream_size(self) -> int:
        return self.Pr.fetch_attr(forms2attr.ObjectStreamSize)

    @object_stream_size.setter
    def object_stream_size(self, value: int) -> None:
        self.Pr.set_attr(forms2attr.ObjectStreamSize, value)

    @property
    def picture(self) -> list[int]:
        return self.Pr.fetch_attr(forms2attr.Picture)

    @picture.setter
    def picture(self, value: list[int]) -> None:
        self.Pr.set_attr(forms2attr.Picture, value)

    @overload
    def read(self, storage: MemoryStorage, /) -> None: ...

    @overload
    def read(self, reader: BinaryReader, /) -> None: ...

    def read(self, storage: MemoryStorage | BinaryReader, /) -> None:
        if isinstance(storage, BinaryReader):
            OleControl.read(self, storage)
            return
        contents_stream = storage.get_stream_zero_positioned("contents")
        # WORDSNET-18787 Check ActiveX control has content stream.
        if contents_stream is not None:
            self.read(BinaryReader(contents_stream))

    @property
    def row_source(self) -> str:
        return self.Pr.fetch_attr(forms2attr.RowSource)

    @property
    def runtime_lic_key(self) -> str:
        return self.Pr.fetch_attr(forms2attr.RuntimeLicKey)

    @property
    def site_position(self) -> OlePosition:
        return self.Pr.fetch_attr(forms2attr.SitePosition)

    @site_position.setter
    def site_position(self, value: OlePosition) -> None:
        self.Pr.set_attr(forms2attr.SitePosition, value)

    @property
    def size(self) -> OleSize:
        return self.Pr.fetch_attr(forms2attr.Size)

    @size.setter
    def size(self, value: OleSize) -> None:
        self.Pr.set_attr(forms2attr.Size, value)

    @property
    def special_effect(self) -> SpecialEffect:
        return self.Pr.fetch_attr(forms2attr.SpecialEffect)

    @special_effect.setter
    def special_effect(self, value: SpecialEffect) -> None:
        self.Pr.set_attr(forms2attr.SpecialEffect, value)

    @property
    def tag(self) -> str:
        return self.Pr.fetch_attr(forms2attr.Tag)

    @property
    def take_focus_on_click(self) -> bool:
        return self.Pr.fetch_attr(forms2attr.TakeFocusOnClick)

    @take_focus_on_click.setter
    def take_focus_on_click(self, value: bool) -> None:
        self.Pr.set_attr(forms2attr.TakeFocusOnClick, value)

    @property
    def tooltip(self) -> str:
        return self.Pr.fetch_attr(forms2attr.Tooltips)

    @property
    def value(self) -> str:
        return self.Pr.fetch_attr(forms2attr.Value)

    @value.setter
    def value(self, value: str) -> None:
        self.Pr.set_attr(forms2attr.Value, value)

    @property
    def various_properties_bits(self) -> VariousPropertiesBits:
        return self.Pr.fetch_attr(forms2attr.VariousPropertyBits)

    @various_properties_bits.setter
    def various_properties_bits(self, value: VariousPropertiesBits) -> None:
        self.Pr.set_attr(forms2attr.VariousPropertyBits, value)

    @overload
    def write(self, storage: MemoryStorage, /) -> None: ...

    @overload
    def write(self, writer: BinaryWriter, /) -> int: ...

    def write(self, storage: MemoryStorage | BinaryWriter, /) -> None | int:
        if isinstance(storage, BinaryWriter):
            return OleControl.write(self, storage)
        stream = MemoryStream()
        self.write(BinaryWriter(stream))
        storage["contents"] = stream


from inspect import getattr_static as _static

Forms2OleControl.type = _static(Forms2OleControl, 'type_')
