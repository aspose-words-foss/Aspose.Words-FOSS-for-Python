from __future__ import annotations
from aspose.words_foss.rw.nrx.nrxtableutil import nrx_to_table_style_options
from aspose.words_foss.model.nrx.nrxxmlutil import hex_to_int
from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_props
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import bitutil
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.model.tables.tablestyleoptions import TableStyleOptions
else:
    bitutil = _lazy_import(globals(), 'bitutil', 'aspose.foundation.base', 'bitutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    TableStyleOptions = _lazy_import(globals(), 'TableStyleOptions', 'aspose.words_foss.model.tables.tablestyleoptions', 'TableStyleOptions')


def read_table_style_look(xmlReader: NrxXmlReader, complianceInfo: OoxmlComplianceInfo) -> TableStyleOptions:
    if _fast_paths.ENABLED:
        options = _fast_props.read_table_style_look(xmlReader, complianceInfo)
        if options is not _fast_paths.DECLINED:
            return options
    return _read_table_style_look_port(xmlReader, complianceInfo)

def _read_table_style_look_port(xmlReader: NrxXmlReader, complianceInfo: OoxmlComplianceInfo) -> TableStyleOptions:
    result = TableStyleOptions.Default
    initial_val = xmlReader.read_val()
    if stringutil.has_chars(initial_val):
        result = nrx_to_table_style_options(hex_to_int(initial_val))

    while xmlReader.move_to_next_attribute():
        local_name = xmlReader.local_name
        if local_name == "firstRow":
            complianceInfo.mark_as_iso_transitional()
            result = TableStyleOptions(bitutil.set_bit(int(result), int(TableStyleOptions.FirstRow), xmlReader.value_as_bool))
        elif local_name == "firstColumn":
            complianceInfo.mark_as_iso_transitional()
            result = TableStyleOptions(bitutil.set_bit(int(result), int(TableStyleOptions.FirstColumn), xmlReader.value_as_bool))
        elif local_name == "lastColumn":
            complianceInfo.mark_as_iso_transitional()
            result = TableStyleOptions(bitutil.set_bit(int(result), int(TableStyleOptions.LastColumn), xmlReader.value_as_bool))
        elif local_name == "lastRow":
            complianceInfo.mark_as_iso_transitional()
            result = TableStyleOptions(bitutil.set_bit(int(result), int(TableStyleOptions.LastRow), xmlReader.value_as_bool))
        elif local_name == "noHBand":
            complianceInfo.mark_as_iso_transitional()
            # In the model this is inverted.
            result = TableStyleOptions(bitutil.set_bit(int(result), int(TableStyleOptions.RowBands), not xmlReader.value_as_bool))
        elif local_name == "noVBand":
            complianceInfo.mark_as_iso_transitional()
            # In the model this is inverted.
            result = TableStyleOptions(bitutil.set_bit(int(result), int(TableStyleOptions.ColumnBands), not xmlReader.value_as_bool))

    return result
