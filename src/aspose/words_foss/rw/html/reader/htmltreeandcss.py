from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.csspagerule import CssPageRule
    from aspose.words_foss.rw.html.css.rules.cssstylerule import CssStyleRule
    from aspose.words_foss.rw.html.parser.htmldocument import HtmlDocument


class HtmlTreeAndCss:
    """A value type: assignment copies the struct, equality compares its fields."""

    def __init__(
        self,
        html: HtmlDocument | None = None,
        page_rules: list[CssPageRule] | None = None,
        style_rules: list[CssStyleRule] | None = None,
    ) -> None:
        # default(HtmlTreeAndCss) has every field zero, so every field starts as None.
        self.__html = html
        self.__page_rules = page_rules
        self.__style_rules = style_rules

    @property
    def html(self) -> HtmlDocument:
        return self.__html

    @html.setter
    def html(self, value: HtmlDocument) -> None:
        self.__html = value

    @property
    def page_rules(self) -> list[CssPageRule]:
        return self.__page_rules

    @page_rules.setter
    def page_rules(self, value: list[CssPageRule]) -> None:
        self.__page_rules = value

    @property
    def style_rules(self) -> list[CssStyleRule]:
        return self.__style_rules

    @style_rules.setter
    def style_rules(self, value: list[CssStyleRule]) -> None:
        self.__style_rules = value

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, HtmlTreeAndCss):
            return NotImplemented
        # Each field is compared as the C# struct's Equals compares it:
        # the html field by its own equality, the list fields by reference.
        return (
            self.__html == other.__html
            and self.__page_rules is other.__page_rules
            and self.__style_rules is other.__style_rules
        )

    def __hash__(self) -> int:
        # The fields are mutable, so the hash depends on no field; equal
        # structs still share it, which keeps hash() consistent with ==.
        return hash(HtmlTreeAndCss)