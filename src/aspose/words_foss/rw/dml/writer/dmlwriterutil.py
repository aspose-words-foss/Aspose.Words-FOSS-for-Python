from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.dml.writer import dmlnamespaceutil
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.drawing.core.dml.dmladjustablepoint import DmlAdjustablePoint
    from aspose.words_foss.model.drawing.core.dml.fills.dmlpercentageoffsetrectangle import DmlPercentageOffsetRectangle
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
else:
    dmlnamespaceutil = _lazy_import(globals(), 'dmlnamespaceutil', 'aspose.words_foss.rw.dml.writer', 'dmlnamespaceutil')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')


def write_dml_adjustable_point(point: DmlAdjustablePoint, builder: NrxXmlBuilder) -> None:
    builder.write_element_with_attributes("a:pt", "x", point.x.string, "y", point.y.string)


def write_percent_attribute_if_not_zero(prefix: str, attributeName: str, value: float, builder: NrxXmlBuilder, isIsoStrict: bool) -> None:
    from aspose.words_foss.model.drawing.core.dml import dmlpercentageutil

    if mathutil.double_to_int(dmlpercentageutil.to_dml_percent(value)) != 0:
        builder.write_attribute(
            dmlnamespaceutil.get_attr_name(prefix, attributeName),
            dmlpercentageutil.to_percent_or_dml_percent(value, isIsoStrict))


def write_percentage_offset_rectangle(rect: DmlPercentageOffsetRectangle, prefix: str, tagName: str, writeEmpty: bool, builder: NrxXmlBuilder, isIsoStrict: bool) -> None:
    if rect.is_empty and not writeEmpty:
        return

    tag_name_with_prefix = ('' if prefix is None else prefix) + ':' + ('' if tagName is None else tagName)

    builder.start_element(tag_name_with_prefix)
    if not rect.is_empty:
        write_percent_attribute_if_not_zero(prefix, "l", rect.left_offset, builder, isIsoStrict)
        write_percent_attribute_if_not_zero(prefix, "t", rect.top_offset, builder, isIsoStrict)
        write_percent_attribute_if_not_zero(prefix, "r", rect.right_offset, builder, isIsoStrict)
        write_percent_attribute_if_not_zero(prefix, "b", rect.bottom_offset, builder, isIsoStrict)
    builder.end_element(tag_name_with_prefix)