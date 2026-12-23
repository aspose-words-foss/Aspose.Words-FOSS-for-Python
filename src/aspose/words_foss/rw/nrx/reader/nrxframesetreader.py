from __future__ import annotations
from aspose.words_foss.model.framesets.frameset import Frameset
from aspose.words_foss.model.styles import styleconvertutil
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import formatterpal
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.framesets.framedividerpositiontype import FrameDividerPositionType
    from aspose.words_foss.model.framesets.framescrolltype import FrameScrollType
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
    from aspose.words_foss.model.nrx import nrxxmlutil
else:
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    FrameDividerPositionType = _lazy_import(globals(), 'FrameDividerPositionType', 'aspose.words_foss.model.framesets.framedividerpositiontype', 'FrameDividerPositionType')
    FrameScrollType = _lazy_import(globals(), 'FrameScrollType', 'aspose.words_foss.model.framesets.framescrolltype', 'FrameScrollType')
    nrxxmlutil = _lazy_import(globals(), 'nrxxmlutil', 'aspose.words_foss.model.nrx', 'nrxxmlutil')

__divider_chars_to_trim: list[str] = ['*', '%']


def read(reader: NrxDocumentReaderBase, frameset: Frameset, isDocx: bool) -> None:
    xml_reader = reader.xml_reader

    while xml_reader.read_child("frameset"):
        local_name = xml_reader.local_name
        if local_name == "framesetSplitbar":
            read_frameset_split_bar(reader, frameset)
        elif local_name == "frameLayout":
            frameset.layout_type = styleconvertutil.nrx_to_frame_layout_type(xml_reader.read_val())
        elif local_name == "sz":
            set_frame_divider_position(frameset, xml_reader.read_val())
        elif local_name == "title":
            frameset.title = xml_reader.read_val()
        elif local_name == "frame":
            child_frame = Frameset()
            frameset.child_framesets.add(child_frame)
            read_frame(reader, child_frame, isDocx)
        elif local_name == "frameset":
            child_frameset = Frameset()
            frameset.child_framesets.add(child_frameset)
            read(reader, child_frameset, isDocx)
        else:
            xml_reader.ignore_element()


def read_frame(reader: NrxDocumentReaderBase, frame: Frameset, isDocx: bool) -> None:
    xml_reader = reader.xml_reader

    while xml_reader.read_child("frame"):
        local_name = xml_reader.local_name
        if local_name == "title":
            frame.title = xml_reader.read_val()
        elif local_name == "name":
            frame.name = xml_reader.read_val()
        elif local_name == "sourceFileName":
            frame.set_frame_default_url_internal(
                reader.get_relationship_target(xml_reader.read_attribute("id", None))
                if isDocx
                else xml_reader.read_val())
        elif local_name == "scrollbar":
            set_frame_scroll_type(frame, xml_reader.read_val())
        elif local_name == "noResizeAllowed":
            frame.no_resize = xml_reader.read_bool_val()
        elif local_name == "linkedToFile":
            frame.set_is_frame_link_to_file(xml_reader.read_bool_val())
        elif local_name == "sz":
            set_frame_divider_position(frame, xml_reader.read_val())
        elif local_name == "marH":
            frame.margin_x = xml_reader.read_int_val()
        elif local_name == "marV":
            frame.margin_y = xml_reader.read_int_val()
        elif local_name == "longDesc":
            # Present in the ISO29500 spec as (Frame Long Description) §17.15.2.23,
            # but ignored by MS Word as per ISO29500 MS Impl Notes.
            pass
        else:
            xml_reader.ignore_element()


def read_frameset_split_bar(reader: NrxDocumentReaderBase, frame: Frameset) -> None:
    xml_reader = reader.xml_reader
    compliance_info = reader.compliance_info

    while xml_reader.read_child("framesetSplitbar"):
        local_name = xml_reader.local_name
        if local_name in ("flatBorders", "noBorder"):
            val = xml_reader.read_bool_val()
            if val:
                # Although I haven't seen these elements with false value, spec says that it's possible.
                frame.frameset_border_type = styleconvertutil.nrx_to_frameset_border_type(xml_reader.local_name)
        elif local_name == "color":
            frame.frameset_border_color = nrxxmlutil.xml_to_color(xml_reader.read_val())
        elif local_name == "w":
            frame.frameset_border_width = xml_reader.read_val_as_twips(compliance_info)
        else:
            xml_reader.ignore_element()


def set_frame_divider_position(frame: Frameset, value: str) -> None:
    # MS Impl Notes lays the following restrictions on the values:
    # 17.15.2.40. sz (Frame Size) (a) The standard allows any string for the val attribute.
    # For the val attribute, Word allows an integer between 1 and 32,767 followed by *; an integer between 1 and 500 followed by %
    # or an integer which divided by pixelsPerInch gives a value between 0 and 22.
    # (b) The standard says if this element is omitted, then no information shall be implied about the size of the current frameset.
    # Word considers the default value to be 1*. Same applies to nested frames.

    if value.endswith("%"):
        # Value type is Percentage.
        frame.divider_position_type = FrameDividerPositionType.Percentage
    elif value.endswith("*"):
        # Value type is Relative.
        frame.divider_position_type = FrameDividerPositionType.Relative
    else:
        # Value type is Pixel.
        frame.divider_position_type = FrameDividerPositionType.Pixel

    value = value.strip("".join(__divider_chars_to_trim))
    frame.divider_position_value = formatterpal.try_parse_int(value)


def set_frame_scroll_type(frame: Frameset, value: str) -> None:
    if value == "on":
        frame.scroll_type = FrameScrollType.Yes
    elif value == "off":
        frame.scroll_type = FrameScrollType.No
    elif value == "auto":
        frame.scroll_type = FrameScrollType.Auto
    else:
        text = '' if value is None else value
        raise InvalidOperationException(f"Invalid scroll type value {text}.")