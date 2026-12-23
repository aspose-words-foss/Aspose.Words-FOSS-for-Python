from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles import txtlettershelper
    from aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.arabicdottxtnumberingstyle import ArabicDotTxtNumberingStyle
    from aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.arabicrightbrackettxtnumberingstyle import ArabicRightBracketTxtNumberingStyle
    from aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.asterisktxtnumberingstyle import AsteriskTxtNumberingStyle
    from aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.bullet0x95txtnumberingstyle import Bullet0X95TxtNumberingStyle
    from aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.couriercircletxtnumberingstyle import CourierCircleTxtNumberingStyle
    from aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.dashtxtnumberingstyle import DashTxtNumberingStyle
    from aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.lowercaseletterdottxtnumberingstyle import LowercaseLetterDotTxtNumberingStyle
    from aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.lowercaseletterrightbrackettxtnumberingstyle import LowercaseLetterRightBracketTxtNumberingStyle
    from aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.lowercaseromandottxtnumberingstyle import LowercaseRomanDotTxtNumberingStyle
    from aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.lowercaseromanrightbrackettxtnumberingstyle import LowercaseRomanRightBracketTxtNumberingStyle
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
    from aspose.words_foss.model.loading.txtloadoptions import TxtLoadOptions
    from aspose.words_foss.rw.txt.reader.paragraphreader.txtnumbering import TxtNumbering
    from aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.txtnumberinginfo import TxtNumberingInfo
    from aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.txtnumberingstyle import TxtNumberingStyle
    from aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.uppercaseletterdottxtnumberingstyle import UppercaseLetterDotTxtNumberingStyle
    from aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.uppercaseletterrightbrackettxtnumberingstyle import UppercaseLetterRightBracketTxtNumberingStyle
    from aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.uppercaseromandottxtnumberingstyle import UppercaseRomanDotTxtNumberingStyle
    from aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.uppercaseromanrightbrackettxtnumberingstyle import UppercaseRomanRightBracketTxtNumberingStyle
else:
    txtlettershelper = _lazy_import(globals(), 'txtlettershelper', 'aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles', 'txtlettershelper')
    ArabicDotTxtNumberingStyle = _lazy_import(globals(), 'ArabicDotTxtNumberingStyle', 'aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.arabicdottxtnumberingstyle', 'ArabicDotTxtNumberingStyle')
    ArabicRightBracketTxtNumberingStyle = _lazy_import(globals(), 'ArabicRightBracketTxtNumberingStyle', 'aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.arabicrightbrackettxtnumberingstyle', 'ArabicRightBracketTxtNumberingStyle')
    AsteriskTxtNumberingStyle = _lazy_import(globals(), 'AsteriskTxtNumberingStyle', 'aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.asterisktxtnumberingstyle', 'AsteriskTxtNumberingStyle')
    Bullet0X95TxtNumberingStyle = _lazy_import(globals(), 'Bullet0X95TxtNumberingStyle', 'aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.bullet0x95txtnumberingstyle', 'Bullet0X95TxtNumberingStyle')
    CourierCircleTxtNumberingStyle = _lazy_import(globals(), 'CourierCircleTxtNumberingStyle', 'aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.couriercircletxtnumberingstyle', 'CourierCircleTxtNumberingStyle')
    DashTxtNumberingStyle = _lazy_import(globals(), 'DashTxtNumberingStyle', 'aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.dashtxtnumberingstyle', 'DashTxtNumberingStyle')
    LowercaseLetterDotTxtNumberingStyle = _lazy_import(globals(), 'LowercaseLetterDotTxtNumberingStyle', 'aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.lowercaseletterdottxtnumberingstyle', 'LowercaseLetterDotTxtNumberingStyle')
    LowercaseLetterRightBracketTxtNumberingStyle = _lazy_import(globals(), 'LowercaseLetterRightBracketTxtNumberingStyle', 'aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.lowercaseletterrightbrackettxtnumberingstyle', 'LowercaseLetterRightBracketTxtNumberingStyle')
    LowercaseRomanDotTxtNumberingStyle = _lazy_import(globals(), 'LowercaseRomanDotTxtNumberingStyle', 'aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.lowercaseromandottxtnumberingstyle', 'LowercaseRomanDotTxtNumberingStyle')
    LowercaseRomanRightBracketTxtNumberingStyle = _lazy_import(globals(), 'LowercaseRomanRightBracketTxtNumberingStyle', 'aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.lowercaseromanrightbrackettxtnumberingstyle', 'LowercaseRomanRightBracketTxtNumberingStyle')
    NumberStyle = _lazy_import(globals(), 'NumberStyle', 'aspose.words_foss.model.numbering.numberstyle', 'NumberStyle')
    TxtLoadOptions = _lazy_import(globals(), 'TxtLoadOptions', 'aspose.words_foss.model.loading.txtloadoptions', 'TxtLoadOptions')
    TxtNumbering = _lazy_import(globals(), 'TxtNumbering', 'aspose.words_foss.rw.txt.reader.paragraphreader.txtnumbering', 'TxtNumbering')
    UppercaseLetterDotTxtNumberingStyle = _lazy_import(globals(), 'UppercaseLetterDotTxtNumberingStyle', 'aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.uppercaseletterdottxtnumberingstyle', 'UppercaseLetterDotTxtNumberingStyle')
    UppercaseLetterRightBracketTxtNumberingStyle = _lazy_import(globals(), 'UppercaseLetterRightBracketTxtNumberingStyle', 'aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.uppercaseletterrightbrackettxtnumberingstyle', 'UppercaseLetterRightBracketTxtNumberingStyle')
    UppercaseRomanDotTxtNumberingStyle = _lazy_import(globals(), 'UppercaseRomanDotTxtNumberingStyle', 'aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.uppercaseromandottxtnumberingstyle', 'UppercaseRomanDotTxtNumberingStyle')
    UppercaseRomanRightBracketTxtNumberingStyle = _lazy_import(globals(), 'UppercaseRomanRightBracketTxtNumberingStyle', 'aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.uppercaseromanrightbrackettxtnumberingstyle', 'UppercaseRomanRightBracketTxtNumberingStyle')

__prev_numbering_text_char: str = ' '
__numbering_max_level_count: int = 8
__numbering_styles: list[TxtNumberingStyle] = []


def _static_init() -> None:
    global __numbering_styles
    __numbering_styles = [
        ArabicDotTxtNumberingStyle(),
        ArabicRightBracketTxtNumberingStyle(),
        LowercaseRomanDotTxtNumberingStyle(),
        UppercaseRomanDotTxtNumberingStyle(),
        LowercaseRomanRightBracketTxtNumberingStyle(),
        UppercaseRomanRightBracketTxtNumberingStyle(),
        LowercaseLetterDotTxtNumberingStyle(),
        UppercaseLetterDotTxtNumberingStyle(),
        LowercaseLetterRightBracketTxtNumberingStyle(),
        UppercaseLetterRightBracketTxtNumberingStyle(),
        AsteriskTxtNumberingStyle(),
        DashTxtNumberingStyle(),
        CourierCircleTxtNumberingStyle(),
        Bullet0X95TxtNumberingStyle(),
    ]


@overload
def detect(text: str, detectNumberingWithWhitespaces: bool, /) -> TxtNumbering: ...
@overload
def detect(text: str, loadOptions: TxtLoadOptions, /) -> TxtNumbering: ...
def detect(text: str, detectNumberingWithWhitespaces: bool | TxtLoadOptions, /) -> TxtNumbering:
    if isinstance(detectNumberingWithWhitespaces, TxtLoadOptions):
        load_options = detectNumberingWithWhitespaces
    else:
        load_options = TxtLoadOptions()
        load_options.detect_numbering_with_whitespaces = detectNumberingWithWhitespaces

    if not load_options.auto_numbering_detection:
        return None


    # WORDSNET-10993 For ArabicDotTxtNumberingStyle it is allowed to control the way of lists recognition.
    __numbering_styles[0].detect_numbering_with_whitespaces = load_options.detect_numbering_with_whitespaces

    for numbering_style in __numbering_styles:
        numbering_info = numbering_style.detect_numbering(text)
        if (numbering_info is not None
                and len(numbering_info.numbers) <= __numbering_max_level_count
                and letter_or_roman_numbering_conform(numbering_style, numbering_info)):  # So as not to confuse Roman and Letter
            return TxtNumbering(numbering_style, numbering_info.numbers, numbering_info.text)

    return None


def letter_or_roman_numbering_conform(curStyle: TxtNumberingStyle, curNumbering: TxtNumberingInfo) -> bool:
    global __prev_numbering_text_char
    ret_value = True

    cur_numbering_text_char = curNumbering.text[0].lower()

    if ((curStyle.number_style == NumberStyle.LowercaseRoman or curStyle.number_style == NumberStyle.UppercaseRoman)
            and cur_numbering_text_char in txtlettershelper.gLowercaseRomanNumbers):
        ret_value = chr((ord(cur_numbering_text_char) - 1) & 0xFFFF) != __prev_numbering_text_char

    if ret_value:
        __prev_numbering_text_char = cur_numbering_text_char

    return ret_value


_static_init()