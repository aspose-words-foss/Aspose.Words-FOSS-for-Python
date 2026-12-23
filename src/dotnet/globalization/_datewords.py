from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.globalization import _chars
else:
    _chars = _lazy_import(globals(), '_chars', 'dotnet.globalization', '_chars')

MONTH_POSTFIX = ""
IGNORABLE_SYMBOL = ""
SUFFIXES = frozenset("年月日년월일시분초時时分秒")
USE_GENITIVE_MONTH = 0x01
USE_LEAP_YEAR_MONTH = 0x02
USE_SPACES_IN_MONTH_NAMES = 0x04
USE_HEBREW_PARSING = 0x08
USE_SPACES_IN_DAY_NAMES = 0x10
USE_DIGIT_PREFIX_IN_TOKENS = 0x20
HEBREW = 8
FOUND_YEAR = 0x1
FOUND_MONTH = 0x2
FOUND_DAY = 0x4
FOUND_YMD = 0x7


def _skip_white_spaces_and_non_letter(pattern, index):
    while index < len(pattern):
        ch = pattern[index]
        if ch == "\\":
            index += 1
            if index < len(pattern):
                ch = pattern[index]
                if ch == "'":
                    continue
            else:
                break
        if _chars.is_letter(ch) or ch == "'" or ch == ".":
            break
        index += 1
    return index


def _scan_repeat(pattern, ch, index):
    count = 1
    index += 1
    while index < len(pattern) and pattern[index] == ch:
        count += 1
        index += 1
    return index, count


class Scanner:

    def __init__(self):
        self.words = []
        self._ymd = 0

    def _add_word_or_postfix(self, postfix, text):
        if len(text) == 0:
            return
        if len(text) == 1:
            if text == ".":
                self._add_ignorable(".")
                return
            if text in "/-" or text in SUFFIXES:
                return
        if postfix == "MMMM":
            temp = MONTH_POSTFIX + text
            if temp not in self.words:
                self.words.append(temp)
        else:
            if text not in self.words:
                self.words.append(text)
            if text.endswith("."):
                trimmed = text[:-1]
                if trimmed not in self.words:
                    self.words.append(trimmed)

    def _add_words(self, pattern, index, postfix):
        new_index = _skip_white_spaces_and_non_letter(pattern, index)
        if new_index != index and postfix is not None:
            postfix = None
        index = new_index
        word = []
        while index < len(pattern):
            ch = pattern[index]
            if ch == "'":
                self._add_word_or_postfix(postfix, "".join(word))
                index += 1
                break
            if ch == "\\":
                index += 1
                if index < len(pattern):
                    word.append(pattern[index])
                    index += 1
            elif _chars.is_white_space(ch):
                self._add_word_or_postfix(postfix, "".join(word))
                if postfix is not None:
                    postfix = None
                word = []
                index += 1
            else:
                word.append(ch)
                index += 1
        return index

    def _add_ignorable(self, text):
        temp = IGNORABLE_SYMBOL + text
        if temp not in self.words:
            self.words.append(temp)

    def scan(self, pattern):
        self._ymd = 0
        i = 0
        while i < len(pattern):
            ch = pattern[i]
            if ch == "'":
                i = self._add_words(pattern, i + 1, None)
            elif ch == "M":
                i, count = _scan_repeat(pattern, "M", i)
                if count >= 4 and i < len(pattern) and pattern[i] == "'":
                    i = self._add_words(pattern, i + 1, "MMMM")
                self._ymd |= FOUND_MONTH
            elif ch == "y":
                i, _ = _scan_repeat(pattern, "y", i)
                self._ymd |= FOUND_YEAR
            elif ch == "d":
                i, count = _scan_repeat(pattern, "d", i)
                if count <= 2:
                    self._ymd |= FOUND_DAY
            elif ch == "\\":
                i += 2
            elif ch == ".":
                if self._ymd == FOUND_YMD:
                    self._add_ignorable(".")
                    self._ymd = 0
                i += 1
            else:
                if self._ymd == FOUND_YMD and not _chars.is_white_space(ch):
                    self._ymd = 0
                i += 1


def date_words(dtfi):
    scanner = Scanner()
    for format in ("D", "d", "y"):
        for pattern in dtfi.get_all_date_time_patterns(format):
            scanner.scan(pattern)
    scanner.scan(dtfi.month_day_pattern)
    for format in ("T", "t"):
        for pattern in dtfi.get_all_date_time_patterns(format):
            scanner.scan(pattern)
    return scanner.words or None


def genitive_month(month_names, genitive_names, abbreviated_names, genitive_abbreviated_names):
    if list(month_names) != list(genitive_names) or list(abbreviated_names) != list(genitive_abbreviated_names):
        return USE_GENITIVE_MONTH
    return 0


def _have_space(names):
    return any(_chars.is_white_space(ch) for name in names for ch in name)


def _begin_with_digit(names):
    for s in names:
        if len(s) != 0 and _chars.is_ascii_digit(s[0]):
            index = 1
            while index < len(s) and _chars.is_ascii_digit(s[index]):
                index += 1
            if index == len(s):
                return False
            if index == len(s) - 1 and s[index] in "月월":
                return False
            if index == len(s) - 4 and s[index:index + 4] == "' 月'":
                return False
            return True
    return False


def space_in_month_names(*name_lists):
    flags = USE_DIGIT_PREFIX_IN_TOKENS if any(_begin_with_digit(names) for names in name_lists) else 0
    return flags | (USE_SPACES_IN_MONTH_NAMES if any(_have_space(names) for names in name_lists) else 0)


def space_in_day_names(day_names, abbreviated_names):
    return USE_SPACES_IN_DAY_NAMES if _have_space(day_names) or _have_space(abbreviated_names) else 0


def hebrew_calendar(calendar_id):
    return USE_HEBREW_PARSING | USE_LEAP_YEAR_MONTH if calendar_id == HEBREW else 0
