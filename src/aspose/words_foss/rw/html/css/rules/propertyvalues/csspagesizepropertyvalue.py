from __future__ import annotations

from typing import overload

from aspose.words_foss.rw.html.css.rules.values.csslengthvalue import CssLengthValue
from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
from aspose.words_foss.rw.html.css.cssunit import CssUnit
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.values.cssidentifiervalue import CssIdentifierValue
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspageorientation import CssPageOrientation
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspagesize import CssPageSize
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.rules.values.cssvaluelist import CssValueList
else:
    CssPageOrientation = _lazy_import(globals(), 'CssPageOrientation', 'aspose.words_foss.rw.html.css.rules.propertyvalues.csspageorientation', 'CssPageOrientation')
    CssPageSize = _lazy_import(globals(), 'CssPageSize', 'aspose.words_foss.rw.html.css.rules.propertyvalues.csspagesize', 'CssPageSize')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    CssValueList = _lazy_import(globals(), 'CssValueList', 'aspose.words_foss.rw.html.css.rules.values.cssvaluelist', 'CssValueList')


class CssPageSizePropertyValue(CssPropertyValue):
    __auto_width_value: CssLengthValue = CssLengthValue(8.5, CssUnit.In)
    __auto_height_value: CssLengthValue = CssLengthValue(11.0, CssUnit.In)

    def __init__(self, values: CssValueList) -> None:
        super().__init__(values)
        self.__is_auto: bool = False
        self.__width: CssLengthValue = None
        self.__height: CssLengthValue = None
        self.__size: CssPageSize = CssPageSize.NotSpecified
        self.__orientation: CssPageOrientation = CssPageOrientation.NotSpecified

    @staticmethod
    def create_auto() -> CssPageSizePropertyValue:
        value = CssPageSizePropertyValue(CssValueList(CssValue.auto()))
        value.__is_auto = True
        return value

    @overload
    @staticmethod
    def create_length(width: CssLengthValue, height: CssLengthValue, /) -> CssPageSizePropertyValue: ...
    @overload
    @staticmethod
    def create_length(width: CssLengthValue, /) -> CssPageSizePropertyValue: ...
    @staticmethod
    def create_length(width: CssLengthValue, height: CssLengthValue = ..., /) -> CssPageSizePropertyValue:
        if height is ...:
            # If only one length value is specified, it sets both the width and height of the page box (i.e., the box is a square).
            value = CssPageSizePropertyValue(CssValueList(width))
            value.__width = width
            value.__height = width
            return value
        value = CssPageSizePropertyValue(CssValueList(width, height))
        value.__width = width
        value.__height = height
        return value

    @overload
    @staticmethod
    def create_page_size(pageSizeOrOrientationValue: CssIdentifierValue, /) -> CssPageSizePropertyValue: ...
    @overload
    @staticmethod
    def create_page_size(identifierValue1: CssIdentifierValue, identifierValue2: CssIdentifierValue, /) -> CssPageSizePropertyValue: ...
    @staticmethod
    def create_page_size(pageSizeOrOrientationValue: CssIdentifierValue, identifierValue2: CssIdentifierValue = ..., /) -> CssPageSizePropertyValue:
        if identifierValue2 is ...:
            found, page_size = CssPageSizePropertyValue.get_page_size(pageSizeOrOrientationValue)
            if found:
                property_value = CssPageSizePropertyValue(CssValueList(pageSizeOrOrientationValue))
                property_value.__size = page_size
                property_value.__orientation = CssPageOrientation.NotSpecified
                return property_value
            found, page_orientation = CssPageSizePropertyValue.get_page_orientation(pageSizeOrOrientationValue)
            if found:
                property_value = CssPageSizePropertyValue(CssValueList(pageSizeOrOrientationValue))
                # Letter is default page size.
                property_value.__size = CssPageSize.Letter
                property_value.__orientation = page_orientation
                return property_value
            return None

        found, page_size = CssPageSizePropertyValue.get_page_size(pageSizeOrOrientationValue)
        if found:
            page_size_value = pageSizeOrOrientationValue
            found_orientation, page_orientation = CssPageSizePropertyValue.get_page_orientation(identifierValue2)
            if not found_orientation:
                return None
            page_orientation_value = identifierValue2
        else:
            found, page_size = CssPageSizePropertyValue.get_page_size(identifierValue2)
            if not found:
                return None
            page_size_value = identifierValue2
            found_orientation, page_orientation = CssPageSizePropertyValue.get_page_orientation(pageSizeOrOrientationValue)
            if not found_orientation:
                return None
            page_orientation_value = pageSizeOrOrientationValue
        value = CssPageSizePropertyValue(CssValueList(page_size_value, page_orientation_value))
        value.__size = page_size
        value.__orientation = page_orientation
        return value

    @staticmethod
    def get_page_orientation(cssValue: CssIdentifierValue) -> tuple[bool, CssPageOrientation]:
        value = cssValue.value.lower()
        if value == "landscape":
            return True, CssPageOrientation.Landscape
        if value == "portrait":
            return True, CssPageOrientation.Portrait
        return False, CssPageOrientation.NotSpecified

    @staticmethod
    def get_page_size(cssValue: CssIdentifierValue) -> tuple[bool, CssPageSize]:
        value = cssValue.value.lower()
        if value == "a5":
            return True, CssPageSize.A5
        if value == "a4":
            return True, CssPageSize.A4
        if value == "a3":
            return True, CssPageSize.A3
        if value == "b5":
            return True, CssPageSize.B5
        if value == "b4":
            return True, CssPageSize.B4
        if value == "letter":
            return True, CssPageSize.Letter
        if value == "legal":
            return True, CssPageSize.Legal
        if value == "ledger":
            return True, CssPageSize.Ledger
        return False, CssPageSize.NotSpecified

    def get_page_size_height(self) -> CssLengthValue:
        unit = CssUnit.Mm
        size = self.__size
        if size == CssPageSize.A5:
            height = 210.0
        elif size in (CssPageSize.A4, CssPageSize.NotSpecified):
            height = 297.0
        elif size == CssPageSize.A3:
            height = 420.0
        elif size == CssPageSize.B5:
            height = 250.0
        elif size == CssPageSize.B4:
            height = 353.0
        elif size == CssPageSize.Letter:
            # According to `size` CSS at-rule decription (https://developer.mozilla.org/en-US/docs/Web/CSS/@page/size)
            # dimensions of letter paper in North America are 8.5in x 11in.
            height = 11.0
            unit = CssUnit.In
        elif size == CssPageSize.Legal:
            # This keyword is a equivalent to the dimensions of legal papers in North America i.e. 8.5in x 14in.
            height = 14.0
            unit = CssUnit.In
        elif size == CssPageSize.Ledger:
            # Dimensions of ledger paper in North America are 11in x 17in.
            height = 17.0
            unit = CssUnit.In
        else:
            return CssPageSizePropertyValue.__auto_height_value
        return CssLengthValue(height, unit)

    def get_page_size_width(self) -> CssLengthValue:
        unit = CssUnit.Mm
        size = self.__size
        if size == CssPageSize.A5:
            width = 148.0
        elif size in (CssPageSize.A4, CssPageSize.NotSpecified):
            width = 210.0
        elif size == CssPageSize.A3:
            width = 297.0
        elif size == CssPageSize.B5:
            width = 176.0
        elif size == CssPageSize.B4:
            width = 250.0
        elif size == CssPageSize.Letter:
            # According to `size` CSS at-rule decription (https://developer.mozilla.org/en-US/docs/Web/CSS/@page/size)
            # dimensions of letter paper in North America are 8.5in x 11in.
            width = 8.5
            unit = CssUnit.In
        elif size == CssPageSize.Legal:
            # This keyword is a equivalent to the dimensions of legal papers in North America i.e. 8.5in x 14in.
            width = 8.5
            unit = CssUnit.In
        elif size == CssPageSize.Ledger:
            # Dimensions of ledger paper in North America are 11in x 17in.
            width = 11.0
            unit = CssUnit.In
        else:
            return CssPageSizePropertyValue.__auto_width_value
        return CssLengthValue(width, unit)

    @property
    def height(self) -> CssLengthValue:
        if self.__height is not None:
            height = self.__height
        elif self.__is_auto:
            height = CssPageSizePropertyValue.__auto_height_value
        else:
            height = self.get_page_size_height()
        return height

    @property
    def orientation(self) -> CssPageOrientation:
        return self.__orientation

    @property
    def size(self) -> CssPageSize:
        return self.__size

    @property
    def width(self) -> CssLengthValue:
        if self.__width is not None:
            width = self.__width
        elif self.__is_auto:
            width = CssPageSizePropertyValue.__auto_width_value
        else:
            width = self.get_page_size_width()
        return width