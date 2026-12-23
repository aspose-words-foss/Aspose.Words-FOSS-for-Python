from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.rw.vml import vmlenum
    from aspose.words_foss.rw.vml import vmlutil
    from aspose.words_foss.model.drawing.core.calloutangle import CalloutAngle
    from aspose.words_foss.model.drawing.core.calloutdroptype import CalloutDropType
    from aspose.words_foss.model.drawing.core.callouttype import CalloutType
else:
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    vmlenum = _lazy_import(globals(), 'vmlenum', 'aspose.words_foss.rw.vml', 'vmlenum')
    vmlutil = _lazy_import(globals(), 'vmlutil', 'aspose.words_foss.rw.vml', 'vmlutil')
    CalloutAngle = _lazy_import(globals(), 'CalloutAngle', 'aspose.words_foss.model.drawing.core.calloutangle', 'CalloutAngle')
    CalloutDropType = _lazy_import(globals(), 'CalloutDropType', 'aspose.words_foss.model.drawing.core.calloutdroptype', 'CalloutDropType')
    CalloutType = _lazy_import(globals(), 'CalloutType', 'aspose.words_foss.model.drawing.core.callouttype', 'CalloutType')

if TYPE_CHECKING:
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder


class VmlCalloutWriter:
    def __init__(self, builder: NrxXmlBuilder) -> None:
        self.__builder: NrxXmlBuilder = builder
        self.__attr_count: int = 0
        self.__callout_type: str = None
        self.__callout_gap: str = None
        self.__callout_angle: str = None
        self.__callout_drop_type: str = None
        self.__callout_drop_distance: str = None
        self.__callout_length: str = None
        self.__callout_on: str = None
        self.__callout_accent_bar: str = None
        self.__callout_text_border: str = None
        self.__callout_minus_x: str = None
        self.__callout_minus_y: str = None
        self.__callout_drop_auto: str = None
        self.__callout_length_specified: str = None

    def add_attribute(self, key: int, value: object) -> None:
        # Determine if the added attribute is written inside 'o:callout' element.
        # This is done to avoid writing of the empty 'o:callout' declaration.
        if isinstance(value, bool):
            if key == shapeattr.CalloutOn or key == shapeattr.CalloutTextBorder:
                # these values are true by default
                if not value:
                    self.__attr_count += 1
            else:
                # other possible values are false by default
                if value:
                    self.__attr_count += 1
        else:
            self.__attr_count += 1

        if key == shapeattr.CalloutAccentBar:
            self.__callout_accent_bar = vmlutil.bool_to_vml(value, False)
        elif key == shapeattr.CalloutAngle:
            self.__callout_angle = vmlenum.callout_angle_to_vml(CalloutAngle(value))
        elif key == shapeattr.CalloutDropAuto:
            self.__callout_drop_auto = vmlutil.bool_to_vml(value, False)
        elif key == shapeattr.CalloutDropDistance:
            self.__callout_drop_distance = vmlutil.emu_to_vml_points(int(value))
        elif key == shapeattr.CalloutDropType:
            self.__callout_drop_type = vmlenum.callout_drop_type_to_vml(CalloutDropType(value))
        elif key == shapeattr.CalloutGap:
            self.__callout_gap = vmlutil.emu_to_vml_points(int(value))
        elif key == shapeattr.CalloutLength:
            self.__callout_length = vmlutil.emu_to_vml_millimeters(int(value))
        elif key == shapeattr.CalloutLengthSpecified:
            self.__callout_length_specified = vmlutil.bool_to_vml(value, False)
        elif key == shapeattr.CalloutMinusX:
            self.__callout_minus_x = vmlutil.bool_to_vml(value, False)
        elif key == shapeattr.CalloutMinusY:
            self.__callout_minus_y = vmlutil.bool_to_vml(value, False)
        elif key == shapeattr.CalloutOn:
            self.__callout_on = vmlutil.bool_to_vml(value, True)
        elif key == shapeattr.CalloutTextBorder:
            self.__callout_text_border = vmlutil.bool_to_vml(value, True)
        elif key == shapeattr.CalloutType:
            self.__callout_type = vmlenum.callout_type_to_vml(CalloutType(value))
        else:
            return

    def write(self) -> None:
        if self.__attr_count <= 0:
            return

        self.__builder.start_element("o:callout")

        self.__builder.write_attribute("v:ext", "edit")
        self.__builder.write_attribute("type", self.__callout_type)
        self.__builder.write_attribute("gap", self.__callout_gap)
        self.__builder.write_attribute("angle", self.__callout_angle)
        self.__builder.write_attribute("drop", self.__callout_drop_type)
        self.__builder.write_attribute("distance", self.__callout_drop_distance)
        self.__builder.write_attribute("length", self.__callout_length)
        self.__builder.write_attribute("on", self.__callout_on)
        self.__builder.write_attribute("accentbar", self.__callout_accent_bar)
        self.__builder.write_attribute("textborder", self.__callout_text_border)
        self.__builder.write_attribute("minusx", self.__callout_minus_x)
        self.__builder.write_attribute("minusy", self.__callout_minus_y)
        self.__builder.write_attribute("dropauto", self.__callout_drop_auto)
        self.__builder.write_attribute("lengthspecified", self.__callout_length_specified)

        self.__builder.end_element()