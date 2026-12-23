# generated from process group blocktype
from __future__ import annotations
from enum import IntEnum

class BlockType(IntEnum):

    Document = 0
    Inline = 1
    BoldInline = 2
    ItalicInline = 3
    InlineCode = 4
    Strikethrough = 5
    Underline = 6
    Autolink = 7
    ImageDescription = 8
    LinkText = 9
    LinkDestination = 10
    FootnoteReference = 11
    BlankLine = 12
    EndOfLine = 13
    Paragraph = 14
    HorizontalRule = 15
    AtxHeading = 16
    SetextHeading = 17
    Quote = 18
    Cell = 19
    Row = 20
    Table = 21
    FootnoteDefinition = 22
    LinkDefinition = 23
    IndentedCode = 24
    FencedCode = 25
    BulletListItem = 26
    OrderedListItem = 27
    DelimiterRun = 28
    HtmlTag = 29

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
