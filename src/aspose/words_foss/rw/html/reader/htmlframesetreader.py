from __future__ import annotations
import math

from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.framesets.frameset import Frameset
from aspose.words_foss.model.framesets.framesetbordertype import FramesetBorderType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
    from aspose.words_foss.rw.html.css.parser.cssparser import CssParser
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
    from aspose.words_foss.model.framesets.framedividerpositiontype import FrameDividerPositionType
    from aspose.words_foss.model.framesets.framelayouttype import FrameLayoutType
    from aspose.words_foss.model.framesets.framescrolltype import FrameScrollType
    from aspose.words_foss.rw.html.parser.nodes.htmlelementnode import HtmlElementNode
    from aspose.words_foss.rw.htmlcommon.htmlresourceloader import HtmlResourceLoader
    from aspose.words_foss.rw.htmlcommon.htmlutil import validate_uri
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    CssParser = _lazy_import(globals(), 'CssParser', 'aspose.words_foss.rw.html.css.parser.cssparser', 'CssParser')
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')
    FrameDividerPositionType = _lazy_import(globals(), 'FrameDividerPositionType', 'aspose.words_foss.model.framesets.framedividerpositiontype', 'FrameDividerPositionType')
    FrameLayoutType = _lazy_import(globals(), 'FrameLayoutType', 'aspose.words_foss.model.framesets.framelayouttype', 'FrameLayoutType')
    FrameScrollType = _lazy_import(globals(), 'FrameScrollType', 'aspose.words_foss.model.framesets.framescrolltype', 'FrameScrollType')
    HtmlElementNode = _lazy_import(globals(), 'HtmlElementNode', 'aspose.words_foss.rw.html.parser.nodes.htmlelementnode', 'HtmlElementNode')
    validate_uri = _lazy_import(globals(), 'validate_uri', 'aspose.words_foss.rw.htmlcommon.htmlutil', 'validate_uri')


def _double_to_int32(value: float) -> int:
    # C# (int) cast of a double: truncates toward zero, saturates, NaN gives 0.
    if math.isnan(value):
        return 0
    if value >= 2147483647.0:
        return 2147483647
    if value <= -2147483648.0:
        return -2147483648
    return int(value)


class HtmlFramesetReader:
    def __init__(self, document: Document, baseUri: str, resourceLoader: HtmlResourceLoader) -> None:
        self.__document: Document = document
        self.__base_uri: str = baseUri
        self.__resource_loader: HtmlResourceLoader = resourceLoader

    def read(self, framesetNode: HtmlElementNode) -> None:

        root_frame = Frameset()
        self.read_frameset(framesetNode, root_frame)
        self.__document.frameset = root_frame

    def read_frameset(self, framesetNode: HtmlElementNode, frame: Frameset) -> None:
        frame_widths: list[str] = []
        cols = framesetNode.attributes.get_attribute_value("cols", "")
        if cols != "":
            frame.layout_type = FrameLayoutType.Horizontal
            frame_widths = cols.split(",")
        else:
            rows = framesetNode.attributes.get_attribute_value("rows", "")
            if rows != "":
                frame.layout_type = FrameLayoutType.Vertical
                frame_widths = rows.split(",")
        # Chrome browser shows only the first frame if there are no cols or rows attributes. We do the same.
        if len(frame_widths) == 0:
            frame_widths = ["*"]

        child_index = 0
        for frame_width in frame_widths:
            frame_node = None
            while child_index < framesetNode.children.count and frame_node is None:
                child = framesetNode.children[child_index]
                child_node = child if isinstance(child, HtmlElementNode) else None
                if child_node is not None and (child_node.name == "frame" or child_node.name == "frameset"):
                    frame_node = child_node
                child_index += 1
            if frame_node is None:
                return

            child_frame = Frameset()
            frame.child_framesets.add(child_frame)

            self.set_frame_width(frame_width, child_frame)
            if frame_node.name == "frame":
                self.set_frame_properties(frame_node, child_frame)
            elif frame_node.name == "frameset":
                self.read_frameset(frame_node, child_frame)
            else:
                pass

    def set_frame_properties(self, frameNode: HtmlElementNode, frame: Frameset) -> None:
        frame.title = frameNode.attributes.get_attribute_value("title", "")
        frame.name = frameNode.attributes.get_attribute_value("name", "")
        frame.margin_x = frameNode.attributes.get_attribute_value("marginwidth", 0)
        frame.margin_y = frameNode.attributes.get_attribute_value("marginheight", 0)
        if frameNode.attributes.get_attribute_value("frameborder", 0) == 1:
            frame.frameset_border_type = FramesetBorderType.Simple
            # In DOCX default width of the splitters is 4.5 points wide.
            frame.frameset_border_width = convertutilcore.point_to_twip(4.5)
        frame.no_resize = frameNode.attributes.get_attribute_value("noresize", "") == "noresize"
        scrolling = frameNode.attributes.get_attribute_value("scrolling", "")
        if scrolling == "yes":
            frame.scroll_type = FrameScrollType.Yes
        elif scrolling == "no":
            frame.scroll_type = FrameScrollType.No
        elif scrolling == "auto":
            frame.scroll_type = FrameScrollType.Auto

        file_name = validate_uri(frameNode.attributes.get_attribute_value("src", ""))
        if file_name != "":
            frame.set_frame_default_url_internal(file_name)
            frame.file_data = self.__resource_loader.load_html_document(self.__base_uri, file_name)

    @staticmethod
    def set_frame_width(frameWidthStr: str, frame: Frameset) -> None:
        value = CssParser.parse_value(frameWidthStr.strip())
        if value is None:
            frame.divider_position_type = FrameDividerPositionType.Relative
        else:
            value_type = value.value_type
            if value_type == CssValueType.Length:
                # It doesn't matter which dimension is used - px, pt or another, Chrome uses px in any case. We do the same.
                frame.divider_position_type = FrameDividerPositionType.Pixel
                frame.divider_position_value = _double_to_int32(value.double_value)
            elif value_type == CssValueType.Number:
                frame.divider_position_type = FrameDividerPositionType.Pixel
                frame.divider_position_value = _double_to_int32(value.double_value)
            elif value_type == CssValueType.Percentage:
                frame.divider_position_type = FrameDividerPositionType.Percentage
                frame.divider_position_value = _double_to_int32(value.double_value)
            else:
                frame.divider_position_type = FrameDividerPositionType.Relative