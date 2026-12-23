from __future__ import annotations
import os
from enum import IntFlag

from aspose.words_foss.rw.ole.activex.forms2.forms2attr import BitFlagsDX, ClickControlMode, DblClickControlMode, GridX, GridY
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from aspose.words_foss.model.drawing.ole.forms2olecontrol import Forms2OleControl
    from aspose.words_foss.rw.ole.activex.forms2.forms2pr import Forms2Pr
    from aspose.words_foss.rw.ole.activex.forms2.forms2prwriter import Forms2PrWriter
else:
    Forms2OleControl = _lazy_import(globals(), 'Forms2OleControl', 'aspose.words_foss.model.drawing.ole.forms2olecontrol', 'Forms2OleControl')
    Forms2PrWriter = _lazy_import(globals(), 'Forms2PrWriter', 'aspose.words_foss.rw.ole.activex.forms2.forms2prwriter', 'Forms2PrWriter')


class Forms2DesignExtender:
    class DesignExtenderPropMask(IntFlag): BitFlags = 1; GridX = 2; GridY = 4; ClickControlMode = 16; DblClickControlMode = 32

    @staticmethod
    def has_all_default_values(pr: Forms2Pr) -> bool:
        return (
            pr.is_default_value(BitFlagsDX)
            and pr.is_default_value(GridX)
            and pr.is_default_value(GridY)
            and pr.is_default_value(ClickControlMode)
            and pr.is_default_value(DblClickControlMode)
        )

    @staticmethod
    def read(reader: BinaryReader, pr: Forms2Pr) -> None:
        from aspose.words_foss.rw.ole.activex.forms2.forms2prreader import Forms2PrReader

        version = reader.read_int_16()

        reader.read_int_16()  # cbDesignExtender
        flags = Forms2DesignExtender.DesignExtenderPropMask(reader.read_u_int_32())

        pr_reader = Forms2PrReader(reader, pr)
        pr_reader.Flags = int(flags) & 0xFFFFFFFF

        pr_reader.read_data(int(Forms2DesignExtender.DesignExtenderPropMask.BitFlags), 4, BitFlagsDX)
        pr_reader.read_data(int(Forms2DesignExtender.DesignExtenderPropMask.GridX), 4, GridX)
        pr_reader.read_data(int(Forms2DesignExtender.DesignExtenderPropMask.GridY), 4, GridY)
        pr_reader.read_data(int(Forms2DesignExtender.DesignExtenderPropMask.ClickControlMode), 4, ClickControlMode)
        pr_reader.read_data(int(Forms2DesignExtender.DesignExtenderPropMask.DblClickControlMode), 4, DblClickControlMode)

        pr_reader.read_padding(4)

    @staticmethod
    def write(writer: BinaryWriter, pr: Forms2Pr) -> None:
        start_pos = ((writer.base_stream.tell() + 2**31) & 0xFFFFFFFF) - 2**31

        writer.write_int_16(Forms2OleControl.Forms2Version)

        # The size of data and property flag will be calculated and written later.
        writer.seek(2, os.SEEK_CUR)  # cbDesignExtender
        writer.seek(4, os.SEEK_CUR)  # PropMask

        pr_writer = Forms2PrWriter(writer, pr)
        flags = 0
        flags |= (int(Forms2DesignExtender.DesignExtenderPropMask.BitFlags) if pr_writer.write(BitFlagsDX, 4) else 0)
        flags |= (int(Forms2DesignExtender.DesignExtenderPropMask.GridX) if pr_writer.write(GridX, 4) else 0)
        flags |= (int(Forms2DesignExtender.DesignExtenderPropMask.GridY) if pr_writer.write(GridY, 4) else 0)
        flags |= (int(Forms2DesignExtender.DesignExtenderPropMask.ClickControlMode) if pr_writer.write(ClickControlMode, 4) else 0)
        flags |= (int(Forms2DesignExtender.DesignExtenderPropMask.DblClickControlMode) if pr_writer.write(DblClickControlMode, 4) else 0)

        # Write padding to the end, so the size of written data is divisible by 4.
        pr_writer.write_padding(4)

        # Write cbDesignExtender and PropMask.
        pr_writer.write_data_size_and_prop_mask(start_pos, flags)