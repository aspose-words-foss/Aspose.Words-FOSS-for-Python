from __future__ import annotations
from aspose.words_foss.model.framesets.framesetbordertype import FramesetBorderType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.drawing.drcolor import DrColor
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.framesets.framedividerpositiontype import FrameDividerPositionType
    from aspose.words_foss.model.framesets.framelayouttype import FrameLayoutType
    from aspose.words_foss.model.framesets.framescrolltype import FrameScrollType
    from aspose.words_foss.model.framesets.framesetcollection import FramesetCollection
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    FrameDividerPositionType = _lazy_import(globals(), 'FrameDividerPositionType', 'aspose.words_foss.model.framesets.framedividerpositiontype', 'FrameDividerPositionType')
    FrameLayoutType = _lazy_import(globals(), 'FrameLayoutType', 'aspose.words_foss.model.framesets.framelayouttype', 'FrameLayoutType')
    FrameScrollType = _lazy_import(globals(), 'FrameScrollType', 'aspose.words_foss.model.framesets.framescrolltype', 'FrameScrollType')
    FramesetCollection = _lazy_import(globals(), 'FramesetCollection', 'aspose.words_foss.model.framesets.framesetcollection', 'FramesetCollection')


class Frameset:
    def __init__(self) -> None:
        self.__title: str = None
        self.__name: str = None
        self.__frame_default_url: str = None
        self.__file_data: list[int] = None
        self.__scroll_type: FrameScrollType = FrameScrollType.Auto
        self.__layout_type: FrameLayoutType = FrameLayoutType.Vertical
        self.__divider_position_type: FrameDividerPositionType = FrameDividerPositionType.Relative
        self.__divider_position_value: int = 1
        self.__is_frame_link_to_file: bool = False
        self.__no_resize: bool = False
        self.__margin_x: int = 0
        self.__margin_y: int = 0
        self.__child_framesets: FramesetCollection = FramesetCollection()
        self.__frameset_border_color: DrColor = DrColor.Empty
        self.__frameset_border_width: int = 0
        self.__frameset_border_type: FramesetBorderType = FramesetBorderType.Simple

    @property
    def child_framesets(self) -> FramesetCollection:
        return self.__child_framesets

    @property
    def divider_position_type(self) -> FrameDividerPositionType:
        return self.__divider_position_type

    @divider_position_type.setter
    def divider_position_type(self, value: FrameDividerPositionType) -> None:
        self.__divider_position_type = value

    @property
    def divider_position_value(self) -> int:
        return self.__divider_position_value

    @divider_position_value.setter
    def divider_position_value(self, value: int) -> None:
        self.__divider_position_value = value

    @property
    def file_data(self) -> list[int]:
        return None if self.has_child else self.__file_data

    @file_data.setter
    def file_data(self, value: list[int]) -> None:
        # If this object is frameset it shouldn't have file and data.
        self.__file_data = value

    @property
    def frame_default_url(self) -> str:
        return None if self.has_child else self.__frame_default_url

    @frame_default_url.setter
    def frame_default_url(self, value: str) -> None:
        if self.has_child:
            raise InvalidOperationException(
                "The property cannot be set if the current instance is a frames page.")
        self.__frame_default_url = value

    @property
    def frameset_border_color(self) -> DrColor:
        return self.__frameset_border_color

    @frameset_border_color.setter
    def frameset_border_color(self, value: DrColor) -> None:
        self.__frameset_border_color = value

    @property
    def frameset_border_type(self) -> FramesetBorderType:
        return self.__frameset_border_type

    @frameset_border_type.setter
    def frameset_border_type(self, value: FramesetBorderType) -> None:
        self.__frameset_border_type = value

    @property
    def frameset_border_width(self) -> int:
        return self.__frameset_border_width

    @frameset_border_width.setter
    def frameset_border_width(self, value: int) -> None:
        self.__frameset_border_width = value

    @property
    def has_border(self) -> bool:
        return (self.__frameset_border_type != FramesetBorderType.None_) and (self.__frameset_border_width > 0)

    @property
    def has_child(self) -> bool:
        return self.child_framesets.count > 0

    @property
    def is_frame_link_to_file(self) -> bool:
        return (not self.has_child) and self.__is_frame_link_to_file

    @is_frame_link_to_file.setter
    def is_frame_link_to_file(self, value: bool) -> None:
        if self.has_child:
            raise InvalidOperationException(
                "The property cannot be set if the current instance is a frames page.")
        self.__is_frame_link_to_file = value

    @property
    def layout_type(self) -> FrameLayoutType:
        return self.__layout_type

    @layout_type.setter
    def layout_type(self, value: FrameLayoutType) -> None:
        self.__layout_type = value

    @property
    def margin_x(self) -> int:
        return self.__margin_x

    @margin_x.setter
    def margin_x(self, value: int) -> None:
        self.__margin_x = value

    @property
    def margin_y(self) -> int:
        return self.__margin_y

    @margin_y.setter
    def margin_y(self, value: int) -> None:
        self.__margin_y = value

    @property
    def name(self) -> str:
        return None if self.has_child else self.__name

    @name.setter
    def name(self, value: str) -> None:
        # Frameset shouldn't have a name.
        # 17.15.2.30. name (Frame Name) (a) The standard does not limit the length of the value of the val attribute.
        # Word restricts the value of this attribute to be at most 255 characters.
        # C# Length counts UTF-16 code units, so the limit is 255 units (510 bytes of UTF-16LE).
        if stringutil.has_chars(value) and len(value.encode("utf-16-le", "surrogatepass")) > 510:
            value = value.encode("utf-16-le", "surrogatepass")[:510].decode("utf-16-le", "surrogatepass")
        self.__name = value

    @property
    def no_resize(self) -> bool:
        return self.__no_resize

    @no_resize.setter
    def no_resize(self, value: bool) -> None:
        self.__no_resize = value

    @property
    def scroll_type(self) -> FrameScrollType:
        return self.__scroll_type

    @scroll_type.setter
    def scroll_type(self, value: FrameScrollType) -> None:
        self.__scroll_type = value

    def set_frame_default_url_internal(self, value: str) -> None:
        self.__frame_default_url = value

    def set_is_frame_link_to_file(self, value: bool) -> None:
        self.__is_frame_link_to_file = value

    @property
    def title(self) -> str:
        return self.__title

    @title.setter
    def title(self, value: str) -> None:
        self.__title = value
