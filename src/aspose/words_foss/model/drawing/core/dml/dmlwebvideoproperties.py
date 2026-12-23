from __future__ import annotations

import copy
from typing import overload


class DmlWebVideoProperties:
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, embedHtml: str, frameWidth: float, frameHeight: float, /) -> None: ...
    def __init__(self, embedHtml: str = ..., frameWidth: float = ..., frameHeight: float = ..., /) -> None:
        self.__embed_html: str = None
        self.__frame_width: float = 0.0
        self.__frame_height: float = 0.0
        if embedHtml is not ...:
            self.__embed_html = embedHtml
            self.__frame_width = frameWidth
            self.__frame_height = frameHeight

    def clone(self) -> DmlWebVideoProperties:
        return copy.copy(self)

    @property
    def embed_html(self) -> str:
        return self.__embed_html

    @embed_html.setter
    def embed_html(self, value: str) -> None:
        self.__embed_html = value

    @property
    def frame_height(self) -> float:
        return self.__frame_height

    @frame_height.setter
    def frame_height(self, value: float) -> None:
        self.__frame_height = value

    @property
    def frame_width(self) -> float:
        return self.__frame_width

    @frame_width.setter
    def frame_width(self, value: float) -> None:
        self.__frame_width = value