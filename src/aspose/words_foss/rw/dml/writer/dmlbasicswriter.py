from __future__ import annotations
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import formatterpal
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.drawing.core.dml import dmlpercentageutil
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
else:
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    dmlpercentageutil = _lazy_import(globals(), 'dmlpercentageutil', 'aspose.words_foss.model.drawing.core.dml', 'dmlpercentageutil')


def write_color(elemName: str, color: DrColor, builder: NrxXmlBuilder, compliance: OoxmlComplianceCore) -> None:
    is_iso_strict = compliance == OoxmlComplianceCore.IsoStrict

    builder.start_element(elemName)

    builder.start_element("a:srgbClr")

    builder.write_attribute("val", formatterpal.int_to_str_x_8(color.to_argb())[2:])

    alpha_max_value = 0xff
    if color.a != alpha_max_value:
        builder.start_element("a:alpha")
        builder.write_attribute(
            "val",
            dmlpercentageutil.to_percent_or_dml_percent(color.a / alpha_max_value, is_iso_strict),
        )
        builder.end_element()

    builder.end_element()  # srgbClr

    builder.end_element()  # elemName


def write_cx_cy(elemName: str, cx: int, cy: int, builder: NrxXmlBuilder) -> None:
    builder.start_element(elemName)
    builder.write_attribute("cx", cx)
    builder.write_attribute("cy", cy)
    builder.end_element()


def write_dx_dy_dz(elemName: str, dx: float, dy: float, dz: float, builder: NrxXmlBuilder) -> None:
    builder.start_element(elemName)
    builder.write_attribute("dx", dx)
    builder.write_attribute("dy", dy)
    builder.write_attribute("dz", dz)
    builder.end_element()


def write_xy(elemName: str, x: int, y: int, builder: NrxXmlBuilder) -> None:
    builder.start_element(elemName)
    builder.write_attribute("x", x)
    builder.write_attribute("y", y)
    builder.end_element()


def write_xyz(elemName: str, x: float, y: float, z: float, builder: NrxXmlBuilder) -> None:
    builder.start_element(elemName)
    builder.write_attribute("x", x)
    builder.write_attribute("y", y)
    builder.write_attribute("z", z)
    builder.end_element()