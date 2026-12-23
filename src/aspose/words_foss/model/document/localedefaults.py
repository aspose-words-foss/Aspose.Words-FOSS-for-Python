from __future__ import annotations

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document import wordutil
    from dotnet.drawing import Size
    from aspose.words_foss.model.sections.papersize import PaperSize
else:
    wordutil = _lazy_import(globals(), 'wordutil', 'aspose.words_foss.model.document', 'wordutil')
    PaperSize = _lazy_import(globals(), 'PaperSize', 'aspose.words_foss.model.sections.papersize', 'PaperSize')


class LocaleDefaults:
    __margin_0_5_inch: int = 720
    __margin_1_inch: int = 1440
    __margin_1_25_inch: int = 1800
    __margin_10_mm: int = 567
    __margin_12_5_mm: int = 708
    __margin_15_mm: int = 850
    __margin_20_mm: int = 1134
    __margin_25_mm: int = 1417
    __margin_30_mm: int = 1701
    __margin_35_mm: int = 1985

    @staticmethod
    def get_header_footer_distance(lcid: int) -> int:
        # Checked for United States, United Kingdom, Australia, Germany, France, Russia, Lithuania, China, Japan,
        # Hebrew (Israel), Greece and other.
        if lcid == 0x0409:  # English - United States
            return LocaleDefaults.__margin_0_5_inch
        return LocaleDefaults.__margin_12_5_mm

    @staticmethod
    def get_page_margins(lcid: int) -> LocaleDefaults.Margins:
        # Most of the values below are taken from the screenshots in the Office documentation for corresponding
        # language. Values for several popular languages are checked in MS Word.
        one_inch = LocaleDefaults.__margin_1_inch
        one_and_quarter_inch = LocaleDefaults.__margin_1_25_inch
        mm10 = LocaleDefaults.__margin_10_mm
        mm15 = LocaleDefaults.__margin_15_mm
        mm20 = LocaleDefaults.__margin_20_mm
        mm25 = LocaleDefaults.__margin_25_mm
        mm30 = LocaleDefaults.__margin_30_mm
        mm35 = LocaleDefaults.__margin_35_mm

        # English - Canada, United States, United Kingdom, Australia, New Zealand
        if lcid in (0x1009, 0x0409, 0x0809, 0x0C09, 0x1409):
            return LocaleDefaults.Margins(one_inch, one_inch, one_inch, one_inch)

        # Chinese - China, Greek - Greece, Hebrew - Israel
        if lcid in (0x0804, 0x0408, 0x040D):
            return LocaleDefaults.Margins(one_and_quarter_inch, one_and_quarter_inch, one_inch, one_inch)

        # Japanese - Japan
        if lcid == 0x0411:
            return LocaleDefaults.Margins(mm30, mm30, mm35, mm30)

        # Bulgarian, Croatian, Czech, Dutch, French, Norwegian, Polish, Swedish, Turkish
        if lcid in (0x0402, 0x041A, 0x0405, 0x0813, 0x0413, 0x080C, 0x040C, 0x100C,
                    0x0414, 0x0415, 0x041D, 0x041F):
            return LocaleDefaults.Margins(mm25, mm25, mm25, mm25)

        # German - Austria, Germany, Liechtenstein, Luxembourg, Switzerland
        if lcid in (0x0C07, 0x0407, 0x1407, 0x1007, 0x0807):
            return LocaleDefaults.Margins(mm25, mm25, mm25, mm20)

        # Spanish - Argentina, Chile, Mexico, Spain; Portuguese - Brazil, Portugal
        if lcid in (0x2C0A, 0x340A, 0x080A, 0x0C0A, 0x0416, 0x0816):
            return LocaleDefaults.Margins(mm30, mm30, mm25, mm25)

        # Danish - Denmark
        if lcid == 0x0406:
            return LocaleDefaults.Margins(mm20, mm20, mm30, mm30)

        # Russian - Russia, Tatar - Russia
        if lcid in (0x0419, 0x0444):
            return LocaleDefaults.Margins(mm30, mm15, mm20, mm20)

        # Italian - Italy, Italian - Switzerland
        if lcid in (0x0410, 0x0810):
            return LocaleDefaults.Margins(mm20, mm20, mm25, mm20)

        # Ukrainian - Ukraine
        if lcid == 0x0422:
            return LocaleDefaults.Margins(mm25, mm15, mm15, mm15)

        # Lithuanian - Lithuania
        if lcid == 0x0427:
            return LocaleDefaults.Margins(mm30, mm10, mm30, mm20)

        # English - other, made same as United States
        if (lcid & 0xFF) == 0x09:
            return LocaleDefaults.Margins(one_inch, one_inch, one_inch, one_inch)

        # German - other, made same as Germany
        if (lcid & 0xFF) == 0x07:
            return LocaleDefaults.Margins(mm25, mm25, mm25, mm20)

        # Spanish - other, made same as Spain
        if (lcid & 0xFF) == 0x0A:
            return LocaleDefaults.Margins(mm30, mm30, mm25, mm25)

        return LocaleDefaults.Margins(mm25, mm25, mm25, mm25)

    @staticmethod
    def get_page_size(lcid: int) -> Size:
        paper_size = LocaleDefaults.get_paper_size(lcid)
        return wordutil.paper_size_to_size(paper_size)

    @staticmethod
    def get_paper_size(lcid: int) -> PaperSize:
        # Russian - Russia, English - New Zealand, Japanese - Japan, German - Germany
        if lcid in (0x0419, 0x1409, 0x0411, 0x0407):
            return PaperSize.A4
        return PaperSize.Letter

    @staticmethod
    def get_space_between_columns(lcid: int) -> int:
        # Has same value as header/footer distance for checked languages
        return LocaleDefaults.get_header_footer_distance(lcid)

    class Margins:
        def __init__(self, left: int, right: int, top: int, bottom: int) -> None:
            self.__left = left
            self.__right = right
            self.__top = top
            self.__bottom = bottom

        @property
        def bottom(self) -> int:
            return self.__bottom

        @property
        def left(self) -> int:
            return self.__left

        @property
        def right(self) -> int:
            return self.__right

        @property
        def top(self) -> int:
            return self.__top