from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.lists import listfactory
    from aspose.words_foss.model.lists.listtemplate import ListTemplate
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    listfactory = _lazy_import(globals(), 'listfactory', 'aspose.words_foss.model.lists', 'listfactory')
    ListTemplate = _lazy_import(globals(), 'ListTemplate', 'aspose.words_foss.model.lists.listtemplate', 'ListTemplate')
    NumberStyle = _lazy_import(globals(), 'NumberStyle', 'aspose.words_foss.model.numbering.numberstyle', 'NumberStyle')

if TYPE_CHECKING:
    from aspose.words_foss.model.lists.listlevel import ListLevel


class HtmlListItemMarker:
    __circle: HtmlListItemMarker
    __disk: HtmlListItemMarker
    __square: HtmlListItemMarker
    __decimal: HtmlListItemMarker
    __decimal_leading_zero: HtmlListItemMarker
    __lower_latin: HtmlListItemMarker
    __lower_roman: HtmlListItemMarker
    __upper_latin: HtmlListItemMarker
    __upper_roman: HtmlListItemMarker
    __registered_list_type_defs: list[HtmlListItemMarker]

    __is_bullet: bool
    __list_style_type: str
    __list_type_attribute: str
    __list_template: ListTemplate
    __number_style: NumberStyle
    __bullet_format: str
    __bullet_font_name: str

    def __init__(self, listStyleType: str, isBullet: bool, listTypeAttribute: str, listTemplate: ListTemplate, numberStyle: NumberStyle, bulletFormat: str, bulletFontName: str) -> None:
        self.__list_style_type = listStyleType
        self.__is_bullet = isBullet
        self.__list_type_attribute = listTypeAttribute
        self.__list_template = listTemplate
        self.__number_style = numberStyle
        self.__bullet_format = bulletFormat
        self.__bullet_font_name = bulletFontName

    @property
    def bullet_font_name(self) -> str:
        return self.__bullet_font_name

    @property
    def bullet_format(self) -> str:
        return self.__bullet_format

    @staticmethod
    def create_bullet_marker(listStyleType: str, listTypeAttribute: str, listTemplate: ListTemplate, bulletFormat: str, bulletFontName: str) -> HtmlListItemMarker:
        list_def = HtmlListItemMarker(
            listStyleType,
            True,
            listTypeAttribute,
            listTemplate,
            NumberStyle.Bullet,
            bulletFormat,
            bulletFontName,
        )
        HtmlListItemMarker.__registered_list_type_defs.append(list_def)
        return list_def

    @staticmethod
    def create_numbered_marker(listStyleType: str, listTypeAttribute: str, listTemplate: ListTemplate, numberStyle: NumberStyle) -> HtmlListItemMarker:
        list_def = HtmlListItemMarker(
            listStyleType,
            False,
            listTypeAttribute,
            listTemplate,
            numberStyle,
            "",
            "",
        )
        HtmlListItemMarker.__registered_list_type_defs.append(list_def)
        return list_def

    def equals(self, other: HtmlListItemMarker) -> bool:
        if not isinstance(other, HtmlListItemMarker):
            return False

        if self is other:
            return True

        return (
            (self.is_bullet == other.is_bullet)
            and (self.list_type_attribute == other.list_type_attribute)
            and (self.list_template == other.list_template)
            and (self.number_style == other.number_style)
            and (self.list_style_type == other.list_style_type)
            and stringutil.equals_ignore_case(self.bullet_format, other.bullet_format)
            and stringutil.equals_ignore_case(self.bullet_font_name, other.bullet_font_name)
        )

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return object.__hash__(self)

    @overload
    @staticmethod
    def get_bullet_marker_from_list_level(listLevelNumber: int, /) -> HtmlListItemMarker: ...
    @overload
    @staticmethod
    def get_bullet_marker_from_list_level(level: ListLevel, /) -> HtmlListItemMarker: ...
    @staticmethod
    def get_bullet_marker_from_list_level(listLevelNumber: int | ListLevel, /) -> HtmlListItemMarker:
        if isinstance(listLevelNumber, int):
            # Every three levels the bullets repeat so I normalize to [0..2] range.
            # In the future we'll hopefully provide support for all bullets
            # (either drawing them as images or anyhow else).
            # C# % takes the sign of the dividend, so the remainder keeps the sign of the number.
            remainder = abs(listLevelNumber) % 3
            if listLevelNumber < 0:
                remainder = -remainder
            if remainder == 0:
                return HtmlListItemMarker.__disk
            if remainder == 1:
                return HtmlListItemMarker.__circle
            if remainder == 2:
                return HtmlListItemMarker.__square
            return None

        level = listLevelNumber
        # Check against standard HTML bullets first (#3325): disc, circle, square.
        # For some bullet formats we know how to output HTML.
        # We should have been already checked the possibility to represent it as HTML native list (font etc.).
        number_format = level.number_format
        if number_format == listfactory.SymbolDisc:
            return HtmlListItemMarker.__disk
        if number_format == listfactory.CourierCircle:
            return HtmlListItemMarker.__circle
        if number_format == listfactory.WingdingSquare:
            return HtmlListItemMarker.__square

        # There are no standard HTML counterparts for other number formats.
        if level.number_style == NumberStyle.Bullet or level.number_style == NumberStyle.None_:
            # Standard HTML bullets are already processed.
            # This is applied to all other bullets.
            return HtmlListItemMarker.get_bullet_marker_from_list_level(level.level_number)

        return None

    @staticmethod
    def get_from_list_level(level: ListLevel) -> HtmlListItemMarker:
        list_item_marker = HtmlListItemMarker.get_bullet_marker_from_list_level(level)
        if list_item_marker is not None:
            return list_item_marker

        number_style = level.number_style
        if number_style in (NumberStyle.Arabic, NumberStyle.Number, NumberStyle.Ordinal, NumberStyle.OrdinalText):
            return HtmlListItemMarker.__decimal
        if number_style == NumberStyle.LeadingZero:
            return HtmlListItemMarker.__decimal_leading_zero
        if number_style == NumberStyle.LowercaseLetter:
            return HtmlListItemMarker.__lower_latin
        if number_style == NumberStyle.LowercaseRoman:
            return HtmlListItemMarker.__lower_roman
        if number_style == NumberStyle.UppercaseLetter:
            return HtmlListItemMarker.__upper_latin
        if number_style == NumberStyle.UppercaseRoman:
            return HtmlListItemMarker.__upper_roman
        return HtmlListItemMarker.__decimal

    @staticmethod
    def get_from_list_style_type(listStyleType: str) -> HtmlListItemMarker:
        for list_type_def in HtmlListItemMarker.__registered_list_type_defs:
            if stringutil.equals_ignore_case(list_type_def.list_style_type, listStyleType):
                return list_type_def
        return None

    @staticmethod
    def get_from_list_tag(listTag: str, listLevelNumber: int) -> HtmlListItemMarker:
        if listTag == "ol":
            return HtmlListItemMarker.__decimal
        if listTag == "ul":
            return HtmlListItemMarker.get_bullet_marker_from_list_level(listLevelNumber)
        return None

    @property
    def is_bullet(self) -> bool:
        return self.__is_bullet

    @property
    def list_style_type(self) -> str:
        return self.__list_style_type

    @property
    def list_template(self) -> ListTemplate:
        return self.__list_template

    @property
    def list_type_attribute(self) -> str:
        return self.__list_type_attribute

    @property
    def number_style(self) -> NumberStyle:
        return self.__number_style

    @classmethod
    def _static_init(cls) -> None:
        # Defines list style types supported in HTML.
        cls.__registered_list_type_defs = []

        cls.__circle = cls.create_bullet_marker(
            "circle",
            "circle",
            ListTemplate.BulletCircle,
            listfactory.CourierCircle,
            listfactory.CourierFont,
        )
        cls.__disk = cls.create_bullet_marker(
            "disc",
            "disc",
            ListTemplate.BulletDisk,
            listfactory.SymbolDisc,
            listfactory.SymbolFont,
        )
        cls.__square = cls.create_bullet_marker(
            "square",
            "square",
            ListTemplate.BulletSquare,
            listfactory.WingdingSquare,
            listfactory.WingdingsFont,
        )

        cls.__decimal = cls.create_numbered_marker(
            "decimal",
            "1",
            ListTemplate.NumberArabicDot,
            NumberStyle.Arabic,
        )
        cls.__decimal_leading_zero = cls.create_numbered_marker(
            "decimal-leading-zero",
            "1",
            ListTemplate.NumberArabicDot,
            NumberStyle.LeadingZero,
        )

        cls.__lower_latin = cls.create_numbered_marker(
            "lower-latin",
            "a",
            ListTemplate.NumberLowercaseLetterDot,
            NumberStyle.LowercaseLetter,
        )
        cls.__upper_latin = cls.create_numbered_marker(
            "upper-latin",
            "A",
            ListTemplate.NumberUppercaseLetterDot,
            NumberStyle.UppercaseLetter,
        )

        cls.__lower_roman = cls.create_numbered_marker(
            "lower-roman",
            "i",
            ListTemplate.NumberLowercaseRomanDot,
            NumberStyle.LowercaseRoman,
        )
        cls.__upper_roman = cls.create_numbered_marker(
            "upper-roman",
            "I",
            ListTemplate.NumberUppercaseRomanDot,
            NumberStyle.UppercaseRoman,
        )

        cls.create_numbered_marker(
            "lower-alpha",
            "a",
            ListTemplate.NumberLowercaseLetterDot,
            NumberStyle.LowercaseLetter,
        )
        cls.create_numbered_marker(
            "upper-alpha",
            "A",
            ListTemplate.NumberUppercaseLetterDot,
            NumberStyle.UppercaseLetter,
        )

        # {lower|upper}-greek isn't supported in AW.
        cls.create_numbered_marker(
            "lower-greek",
            "",
            ListTemplate.NumberLowercaseLetterDot,
            NumberStyle.LowercaseLetter,
        )
        cls.create_numbered_marker(
            "upper-greek",
            "",
            ListTemplate.NumberUppercaseLetterDot,
            NumberStyle.UppercaseLetter,
        )

        # WORDSNET-26977 Add support for "arabic-indic" list style.
        cls.create_numbered_marker(
            "arabic-indic",
            "",
            ListTemplate.NumberArabicDot,
            NumberStyle.Arabic,
        )


HtmlListItemMarker._static_init()