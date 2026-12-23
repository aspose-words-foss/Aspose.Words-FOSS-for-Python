# generated from process group listtemplate
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class ListTemplate(IntEnum):

    BULLET_DEFAULT = 0
    BulletDefault = BULLET_DEFAULT
    BULLET_DISK = 0
    BulletDisk = BULLET_DISK
    BULLET_CIRCLE = 1
    BulletCircle = BULLET_CIRCLE
    BULLET_SQUARE = 2
    BulletSquare = BULLET_SQUARE
    BULLET_DIAMONDS = 3
    BulletDiamonds = BULLET_DIAMONDS
    BULLET_ARROW_HEAD = 4
    BulletArrowHead = BULLET_ARROW_HEAD
    BULLET_TICK = 5
    BulletTick = BULLET_TICK
    NUMBER_DEFAULT = 6
    NumberDefault = NUMBER_DEFAULT
    NUMBER_ARABIC_DOT = 6
    NumberArabicDot = NUMBER_ARABIC_DOT
    NUMBER_ARABIC_PARENTHESIS = 7
    NumberArabicParenthesis = NUMBER_ARABIC_PARENTHESIS
    NUMBER_UPPERCASE_ROMAN_DOT = 8
    NumberUppercaseRomanDot = NUMBER_UPPERCASE_ROMAN_DOT
    NUMBER_UPPERCASE_LETTER_DOT = 9
    NumberUppercaseLetterDot = NUMBER_UPPERCASE_LETTER_DOT
    NUMBER_LOWERCASE_LETTER_PARENTHESIS = 10
    NumberLowercaseLetterParenthesis = NUMBER_LOWERCASE_LETTER_PARENTHESIS
    NUMBER_LOWERCASE_LETTER_DOT = 11
    NumberLowercaseLetterDot = NUMBER_LOWERCASE_LETTER_DOT
    NUMBER_LOWERCASE_ROMAN_DOT = 12
    NumberLowercaseRomanDot = NUMBER_LOWERCASE_ROMAN_DOT
    OUTLINE_NUMBERS = 13
    OutlineNumbers = OUTLINE_NUMBERS
    OUTLINE_LEGAL = 14
    OutlineLegal = OUTLINE_LEGAL
    OUTLINE_BULLETS = 15
    OutlineBullets = OUTLINE_BULLETS
    OUTLINE_HEADINGS_ARTICLE_SECTION = 16
    OutlineHeadingsArticleSection = OUTLINE_HEADINGS_ARTICLE_SECTION
    OUTLINE_HEADINGS_LEGAL = 17
    OutlineHeadingsLegal = OUTLINE_HEADINGS_LEGAL
    OUTLINE_HEADINGS_NUMBERS = 18
    OutlineHeadingsNumbers = OUTLINE_HEADINGS_NUMBERS
    OUTLINE_HEADINGS_CHAPTER = 19
    OutlineHeadingsChapter = OUTLINE_HEADINGS_CHAPTER

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


ListTemplate.name = _api.names({'BULLET_ARROW_HEAD': 'BulletArrowHead', 'BULLET_CIRCLE': 'BulletCircle', 'BULLET_DEFAULT': 'BulletDefault', 'BULLET_DIAMONDS': 'BulletDiamonds', 'BULLET_DISK': 'BulletDisk', 'BULLET_SQUARE': 'BulletSquare', 'BULLET_TICK': 'BulletTick', 'NUMBER_ARABIC_DOT': 'NumberArabicDot', 'NUMBER_ARABIC_PARENTHESIS': 'NumberArabicParenthesis', 'NUMBER_DEFAULT': 'NumberDefault', 'NUMBER_LOWERCASE_LETTER_DOT': 'NumberLowercaseLetterDot', 'NUMBER_LOWERCASE_LETTER_PARENTHESIS': 'NumberLowercaseLetterParenthesis', 'NUMBER_LOWERCASE_ROMAN_DOT': 'NumberLowercaseRomanDot', 'NUMBER_UPPERCASE_LETTER_DOT': 'NumberUppercaseLetterDot', 'NUMBER_UPPERCASE_ROMAN_DOT': 'NumberUppercaseRomanDot', 'OUTLINE_BULLETS': 'OutlineBullets', 'OUTLINE_HEADINGS_ARTICLE_SECTION': 'OutlineHeadingsArticleSection', 'OUTLINE_HEADINGS_CHAPTER': 'OutlineHeadingsChapter', 'OUTLINE_HEADINGS_LEGAL': 'OutlineHeadingsLegal', 'OUTLINE_HEADINGS_NUMBERS': 'OutlineHeadingsNumbers', 'OUTLINE_LEGAL': 'OutlineLegal', 'OUTLINE_NUMBERS': 'OutlineNumbers'})
