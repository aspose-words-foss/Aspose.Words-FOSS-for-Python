from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from dotnet.drawing import Point
    from dotnet.drawing import Rectangle
    from dotnet.drawing import Size
    from aspose.words_foss.rw.docx.reader.docxxmlreader import DocxXmlReader
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.model.drawing.core.shapepr import ShapePr
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.model.document import warningstrings
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    Point = _lazy_import(globals(), 'Point', 'dotnet.drawing', 'Point')
    Rectangle = _lazy_import(globals(), 'Rectangle', 'dotnet.drawing', 'Rectangle')
    Size = _lazy_import(globals(), 'Size', 'dotnet.drawing', 'Size')
    NrxXmlReader = _lazy_import(globals(), 'NrxXmlReader', 'aspose.words_foss.model.nrx.nrxxmlreader', 'NrxXmlReader')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')


def read_cx_cy(reader: NrxXmlReader, complianceInfo: OoxmlComplianceInfo) -> Size:
    cx = 0
    cy = 0

    # Has attributes only.
    while reader.move_to_next_attribute():
        name = reader.local_name
        if name == "cx":
            cx = mathutil.double_to_int(reader.get_value_as_emus(complianceInfo))
        elif name == "cy":
            cy = mathutil.double_to_int(reader.get_value_as_emus(complianceInfo))
        else:
            reader.warn(
                WarningType.UnexpectedContent,
                WarningSource.DrawingML,
                warningstrings.UnexpectedTagOrAttribute.format(reader.local_name),
            )

    return Size(cx, cy)


def read_locks(reader: NrxXmlReader, shapePr: ShapePr) -> None:
    # Read attributes.
    while reader.move_to_next_attribute():
        name = reader.local_name
        if name == "noAdjustHandles":
            # picLocks
            shapePr.set_attr(shapeattr.LockAdjustHandles, reader.value_as_bool)
        elif name == "noChangeArrowheads":
            # picLocks
            # Not in VML.
            shapePr.set_attr(shapeattr.DmlLockArrowHeads, reader.value_as_bool)
        elif name == "noChangeAspect":
            # picLocks
            # graphicFrameLocks
            shapePr.set_attr(shapeattr.LockAspectRatio, reader.value_as_bool)
        elif name == "noDrilldown":
            # graphicFrameLocks
            # Not in VML.
            shapePr.set_attr(shapeattr.DmlLockDrillDown, reader.value_as_bool)
        elif name == "noChangeShapeType":
            # picLocks
            shapePr.set_attr(shapeattr.LockShapeType, reader.value_as_bool)
        elif name == "noCrop":
            # picLocks
            shapePr.set_attr(shapeattr.LockCropping, reader.value_as_bool)
        elif name == "noEditPoints":
            # picLocks
            shapePr.set_attr(shapeattr.LockVertices, reader.value_as_bool)
        elif name == "noGrp":
            # picLocks
            # graphicFrameLocks
            shapePr.set_attr(shapeattr.LockAgainstGrouping, reader.value_as_bool)
        elif name == "noMove":
            # picLocks
            # graphicFrameLocks
            shapePr.set_attr(shapeattr.LockPosition, reader.value_as_bool)
        elif name == "noResize":
            # picLocks
            # graphicFrameLocks
            # Not in VML.
            shapePr.set_attr(shapeattr.DmlLockResize, reader.value_as_bool)
        elif name == "noRot":
            # picLocks
            shapePr.set_attr(shapeattr.LockRotation, reader.value_as_bool)
        elif name == "noSelect":
            # picLocks
            # graphicFrameLocks
            shapePr.set_attr(shapeattr.LockAgainstSelect, reader.value_as_bool)
        elif name == "a":
            # This is xmlns:a attribute, ignore.
            pass
        else:
            reader.warn(
                WarningType.UnexpectedContent,
                WarningSource.DrawingML,
                warningstrings.UnexpectedTagOrAttribute.format(reader.local_name),
            )

    # Read elements.
    reader.move_to_element()
    tag_name = reader.local_name
    while reader.read_child(tag_name):
        name = reader.local_name
        if name == "extLst":
            # Not supported.
            pass
        else:
            reader.ignore_element()


def read_rect(reader: DocxXmlReader) -> Rectangle:
    left = 0
    top = 0
    right = 0
    bottom = 0
    while reader.move_to_next_attribute():
        name = reader.local_name
        if name == "l":
            left = NrxXmlReader.xml_to_percent(reader.value, reader.compliance_info)
        elif name == "t":
            top = NrxXmlReader.xml_to_percent(reader.value, reader.compliance_info)
        elif name == "r":
            right = NrxXmlReader.xml_to_percent(reader.value, reader.compliance_info)
        elif name == "b":
            bottom = NrxXmlReader.xml_to_percent(reader.value, reader.compliance_info)
        else:
            reader.warn(
                WarningType.UnexpectedContent,
                WarningSource.DrawingML,
                warningstrings.UnexpectedTagOrAttribute.format(reader.local_name),
            )
    return Rectangle.from_ltrb(left, top, right, bottom)


def read_xy(reader: NrxXmlReader, complianceInfo: OoxmlComplianceInfo) -> Point:
    x = 0
    y = 0

    # Has attributes only.
    while reader.move_to_next_attribute():
        name = reader.local_name
        if name == "x":
            x = mathutil.double_to_int(reader.get_value_as_emus(complianceInfo))
        elif name == "y":
            y = mathutil.double_to_int(reader.get_value_as_emus(complianceInfo))
        else:
            reader.warn(
                WarningType.UnexpectedContent,
                WarningSource.DrawingML,
                warningstrings.UnexpectedTagOrAttribute.format(reader.local_name),
            )

    return Point(x, y)