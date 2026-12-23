from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.rw.html.parser.htmlstream import HtmlStream


class HtmlStreamBookmark:
    def __init__(self, stream: "HtmlStream", position: int) -> None:
        self.__stream: "HtmlStream" = stream
        self.__position: int = position

    @property
    def position(self) -> int:
        return self.__position

    @property
    def stream(self) -> "HtmlStream":
        return self.__stream
