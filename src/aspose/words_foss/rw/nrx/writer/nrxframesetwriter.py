from __future__ import annotations

from typing import overload

from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.framesets.frameset import Frameset
from aspose.words_foss.model.styles import styleconvertutil
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.nrx.writer.docxbuilder import DocxBuilder
    from aspose.words_foss.model.framesets.framedividerpositiontype import FrameDividerPositionType
    from aspose.words_foss.model.framesets.framelayouttype import FrameLayoutType
    from aspose.words_foss.model.framesets.framescrolltype import FrameScrollType
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    FrameDividerPositionType = _lazy_import(globals(), 'FrameDividerPositionType', 'aspose.words_foss.model.framesets.framedividerpositiontype', 'FrameDividerPositionType')
    FrameScrollType = _lazy_import(globals(), 'FrameScrollType', 'aspose.words_foss.model.framesets.framescrolltype', 'FrameScrollType')


@overload
def write(doc: Document, builder: NrxXmlBuilder, isDocx: bool, docxFramesetRelType: str, /) -> None: ...
@overload
def write(builder: NrxXmlBuilder, frame: Frameset, isDocx: bool, isRoot: bool, docxFramesetRelType: str, /) -> None: ...
def write(doc: Document | NrxXmlBuilder, builder: NrxXmlBuilder | Frameset, isDocx: bool, docxFramesetRelType: str | bool, docxFramesetRelType_5: str = ..., /) -> None:
    if docxFramesetRelType_5 is ...:
        # Write(doc, builder, isDocx, docxFramesetRelType): the root frameset.
        frameset = doc.frameset
        if frameset is None or frameset.child_framesets.count == 0:
            return

        write(builder, frameset, isDocx, True, docxFramesetRelType)
        return

    # Write(builder, frame, isDocx, isRoot, docxFramesetRelType): one frame or frameset.
    nrx_builder: NrxXmlBuilder = doc
    frame: Frameset = builder
    is_root: bool = docxFramesetRelType
    docx_frameset_rel_type: str = docxFramesetRelType_5

    nrx_builder.start_element("w:frameset" if frame.has_child else "w:frame")

    if is_root:
        # AM. Althought DOCX can have framesetSplitbar element for nested frame, seems Word doens't support it.
        write_frameset_border(nrx_builder, frame)
    else:
        # Write sz for all frame/frameset except root frameset.
        write_sz(nrx_builder, frame)

    if frame.has_child:
        # FrameLayoutType.None is only allowed for frame object i.e empty frameset.
        nrx_builder.write_val("w:frameLayout", styleconvertutil.frame_layout_type_to_nrx(frame.layout_type))
    else:
        nrx_builder.write_val_if_positive("w:MarH", frame.margin_x)
        nrx_builder.write_val_if_positive("w:MarV", frame.margin_y)

        nrx_builder.write_val("w:name", frame.name)

        if frame.frame_default_url is not None:
            if isDocx:
                docx_builder: DocxBuilder = nrx_builder
                rel_id = docx_builder.part.rels.add(docx_frameset_rel_type, frame.frame_default_url, True)
                nrx_builder.start_element("w:sourceFileName")
                nrx_builder.write_attribute_string("r:id", rel_id)
                nrx_builder.end_element()
            else:
                nrx_builder.write_val("w:sourceFileName", frame.frame_default_url)

        if frame.scroll_type != FrameScrollType.Auto:
            nrx_builder.write_val("w:scrollbar", "on" if frame.scroll_type == FrameScrollType.Yes else "off")

    nrx_builder.write_val_if_true("w:noResizeAllowed", frame.no_resize)
    nrx_builder.write_val_if_true("w:linkedToFile", frame.is_frame_link_to_file)

    nrx_builder.write_val("w:title", frame.title)

    for child_frame in frame.child_framesets:
        write(nrx_builder, child_frame, isDocx, False, docx_frameset_rel_type)

    nrx_builder.end_element()


def write_frameset_border(builder: NrxXmlBuilder, frame: Frameset) -> None:
    builder.start_element("w:framesetSplitbar")

    builder.write_val_if_not_default("w:w", frame.frameset_border_width, 0)
    builder.write_val("w:color", frame.frameset_border_color)

    nrx_frameset_border_type = styleconvertutil.frameset_border_type_to_nrx(frame.frameset_border_type)
    if stringutil.has_chars(nrx_frameset_border_type):
        builder.write_val(f"w:{nrx_frameset_border_type}", True)

    builder.end_element()


def write_sz(builder: NrxXmlBuilder, frame: Frameset) -> None:
    sz = ""
    if frame.divider_position_type == FrameDividerPositionType.Percentage:
        sz = "%"
    elif frame.divider_position_type == FrameDividerPositionType.Relative:
        sz = "*"

    sz = f"{frame.divider_position_value}{sz}"
    if sz != "1*":
        builder.write_val("w:sz", sz)