from __future__ import annotations
from aspose.words_foss.rw.ole.activex.forms2.formcontrol_partial_part_1 import FormControl_partial_part_1
from enum import IntFlag

from aspose.words_foss.model.drawing.ole.forms2olecontrol import Forms2OleControl
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.ole.activex.forms2 import forms2attr
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.foundation.ss.memorystorage import MemoryStorage
    from aspose.words_foss.rw.ole.activex.forms2.types.clsidcacheindex import ClsidCacheIndex
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from dotnet.encoding import MemoryStream
    from aspose.words_foss.model.drawing.ole.forms2olecontrolcollection import Forms2OleControlCollection
    from aspose.words_foss.model.drawing.ole.forms2olecontroltype import Forms2OleControlType
    from aspose.words_foss.rw.ole.activex.forms2.formcontrolpr import FormControlPr
    from aspose.words_foss.rw.ole.activex.forms2.types.formflags import FormFlags
    from aspose.words_foss.rw.ole.activex.forms2.types.olesize import OleSize
    from aspose.words_foss.rw.ole.activex.forms2.olesiteconcretecontrol import OleSiteConcreteControl
    from aspose.words_foss.rw.ole.activex.forms2.siteclassinfo import SiteClassInfo
else:
    forms2attr = _lazy_import(globals(), 'forms2attr', 'aspose.words_foss.rw.ole.activex.forms2', 'forms2attr')
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')
    ClsidCacheIndex = _lazy_import(globals(), 'ClsidCacheIndex', 'aspose.words_foss.rw.ole.activex.forms2.types.clsidcacheindex', 'ClsidCacheIndex')
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    BinaryWriter = _lazy_import(globals(), 'BinaryWriter', 'dotnet.encoding', 'BinaryWriter')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    Forms2OleControlCollection = _lazy_import(globals(), 'Forms2OleControlCollection', 'aspose.words_foss.model.drawing.ole.forms2olecontrolcollection', 'Forms2OleControlCollection')
    Forms2OleControlType = _lazy_import(globals(), 'Forms2OleControlType', 'aspose.words_foss.model.drawing.ole.forms2olecontroltype', 'Forms2OleControlType')
    FormControlPr = _lazy_import(globals(), 'FormControlPr', 'aspose.words_foss.rw.ole.activex.forms2.formcontrolpr', 'FormControlPr')
    FormFlags = _lazy_import(globals(), 'FormFlags', 'aspose.words_foss.rw.ole.activex.forms2.types.formflags', 'FormFlags')
    OleSize = _lazy_import(globals(), 'OleSize', 'aspose.words_foss.rw.ole.activex.forms2.types.olesize', 'OleSize')
    OleSiteConcreteControl = _lazy_import(globals(), 'OleSiteConcreteControl', 'aspose.words_foss.rw.ole.activex.forms2.olesiteconcretecontrol', 'OleSiteConcreteControl')
    SiteClassInfo = _lazy_import(globals(), 'SiteClassInfo', 'aspose.words_foss.rw.ole.activex.forms2.siteclassinfo', 'SiteClassInfo')


class FormControl(FormControl_partial_part_1, Forms2OleControl):

    class FormPropMask(IntFlag):
        Unused1 = 1
        BackColor = 2
        ForeColor = 4
        NextAvailableID = 8
        Unused2 = 16
        Unused3 = 32
        BooleanProperties = 64
        BorderStyle = 128
        MousePointer = 256
        ScrollBars = 512
        DisplayedSize = 1024
        LogicalSize = 2048
        ScrollPosition = 4096
        GroupCnt = 8192
        Reserved = 16384
        MouseIcon = 32768
        Cycle = 65536
        SpecialEffect = 131072
        BorderColor = 262144
        Caption = 524288
        Font = 1048576
        Picture = 2097152
        Zoom = 4194304
        PictureAlignment = 8388608
        PictureTiling = 16777216
        PictureSizeMode = 33554432
        ShapeCookie = 67108864
        DrawBuffer = 134217728

    __version: int = 0x0400

    def __init__(self, name: str) -> None:
        super().__init__(name, FormControlPr())
        self.__child_nodes: Forms2OleControlCollection = Forms2OleControlCollection()
        self.__default_size: OleSize = OleSize.from_points(216, 216)
        self.size = self.__default_size

    @property
    def child_nodes(self) -> Forms2OleControlCollection:
        return self.__child_nodes

    @property
    def clsid_cache_index(self) -> ClsidCacheIndex:
        return ClsidCacheIndex.Form

    @property
    def clsid_virtual(self) -> str:
        return self._form_control_clsid

    @staticmethod
    def ensure_unique_id(control: Forms2OleControl, usedIds: HashSetGeneric[int]) -> None:
        id_ = control.id_internal
        while usedIds.contains(id_):
            id_ += 1

        usedIds.add(id_)
        control.id_internal = id_

    @property
    def is_composite(self) -> bool:
        return True

    @staticmethod
    def read_child_control(siteControl: OleSiteConcreteControl, objectReader: BinaryReader, storage: MemoryStorage) -> Forms2OleControl:
        forms2_ole_control = siteControl.get_forms_2_ole_control()
        if forms2_ole_control.is_composite:
            forms2_ole_control.read(storage[siteControl.storage_name])
        else:
            forms2_ole_control.read(objectReader)

        return forms2_ole_control

    @staticmethod
    def read_depth_type_count(reader: BinaryReader) -> int:
        start_pos = reader.base_stream.tell()

        # Ignore depth for a while.
        reader.read_byte()

        type_or_count = reader.read_byte()
        f_count = (type_or_count & 0x80) != 0
        # Ignore SITE_TYPE for a while.
        if f_count:
            reader.read_byte()

        return reader.base_stream.tell() - start_pos

    def read_site_classes(self, reader: BinaryReader) -> None:
        form_flags = FormFlags(self.Pr.fetch_attr(forms2attr.BooleanProperties))
        count_of_site_class_info = 0 if (form_flags & FormFlags.DontSaveClassTable) != 0 else reader.read_u_int_16()

        sites = [SiteClassInfo(reader) for _ in range(count_of_site_class_info)]

    def read_site_data(self, reader: BinaryReader, storage: MemoryStorage) -> None:
        self.read_site_classes(reader)

        count_of_sites = ((reader.read_u_int_32() + 2**31) & 0xFFFFFFFF) - 2**31

        # Skip CountOfBytes.
        reader.read_u_int_32()

        # Empty FormControl, nothing to read.
        if count_of_sites == 0:
            return

        # Read SiteDepthsAndTypes.
        length = self.read_depth_type_count(reader)

        # Read ArrayPadding.
        pad = 0 if length % 4 == 0 else 4 - length % 4
        reader.base_stream.seek(reader.base_stream.tell() + pad)

        # Read Sites.
        site_controls = [OleSiteConcreteControl(reader) for _ in range(count_of_sites)]

        # Read child controls.
        object_stream = storage.get_stream_zero_positioned("o")
        object_reader = BinaryReader(object_stream)

        position = 0
        for site_control in site_controls:
            self.child_nodes.add(self.read_child_control(site_control, object_reader, storage))

            position += site_control.object_stream_size
            object_reader.base_stream.seek(position)

    @property
    def type_(self) -> Forms2OleControlType:
        return Forms2OleControlType.Form

    @staticmethod
    def write_depth_type_count(writer: BinaryWriter, count: int) -> int:
        start_pos = writer.base_stream.tell()

        # Ignore depth for a while.
        depth = 0x00
        writer.write_byte(depth)

        # Not sure, but seems Word writes fCount = true, when count > 1.
        f_count = count > 1
        type_or_count = (count | (0x80 if f_count else 0x00)) & 0xFF
        writer.write_byte(type_or_count)

        if f_count:
            # 2.2.10.8 SITE_TYPE. Must be always set to 1.
            site_type = 1
            writer.write_byte(site_type)

        return writer.base_stream.tell() - start_pos

    def write_object_stream(self, storage: MemoryStorage) -> None:
        o_stream = MemoryStream()
        o_writer = BinaryWriter(o_stream)

        used_ids = HashSetGeneric()
        for i in range(self.child_nodes.count):
            child = self.child_nodes[i]
            self.ensure_unique_id(child, used_ids)

            if child.is_composite:
                # MemoryStorage childStorage = OleUtil.CreateOleObject(ChildNodes[i]).Data;
                child_storage = child.get_ole_object().data
                # [MS-OFORMS] 2.1.2.2.2 Embedded Parents.
                id_internal = child.id_internal
                child_storage_name = "i" + ("-" if id_internal < 0 else "") + format(abs(id_internal), "02d")
                storage[child_storage_name] = child_storage
            else:
                size = child.write(o_writer)
                # Update ObjectStreamSize, as we need it when we will write Sites.
                child.object_stream_size = size

        storage["o"] = o_stream

    def write_site_classes(self, writer: BinaryWriter) -> None:
        form_flags = FormFlags(self.Pr.fetch_attr(forms2attr.BooleanProperties))
        if (form_flags & FormFlags.DontSaveClassTable) == 0:
            writer.write_u_int_16(0)

    def write_site_data(self, writer: BinaryWriter) -> None:
        # Write ClassTables.
        self.write_site_classes(writer)

        # CountOfSites.
        writer.write_int_32(self.child_nodes.count)

        # CountOfBytes (write this later).
        count_of_bytes_pos = writer.base_stream.tell()
        writer.write_u_int_32(0x0)

        # Empty FormControl, nothing to write.
        if self.child_nodes.count == 0:
            return

        # Write SiteDepthsAndTypes.
        length = self.write_depth_type_count(writer, self.child_nodes.count)

        # Write ArrayPadding.
        pad = 0 if length % 4 == 0 else 4 - length % 4
        writer.write_bytes([0] * pad)

        # Write Sites.
        for i in range(self.child_nodes.count):
            OleSiteConcreteControl.write(writer, self.child_nodes[i])

        # Write CountOfBytes as the sum of the sizes, in bytes, of SiteDepthsAndTypes, ArrayPadding, and Sites.
        count_of_bytes = writer.base_stream.tell() - count_of_bytes_pos - 4
        writer.seek(count_of_bytes_pos, 0)
        writer.write_int_32(count_of_bytes)
        writer.seek(0, 2)