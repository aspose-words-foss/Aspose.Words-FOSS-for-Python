from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.globalization import _chars
else:
    _chars = _lazy_import(globals(), '_chars', 'dotnet.globalization', '_chars')

MAX_NUMBER_DIGITS = 8
RIGHT_TO_LEFT_MARK = "‏"
SPACE_REPLACING = "  "
WORD_SPACES = "   "


class TokenType:
    NumberToken = 1
    YearNumberToken = 2
    Am = 3
    Pm = 4
    MonthToken = 5
    EndOfString = 6
    DayOfWeekToken = 7
    TimeZoneToken = 8
    EraToken = 9
    DateWordToken = 10
    UnknownToken = 11
    HebrewNumber = 12
    JapaneseEraToken = 13
    TEraToken = 14
    IgnorableSymbol = 15
    SEP_Unk = 0x100
    SEP_End = 0x200
    SEP_Space = 0x300
    SEP_Am = 0x400
    SEP_Pm = 0x500
    SEP_Date = 0x600
    SEP_Time = 0x700
    SEP_YearSuff = 0x800
    SEP_MonthSuff = 0x900
    SEP_DaySuff = 0xA00
    SEP_HourSuff = 0xB00
    SEP_MinuteSuff = 0xC00
    SEP_SecondSuff = 0xD00
    SEP_LocalTimeMark = 0xE00
    SEP_DateOrOffset = 0xF00
    RegularTokenMask = 0x00FF
    SeparatorTokenMask = 0xFF00


NUMBER = 2
END = 3
OTHER = 4
INVALID = 1


class SubString:

    def __init__(self, s, index):
        self.s = s
        self.index = index
        self.length = 0
        self.type = 0
        self.value = 0

    def __getitem__(self, relative):
        return self.s[self.index + relative]


def _find_space(text, start):
    for i in range(start, len(text)):
        if text[i] in WORD_SPACES:
            return i
    return -1


class DTString:

    def __init__(self, value, dtfi):
        self.value = value
        self.index = -1
        self.current = "\0"
        self.equal = dtfi._ignore_case_equal
        self.check_digit_token = (dtfi._format_flags() & 0x20) != 0

    @property
    def length(self):
        return len(self.value)

    def get_next(self):
        self.index += 1
        if self.index < len(self.value):
            self.current = self.value[self.index]
            return True
        return False

    def at_end(self):
        return self.index >= len(self.value)

    def advance(self, count):
        self.index += count
        if self.index < len(self.value):
            self.current = self.value[self.index]
            return True
        return False

    def get_regular_token(self, dtfi):
        value = 0
        if self.index >= len(self.value):
            return TokenType.EndOfString, value
        while True:
            if _chars.is_ascii_digit(self.current):
                value = ord(self.current) - 48
                start = self.index
                self.index += 1
                while self.index < len(self.value):
                    self.current = self.value[self.index]
                    digit = ord(self.current) - 48
                    if 0 <= digit <= 9:
                        value = value * 10 + digit
                    else:
                        break
                    self.index += 1
                if self.index - start > MAX_NUMBER_DIGITS:
                    token, value = TokenType.NumberToken, -1
                elif self.index - start < 3:
                    token = TokenType.NumberToken
                else:
                    token = TokenType.YearNumberToken
                if self.check_digit_token:
                    save, save_ch = self.index, self.current
                    self.index = start
                    self.current = self.value[self.index]
                    found, temp_type, temp_value = dtfi._tokenize(TokenType.RegularTokenMask, self)
                    if found:
                        token, value = temp_type, temp_value
                    else:
                        self.index, self.current = save, save_ch
                return token, value
            if _chars.is_white_space(self.current):
                self.index += 1
                while self.index < len(self.value):
                    self.current = self.value[self.index]
                    if not _chars.is_white_space(self.current):
                        break
                    self.index += 1
                else:
                    return TokenType.EndOfString, value
                continue
            _, token, value = dtfi._tokenize(TokenType.RegularTokenMask, self)
            return token, value

    def get_separator_token(self, dtfi):
        before, before_ch = self.index, self.current
        if not self.skip_white_space_and_rtl_mark_current():
            return TokenType.SEP_End, before, before_ch
        if not _chars.is_ascii_digit(self.current):
            found, token, _ = dtfi._tokenize(TokenType.SeparatorTokenMask, self)
            if not found:
                token = TokenType.SEP_Space
        else:
            token = TokenType.SEP_Space
        return token, before, before_ch

    def match_specified_words(self, target, check_word_boundary):
        remaining = len(self.value) - self.index
        match_length = len(target)
        if match_length > remaining or not self.equal(self.value[self.index:self.index + match_length], target):
            target_position = 0
            this_position = self.index
            ws = _find_space(target, target_position)
            if ws < 0:
                return False, match_length
            while True:
                segment = ws - target_position
                if this_position >= len(self.value) - segment:
                    return False, match_length
                if segment == 0:
                    match_length -= 1
                else:
                    if not _chars.is_white_space(self.value[this_position + segment]):
                        return False, match_length
                    if not self.equal(self.value[this_position:this_position + segment],
                                      target[target_position:target_position + segment]):
                        return False, match_length
                    this_position = this_position + segment + 1
                target_position = ws + 1
                while this_position < len(self.value) and _chars.is_white_space(self.value[this_position]):
                    this_position += 1
                    match_length += 1
                ws = _find_space(target, target_position)
                if ws < 0:
                    break
            if target_position < len(target):
                segment = len(target) - target_position
                if this_position > len(self.value) - segment:
                    return False, match_length
                if not self.equal(self.value[this_position:this_position + segment], target[target_position:]):
                    return False, match_length
        if check_word_boundary:
            next_index = self.index + match_length
            if next_index < len(self.value) and _chars.is_letter(self.value[next_index]):
                return False, match_length
        return True, match_length

    def match(self, ch):
        self.index += 1
        if self.index >= len(self.value):
            return False
        if self.value[self.index] == ch or (ch == " " and self.value[self.index] in SPACE_REPLACING):
            self.current = ch
            return True
        self.index -= 1
        return False

    def get_next_digit(self):
        self.index += 1
        return self.index < len(self.value) and _chars.is_ascii_digit(self.value[self.index])

    def get_char(self):
        return self.value[self.index]

    def get_digit(self):
        return ord(self.value[self.index]) - 48

    def skip_white_spaces(self):
        while self.index + 1 < len(self.value):
            if not _chars.is_white_space(self.value[self.index + 1]):
                return
            self.index += 1

    def skip_white_space_and_rtl_mark_current(self):
        if self.index >= len(self.value):
            return False
        if not _chars.is_white_space(self.current) and self.current != RIGHT_TO_LEFT_MARK:
            return True
        self.index += 1
        while self.index < len(self.value):
            self.current = self.value[self.index]
            if not _chars.is_white_space(self.current) and self.current != RIGHT_TO_LEFT_MARK:
                return True
            self.index += 1
        return False

    def get_sub_string(self):
        sub = SubString(self.value, self.index)
        while self.index + sub.length < len(self.value):
            ch = self.value[self.index + sub.length]
            kind = NUMBER if _chars.is_ascii_digit(ch) else OTHER
            if sub.length == 0:
                sub.type = kind
            elif sub.type != kind:
                break
            sub.length += 1
            if kind == NUMBER:
                if sub.length > MAX_NUMBER_DIGITS:
                    sub.type = INVALID
                    return sub
                sub.value = sub.value * 10 + ord(ch) - 48
            else:
                break
        if sub.length == 0:
            sub.type = END
        return sub

    def consume_sub_string(self, sub):
        self.index = sub.index + sub.length
        if self.index < len(self.value):
            self.current = self.value[self.index]
