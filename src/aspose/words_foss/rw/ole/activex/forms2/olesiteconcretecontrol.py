from __future__ import annotations
import os
from enum import IntFlag
from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.ole.activex.forms2 import forms2attr
    from aspose.words_foss.rw.ole.activex.forms2.types.clsidcacheindex import ClsidCacheIndex
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from dotnet.exceptions import InvalidOperationException
    from dotnet.globalization import CultureInfo
    from dotnet.globalization import NumberFormatting
    from aspose.words_foss.model.drawing.ole.forms2olecontroltype import Forms2OleControlType
    from aspose.words_foss.rw.ole.activex.forms2.forms2pr import Forms2Pr
else:
    forms2attr = _lazy_import(globals(), 'forms2attr', 'aspose.words_foss.rw.ole.activex.forms2', 'forms2attr')
    ClsidCacheIndex = _lazy_import(globals(), 'ClsidCacheIndex', 'aspose.words_foss.rw.ole.activex.forms2.types.clsidcacheindex', 'ClsidCacheIndex')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    CultureInfo = _lazy_import(globals(), 'CultureInfo', 'dotnet.globalization', 'CultureInfo')
    NumberFormatting = _lazy_import(globals(), 'NumberFormatting', 'dotnet.globalization', 'NumberFormatting')
    Forms2OleControlType = _lazy_import(globals(), 'Forms2OleControlType', 'aspose.words_foss.model.drawing.ole.forms2olecontroltype', 'Forms2OleControlType')
    Forms2Pr = _lazy_import(globals(), 'Forms2Pr', 'aspose.words_foss.rw.ole.activex.forms2.forms2pr', 'Forms2Pr')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.ole.forms2olecontrol import Forms2OleControl


class OleSiteConcreteControl:
    __version: int = 0

    class SitePropMask(IntFlag):
        Name = 1
        Tag = 2
        ID = 4
        HelpContextID = 8
        BitFlags = 16
        ObjectStreamSize = 32
        TabIndex = 64
        ClsidCacheIndex = 128
        Position = 256
        GroupID = 512
        Unused1 = 1024
        ControlTipText = 2048
        RuntimeLicKey = 4096
        ControlSource = 8192
        RowSource = 16384

    def __init__(self, reader: BinaryReader) -> None:
        from aspose.words_foss.rw.ole.activex.forms2.forms2prreader import Forms2PrReader

        site_prop_mask = OleSiteConcreteControl.SitePropMask
        self.__pr: Forms2Pr = Forms2Pr()

        version = reader.read_u_int_16()

        # cbSite
        reader.read_u_int_16()
        flags = site_prop_mask(reader.read_u_int_32())

        pr_reader = Forms2PrReader(reader, self.__pr)
        pr_reader.Flags = int(flags)

        c_name = pr_reader.read_data(int(site_prop_mask.Name), 4)
        c_tag = pr_reader.read_data(int(site_prop_mask.Tag), 4)
        pr_reader.read_data(int(site_prop_mask.ID), 4, forms2attr.ID)
        pr_reader.read_data(int(site_prop_mask.HelpContextID), 4, forms2attr.HelpContextID)
        pr_reader.read_data(int(site_prop_mask.BitFlags), 4, forms2attr.BitFlagsSite)
        pr_reader.read_data(int(site_prop_mask.ObjectStreamSize), 4, forms2attr.ObjectStreamSize)
        pr_reader.read_data(int(site_prop_mask.TabIndex), 2, forms2attr.TabIndex)
        pr_reader.read_data(int(site_prop_mask.ClsidCacheIndex), 2, forms2attr.ClsidCacheIndex)
        pr_reader.read_data(int(site_prop_mask.GroupID), 2, forms2attr.GroupID)

        c_tip_text = pr_reader.read_data(int(site_prop_mask.ControlTipText), 4)
        c_runtime_lic_key = pr_reader.read_data(int(site_prop_mask.RuntimeLicKey), 4)
        c_control_source = pr_reader.read_data(int(site_prop_mask.ControlSource), 4)
        c_row_source = pr_reader.read_data(int(site_prop_mask.RowSource), 4)

        pr_reader.read_string(int(site_prop_mask.Name), c_name, forms2attr.Name)
        pr_reader.read_string(int(site_prop_mask.Tag), c_tag, forms2attr.Tag)

        pr_reader.read_bytes(int(site_prop_mask.Position), 8, forms2attr.SitePosition)

        pr_reader.read_string(int(site_prop_mask.ControlTipText), c_tip_text, forms2attr.ControlTipText)
        pr_reader.read_string(int(site_prop_mask.RuntimeLicKey), c_runtime_lic_key, forms2attr.RuntimeLicKey)
        pr_reader.read_string(int(site_prop_mask.ControlSource), c_control_source, forms2attr.ControlSource)
        pr_reader.read_string(int(site_prop_mask.RowSource), c_row_source, forms2attr.RowSource)

        pr_reader.read_padding(4)

    @property
    def clsid_cache_index(self) -> ClsidCacheIndex:
        return ClsidCacheIndex(self.__pr.fetch_attr(forms2attr.ClsidCacheIndex))

    @staticmethod
    def clsid_cache_index_to_type(clsidCacheIndex: ClsidCacheIndex) -> Forms2OleControlType:
        mapping = {
            ClsidCacheIndex.OptionButton: Forms2OleControlType.OptionButton,
            ClsidCacheIndex.Label: Forms2OleControlType.Label,
            ClsidCacheIndex.TextBox: Forms2OleControlType.Textbox,
            ClsidCacheIndex.CheckBox: Forms2OleControlType.CheckBox,
            ClsidCacheIndex.ToggleButton: Forms2OleControlType.ToggleButton,
            ClsidCacheIndex.SpinButton: Forms2OleControlType.SpinButton,
            ClsidCacheIndex.ComboBox: Forms2OleControlType.ComboBox,
            ClsidCacheIndex.Frame: Forms2OleControlType.Frame,
            ClsidCacheIndex.MultiPage: Forms2OleControlType.MultiPage,
            ClsidCacheIndex.CommandButton: Forms2OleControlType.CommandButton,
            ClsidCacheIndex.Image: Forms2OleControlType.Image,
            ClsidCacheIndex.ScrollBar: Forms2OleControlType.ScrollBar,
            ClsidCacheIndex.TabStrip: Forms2OleControlType.TabStrip,
            ClsidCacheIndex.ListBox: Forms2OleControlType.ListBox,
            ClsidCacheIndex.Form: Forms2OleControlType.Form,
        }
        if clsidCacheIndex in mapping:
            return mapping[clsidCacheIndex]
        message = "Unexpected ClsidCacheIndex: " + ClsidCacheIndex(clsidCacheIndex).name
        raise InvalidOperationException(message)

    def get_forms_2_ole_control(self) -> "Forms2OleControl":
        from aspose.words_foss.model.drawing.ole.forms2olecontrol import Forms2OleControl

        forms_2_ole_control = Forms2OleControl.create(self.type_, self.name)
        self.pr.copy_to(forms_2_ole_control.Pr)
        return forms_2_ole_control

    @property
    def name(self) -> str:
        return self.__pr.fetch_attr(forms2attr.Name)

    @property
    def object_stream_size(self) -> int:
        value = int(self.__pr.fetch_attr(forms2attr.ObjectStreamSize))
        return ((value + 2**31) & 0xFFFFFFFF) - 2**31

    @property
    def pr(self) -> Forms2Pr:
        return self.__pr

    @property
    def storage_name(self) -> str:
        id_value = int(self.__pr.fetch_attr(forms2attr.ID))
        return "i" + NumberFormatting.int32(id_value, "d2", CultureInfo.current_culture)

    @property
    def type_(self) -> Forms2OleControlType:
        return self.clsid_cache_index_to_type(self.clsid_cache_index)

    @staticmethod
    def write(writer: BinaryWriter, control: "Forms2OleControl") -> None:
        from aspose.words_foss.rw.ole.activex.forms2.forms2prwriter import Forms2PrWriter

        site_prop_mask = OleSiteConcreteControl.SitePropMask
        start_pos = ((writer.base_stream.tell() + 2**31) & 0xFFFFFFFF) - 2**31

        writer.write_u_int_16(OleSiteConcreteControl.__version)

        # The size of data and property flags will be written later.
        writer.seek(2, os.SEEK_CUR)  # cbSite
        writer.seek(4, os.SEEK_CUR)  # SitePropMask

        pr_writer = Forms2PrWriter(writer, control.Pr)

        # Update clsidCacheIndex from the actual type of the control,
        # as it can be missed in case when control was created from the scratch.
        if control.Pr.is_default_value(forms2attr.ClsidCacheIndex):
            control.Pr[forms2attr.ClsidCacheIndex] = control.clsid_cache_index

        flags = 0
        name = pr_writer.write_count_of_bytes_with_compression_flag(control.name)
        tag = pr_writer.write_count_of_bytes_with_compression_flag(control.tag)
        flags |= int(site_prop_mask.ID) if pr_writer.write(forms2attr.ID, 4) else 0
        flags |= int(site_prop_mask.HelpContextID) if pr_writer.write(forms2attr.HelpContextID, 4) else 0
        flags |= int(site_prop_mask.BitFlags) if pr_writer.write(forms2attr.BitFlagsSite, 4) else 0
        flags |= int(site_prop_mask.ObjectStreamSize) if pr_writer.write(forms2attr.ObjectStreamSize, 4) else 0
        flags |= int(site_prop_mask.TabIndex) if pr_writer.write(forms2attr.TabIndex, 2) else 0
        flags |= int(site_prop_mask.ClsidCacheIndex) if pr_writer.write(forms2attr.ClsidCacheIndex, 2) else 0
        flags |= int(site_prop_mask.GroupID) if pr_writer.write(forms2attr.GroupID, 2) else 0
        tooltip = pr_writer.write_count_of_bytes_with_compression_flag(control.tooltip)
        lic = pr_writer.write_count_of_bytes_with_compression_flag(control.runtime_lic_key)
        control_source = pr_writer.write_count_of_bytes_with_compression_flag(control.control_source)
        row_source = pr_writer.write_count_of_bytes_with_compression_flag(control.row_source)

        # Write padding to the end, so the size of written data is divisible by 4.
        pr_writer.write_padding(4)

        # Extra data block.
        flags |= int(site_prop_mask.Name) if pr_writer.write_bytes(name, 4) else 0
        flags |= int(site_prop_mask.Tag) if pr_writer.write_bytes(tag, 4) else 0
        flags |= int(site_prop_mask.Position) if pr_writer.write(forms2attr.SitePosition, 8) else 0
        flags |= int(site_prop_mask.ControlTipText) if pr_writer.write_bytes(tooltip, 4) else 0
        flags |= int(site_prop_mask.RuntimeLicKey) if pr_writer.write_bytes(lic, 4) else 0
        flags |= int(site_prop_mask.ControlSource) if pr_writer.write_bytes(control_source, 4) else 0
        flags |= int(site_prop_mask.RowSource) if pr_writer.write_bytes(row_source, 4) else 0

        pr_writer.write_padding(4)

        # Write cbSite and SitePropMask.
        pr_writer.write_data_size_and_prop_mask(start_pos, flags)