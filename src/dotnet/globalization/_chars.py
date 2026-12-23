from __future__ import annotations
from dotnet.globalization.unicodecategory import UnicodeCategory
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.globalization import charunicodeinfo
else:
    charunicodeinfo = _lazy_import(globals(), 'charunicodeinfo', 'dotnet.globalization', 'charunicodeinfo')

LETTERS = frozenset((UnicodeCategory.UppercaseLetter, UnicodeCategory.LowercaseLetter, UnicodeCategory.TitlecaseLetter,
                     UnicodeCategory.ModifierLetter, UnicodeCategory.OtherLetter))
SEPARATORS = frozenset((UnicodeCategory.SpaceSeparator, UnicodeCategory.LineSeparator,
                        UnicodeCategory.ParagraphSeparator))
LATIN_SPACES = frozenset("\t\n\v\f\r \x85\xa0")


def is_letter(ch):
    if ch < "\x80":
        return "a" <= ch <= "z" or "A" <= ch <= "Z"
    return charunicodeinfo.category(ord(ch)) in LETTERS


def is_white_space(ch):
    if ch < "Ā":
        return ch in LATIN_SPACES
    return charunicodeinfo.category(ord(ch)) in SEPARATORS


def is_ascii_digit(ch):
    return "0" <= ch <= "9"


def trim(text):
    start, end = 0, len(text)
    while start < end and is_white_space(text[start]):
        start += 1
    while end > start and is_white_space(text[end - 1]):
        end -= 1
    return text[start:end]
