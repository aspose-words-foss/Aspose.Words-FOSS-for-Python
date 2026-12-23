from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.sections import storytypehelper
    from aspose.words_foss.model.sections.storytype import StoryType
else:
    storytypehelper = _lazy_import(globals(), 'storytypehelper', 'aspose.words_foss.model.sections', 'storytypehelper')


class StoryTypeStack:
    def __init__(self) -> None:
        self.__stack: list[StoryType] = []
        self.__is_in_footer: bool = False
        self.__is_in_header: bool = False

    @property
    def current(self) -> StoryType:
        return self.__stack[-1]

    def handle_in_header_or_in_footer_state(self, storyType: StoryType, isPush: bool) -> None:
        if ((not self.is_in_header) if isPush else self.is_in_header) and storytypehelper.is_header(storyType):
            self.is_in_header = isPush
        elif ((not self.is_in_footer) if isPush else self.is_in_footer) and storytypehelper.is_footer(storyType):
            self.is_in_footer = isPush

    @property
    def is_in_footer(self) -> bool:
        return self.__is_in_footer

    @is_in_footer.setter
    def is_in_footer(self, value: bool) -> None:
        self.__is_in_footer = value

    @property
    def is_in_header(self) -> bool:
        return self.__is_in_header

    @is_in_header.setter
    def is_in_header(self, value: bool) -> None:
        self.__is_in_header = value

    @property
    def is_in_header_or_footer(self) -> bool:
        return self.is_in_header or self.is_in_footer

    def pop(self, storyType: StoryType) -> None:
        self.__stack.pop()
        self.handle_in_header_or_in_footer_state(storyType, False)

    def push(self, storyType: StoryType) -> None:
        self.__stack.append(storyType)
        self.handle_in_header_or_in_footer_state(storyType, True)