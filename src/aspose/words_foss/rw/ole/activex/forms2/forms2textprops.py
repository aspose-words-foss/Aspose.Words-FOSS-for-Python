from __future__ import annotations
import os
from enum import IntFlag

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from aspose.words_foss.rw.ole.activex.forms2 import forms2attr
    from aspose.words_foss.model.drawing.ole.forms2olecontrol import Forms2OleControl
    from aspose.words_foss.rw.ole.activex.forms2.forms2pr import Forms2Pr
else:
    forms2attr = _lazy_import(globals(), 'forms2attr', 'aspose.words_foss.rw.ole.activex.forms2', 'forms2attr')
    Forms2OleControl = _lazy_import(globals(), 'Forms2OleControl', 'aspose.words_foss.model.drawing.ole.forms2olecontrol', 'Forms2OleControl')


class Forms2TextProps:
    Guid: str = "afc20920-da4e-11ce-b943-00aa006887b4"

    class TextPropsPropMask(IntFlag):
        FontName = 1
        FontEffects = 2
        FontHeight = 4
        FontCharSet = 16
        FontPitchAndFamily = 32
        ParagraphAlign = 64
        FontWeight = 128

    @staticmethod
    def has_all_default_values(pr: Forms2Pr) -> bool:
        return (
            pr.is_default_value(forms2attr.FontEffects)
            and pr.is_default_value(forms2attr.FontHeight)
            and pr.is_default_value(forms2attr.FontCharSet)
            and pr.is_default_value(forms2attr.FontPitchAndFamily)
            and pr.is_default_value(forms2attr.ParagraphAlign)
            and pr.is_default_value(forms2attr.FontWeight)
            and pr.is_default_value(forms2attr.FontName)
        )

    @staticmethod
    def read(reader: BinaryReader, pr: Forms2Pr) -> None:
        from aspose.words_foss.rw.ole.activex.forms2.forms2prreader import Forms2PrReader

        prop_mask = Forms2TextProps.TextPropsPropMask

        version = reader.read_int_16()

        reader.read_int_16()  # cbTextProps
        flags = reader.read_u_int_32()

        pr_reader = Forms2PrReader(reader, pr)
        pr_reader.Flags = flags

        c_font_name = pr_reader.read_data(prop_mask.FontName, 4)
        pr_reader.read_data(prop_mask.FontEffects, 4, forms2attr.FontEffects)
        pr_reader.read_data(prop_mask.FontHeight, 4, forms2attr.FontHeight)
        pr_reader.read_data(prop_mask.FontCharSet, 1, forms2attr.FontCharSet)
        pr_reader.read_data(
            prop_mask.FontPitchAndFamily, 1, forms2attr.FontPitchAndFamily
        )
        pr_reader.read_data(prop_mask.ParagraphAlign, 1, forms2attr.ParagraphAlign)
        pr_reader.read_data(prop_mask.FontWeight, 2, forms2attr.FontWeight)

        pr_reader.read_string(prop_mask.FontName, c_font_name, forms2attr.FontName)

        pr_reader.read_padding(4)

    @staticmethod
    def write(writer: BinaryWriter, pr: Forms2Pr) -> None:
        from aspose.words_foss.rw.ole.activex.forms2.forms2prwriter import Forms2PrWriter

        prop_mask = Forms2TextProps.TextPropsPropMask

        start_pos = ((writer.base_stream.tell() + 2**31) & 0xFFFFFFFF) - 2**31

        writer.write_int_16(Forms2OleControl.Forms2Version)

        # The size of data and property flag will be calculated and written later.
        writer.seek(2, os.SEEK_CUR)  # cbTextProps
        writer.seek(4, os.SEEK_CUR)  # PropMask

        pr_writer = Forms2PrWriter(writer, pr)
        flags = 0
        font_name = pr_writer.write_count_of_bytes_with_compression_flag(
            pr.fetch_attr(forms2attr.FontName)
        )
        if pr_writer.write(forms2attr.FontEffects, 4):
            flags |= prop_mask.FontEffects
        if pr_writer.write(forms2attr.FontHeight, 4):
            flags |= prop_mask.FontHeight
        if pr_writer.write(forms2attr.FontCharSet, 1):
            flags |= prop_mask.FontCharSet
        if pr_writer.write(forms2attr.FontPitchAndFamily, 1):
            flags |= prop_mask.FontPitchAndFamily
        if pr_writer.write(forms2attr.ParagraphAlign, 1):
            flags |= prop_mask.ParagraphAlign
        if pr_writer.write(forms2attr.FontWeight, 2):
            flags |= prop_mask.FontWeight

        # Write padding to the end, so the size of written data is divisible by 4.
        pr_writer.write_padding(4)

        # ExtraData block.
        if pr_writer.write_bytes(font_name, 4):
            flags |= prop_mask.FontName

        # Write padding to the end, so the size of written data is divisible by 4.
        pr_writer.write_padding(4)

        # Write cbTextProps and PropMask.
        pr_writer.write_data_size_and_prop_mask(start_pos, flags)