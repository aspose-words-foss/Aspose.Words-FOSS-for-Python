from __future__ import annotations
from enum import IntFlag
from typing import overload

from aspose.words_foss.rw.ole.activex.forms2.formcontrol import FormControl
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.ss.memorystorage import MemoryStorage
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from dotnet.encoding import MemoryStream
    from aspose.words_foss.rw.ole.activex.forms2 import forms2attr
    from aspose.words_foss.model.drawing.ole.forms2olecontrol import Forms2OleControl
    from aspose.words_foss.model.drawing.ole.forms2olecontroltype import Forms2OleControlType
    from aspose.words_foss.rw.ole.activex.forms2.forms2prwriter import Forms2PrWriter
    from aspose.words_foss.model.drawing.ole.olecontrol import OleControl
    from aspose.words_foss.rw.ole.activex.forms2.types.olesize import OleSize
    from aspose.words_foss.model.drawing.ole.pagecollection import PageCollection
else:
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    BinaryWriter = _lazy_import(globals(), 'BinaryWriter', 'dotnet.encoding', 'BinaryWriter')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    forms2attr = _lazy_import(globals(), 'forms2attr', 'aspose.words_foss.rw.ole.activex.forms2', 'forms2attr')
    Forms2OleControl = _lazy_import(globals(), 'Forms2OleControl', 'aspose.words_foss.model.drawing.ole.forms2olecontrol', 'Forms2OleControl')
    Forms2OleControlType = _lazy_import(globals(), 'Forms2OleControlType', 'aspose.words_foss.model.drawing.ole.forms2olecontroltype', 'Forms2OleControlType')
    Forms2PrWriter = _lazy_import(globals(), 'Forms2PrWriter', 'aspose.words_foss.rw.ole.activex.forms2.forms2prwriter', 'Forms2PrWriter')
    OleControl = _lazy_import(globals(), 'OleControl', 'aspose.words_foss.model.drawing.ole.olecontrol', 'OleControl')
    OleSize = _lazy_import(globals(), 'OleSize', 'aspose.words_foss.rw.ole.activex.forms2.types.olesize', 'OleSize')
    PageCollection = _lazy_import(globals(), 'PageCollection', 'aspose.words_foss.model.drawing.ole.pagecollection', 'PageCollection')


class MultiPageControl(FormControl):
    class MultiPagePropMask(IntFlag):
        Unused1 = 1
        PageCount = 2
        ID = 4
        Flags = 8

    class PagePropMask(IntFlag):
        Unused1 = 1
        TransitionEffect = 2
        TransitionPeriod = 4

    def __init__(self, name: str) -> None:
        self.__pages: PageCollection | None = None
        super().__init__(name)
        self.__default_size: OleSize = OleSize.from_points(144, 108)
        self.size = self.__default_size

    @property
    def pages(self) -> PageCollection:
        if self.__pages is None:
            self.__pages = PageCollection(self.child_nodes)

        return self.__pages

    @property
    def clsid_virtual(self) -> str:
        return OleControl._multi_page_control_clsid

    @property
    def is_composite(self) -> bool:
        return True

    @overload
    def read(self, storage: MemoryStorage, /) -> None: ...
    @overload
    def read(self, reader: BinaryReader, /) -> None: ...
    def read(self, storage: MemoryStorage | BinaryReader, /) -> None:
        if isinstance(storage, BinaryReader):
            FormControl.read(self, storage)
            return

        self.read_form_control(storage)

        x_stream = storage.get_stream_zero_positioned("x")
        x_reader = BinaryReader(x_stream)

        # The first PageProperties in the array MUST be ignored. [MS-OFORMS] 2.1.2.3 MultiPage Control Structure.
        MultiPageControl.read_page_properties(x_reader, FormControl(""))

        # Read the rest of page properties.
        for child_node in self.child_nodes:
            if child_node.type_ == Forms2OleControlType.Form:
                MultiPageControl.read_page_properties(x_reader, child_node)

        self.read_multi_page_properties(x_reader)

    def read_multi_page_properties(self, reader: BinaryReader) -> None:
        version = reader.read_u_int_16()

        # cbMultiPage
        reader.read_u_int_16()
        flags = MultiPageControl.MultiPagePropMask(reader.read_u_int_32())

        from aspose.words_foss.rw.ole.activex.forms2.forms2prreader import Forms2PrReader

        pr_reader = Forms2PrReader(reader, self.Pr)
        pr_reader.Flags = int(flags)

        # Data block.
        pr_reader.read_data(
            int(MultiPageControl.MultiPagePropMask.PageCount), 4, forms2attr.PageCount
        )
        # This is ID of child TabStrip. I think we can skip it, as it was already set when we read Sites.
        pr_reader.skip_data(int(MultiPageControl.MultiPagePropMask.ID), 4)

        # Set Flag if this property is NOT the file format default. [MS-OFORMS] 2.2.6.2 MultiPagePropertiesPropMask.
        self.Pr.set_attr_if_not_default(
            forms2attr.Flags,
            (int(flags) & int(MultiPageControl.MultiPagePropMask.Flags)) == 0,
        )

    @staticmethod
    def read_page_properties(reader: BinaryReader, page: Forms2OleControl) -> None:
        version = reader.read_u_int_16()

        # cbPage
        reader.read_u_int_16()
        flags = MultiPageControl.PagePropMask(reader.read_u_int_32())

        from aspose.words_foss.rw.ole.activex.forms2.forms2prreader import Forms2PrReader

        pr_reader = Forms2PrReader(reader, page.Pr)
        pr_reader.Flags = int(flags)

        # Data block.
        pr_reader.read_data(
            int(MultiPageControl.PagePropMask.TransitionEffect), 4, forms2attr.TransitionEffect
        )
        pr_reader.read_data(
            int(MultiPageControl.PagePropMask.TransitionPeriod), 4, forms2attr.TransitionPeriod
        )

    @property
    def type_(self) -> Forms2OleControlType:
        return Forms2OleControlType.MultiPage

    @property
    def user_type(self) -> str:
        return "Microsoft Forms 2.0 Form"

    @overload
    def write(self, storage: MemoryStorage, /) -> None: ...
    @overload
    def write(self, writer: BinaryWriter, /) -> int: ...
    def write(self, storage: MemoryStorage | BinaryWriter, /) -> None | int:
        if isinstance(storage, BinaryWriter):
            return FormControl.write(self, storage)

        self.write_form_control(storage)

        x_stream = MemoryStream()
        x_writer = BinaryWriter(x_stream)

        # The first PageProperties in the array MUST be ignored, so write dummy page.
        MultiPageControl.write_page_properties(x_writer, FormControl(""))

        # Write pages.
        pages_count = 0
        for child_node in self.child_nodes:
            if child_node.type_ == Forms2OleControlType.Form:
                MultiPageControl.write_page_properties(x_writer, child_node)
                pages_count += 1

        # Update pages count.
        if pages_count > 0:
            self.Pr[forms2attr.PageCount] = pages_count

        self.write_multi_page_properties(x_writer)

        storage["x"] = x_stream
        return None

    def write_multi_page_properties(self, writer: BinaryWriter) -> None:
        start_pos = ((int(writer.base_stream.tell()) + 2**31) & 0xFFFFFFFF) - 2**31

        writer.write_int_16(Forms2OleControl.Forms2Version)

        # The size of data and property flags will be written later.
        writer.seek(2, 1)  # cbMultiPage
        writer.seek(4, 1)  # MultiPagePropMask

        pr_writer = Forms2PrWriter(writer, self.Pr)

        flags = 0
        if pr_writer.write(forms2attr.PageCount, 4):
            flags |= int(MultiPageControl.MultiPagePropMask.PageCount)

        # Here we need to write ID of a child TabStrip.
        for child_node in self.child_nodes:
            if child_node.type_ == Forms2OleControlType.TabStrip:
                pr_writer.write(child_node.id_internal & 0xFFFFFFFF)
                flags |= int(MultiPageControl.MultiPagePropMask.ID)

                break

        # Specifies whether the value of the Flags property is NOT the file format default.
        if not self.Pr.is_default_value(forms2attr.Flags):
            flags |= int(MultiPageControl.MultiPagePropMask.Flags)

        # Write cbMultiPage and PropMask.
        pr_writer.write_data_size_and_prop_mask(start_pos, flags)

        # At the very end we must write IDs of Pages.
        for child_node in self.child_nodes:
            if child_node.type_ == Forms2OleControlType.Form:
                pr_writer.write(child_node.id_internal & 0xFFFFFFFF)

    @staticmethod
    def write_page_properties(writer: BinaryWriter, page: Forms2OleControl) -> None:
        start_pos = ((int(writer.base_stream.tell()) + 2**31) & 0xFFFFFFFF) - 2**31

        writer.write_int_16(Forms2OleControl.Forms2Version)

        # The size of data and property flags will be written later.
        writer.seek(2, 1)  # cbPage
        writer.seek(4, 1)  # PagePropMask

        pr_writer = Forms2PrWriter(writer, page.Pr)

        flags = 0
        if pr_writer.write(forms2attr.TransitionEffect, 4):
            flags |= int(MultiPageControl.PagePropMask.TransitionEffect)
        if pr_writer.write(forms2attr.TransitionPeriod, 4):
            flags |= int(MultiPageControl.PagePropMask.TransitionPeriod)

        # Write cbPage and PropMask.
        pr_writer.write_data_size_and_prop_mask(start_pos, flags)