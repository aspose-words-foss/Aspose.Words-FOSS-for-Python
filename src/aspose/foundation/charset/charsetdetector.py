from __future__ import annotations
import typing
from typing import overload

from dotnet.exceptions import Exception
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import arrayutil
    from aspose.foundation.base import encodingutil
    from aspose.foundation.base import platformutilpal
    from aspose.foundation.io import streamutil
    from aspose.foundation.charset.charsetmatch import CharsetMatch
    from aspose.foundation.charset.charsetrecognizer import CharsetRecognizer
    from aspose.foundation.charset.textrange import TextRange
    from dotnet.encoding import Encoding
    from aspose.foundation.charset.charsetutf7recognizer import CharsetUTF7Recognizer
    from aspose.foundation.charset.charsetutf8recognizer import CharsetUTF8Recognizer
    from aspose.foundation.charset.charset_utf_16_berecognizer import Charset_UTF_16_BERecognizer
    from aspose.foundation.charset.charset_utf_16_lerecognizer import Charset_UTF_16_LERecognizer
    from aspose.foundation.charset.charset_utf_32_berecognizer import Charset_UTF_32_BERecognizer
    from aspose.foundation.charset.charset_utf_32_lerecognizer import Charset_UTF_32_LERecognizer
    from aspose.foundation.charset.charsetiso_2022recognizerjp import CharsetISO_2022RecognizerJP
    from aspose.foundation.charset.charsetiso_2022recognizercn import CharsetISO_2022RecognizerCN
    from aspose.foundation.charset.charsetiso_2022recognizerkr import CharsetISO_2022RecognizerKR
    from aspose.foundation.charset.charsetrecog_gb_18030 import CharsetRecog_gb_18030
    from aspose.foundation.charset.charsetrecog_euc_jp import CharsetRecog_euc_jp
    from aspose.foundation.charset.charsetrecog_euc_kr import CharsetRecog_euc_kr
    from aspose.foundation.charset.charsetrecog_sjis import CharsetRecog_sjis
    from aspose.foundation.charset.charsetrecog_big5 import CharsetRecog_big5
    from aspose.foundation.charset.charsetrecog_8859_1 import CharsetRecog_8859_1
    from aspose.foundation.charset.charsetrecog_8859_2 import CharsetRecog_8859_2
    from aspose.foundation.charset.charsetrecog_8859_5_ru import CharsetRecog_8859_5_ru
    from aspose.foundation.charset.charsetrecog_8859_6_ar import CharsetRecog_8859_6_ar
    from aspose.foundation.charset.charsetrecog_8859_7_el import CharsetRecog_8859_7_el
    from aspose.foundation.charset.charsetrecog_8859_8_he import CharsetRecog_8859_8_he
    from aspose.foundation.charset.charsetrecog_8859_8_i_he import CharsetRecog_8859_8_I_he
    from aspose.foundation.charset.charsetrecog_windows_1251 import CharsetRecog_windows_1251
    from aspose.foundation.charset.charsetrecog_windows_1256 import CharsetRecog_windows_1256
    from aspose.foundation.charset.charsetrecog_koi8_r import CharsetRecog_KOI8_R
    from aspose.foundation.charset.charsetrecog_8859_9_tr import CharsetRecog_8859_9_tr
else:
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    encodingutil = _lazy_import(globals(), 'encodingutil', 'aspose.foundation.base', 'encodingutil')
    platformutilpal = _lazy_import(globals(), 'platformutilpal', 'aspose.foundation.base', 'platformutilpal')
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    TextRange = _lazy_import(globals(), 'TextRange', 'aspose.foundation.charset.textrange', 'TextRange')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    CharsetUTF7Recognizer = _lazy_import(globals(), 'CharsetUTF7Recognizer', 'aspose.foundation.charset.charsetutf7recognizer', 'CharsetUTF7Recognizer')
    CharsetUTF8Recognizer = _lazy_import(globals(), 'CharsetUTF8Recognizer', 'aspose.foundation.charset.charsetutf8recognizer', 'CharsetUTF8Recognizer')
    Charset_UTF_16_BERecognizer = _lazy_import(globals(), 'Charset_UTF_16_BERecognizer', 'aspose.foundation.charset.charset_utf_16_berecognizer', 'Charset_UTF_16_BERecognizer')
    Charset_UTF_16_LERecognizer = _lazy_import(globals(), 'Charset_UTF_16_LERecognizer', 'aspose.foundation.charset.charset_utf_16_lerecognizer', 'Charset_UTF_16_LERecognizer')
    Charset_UTF_32_BERecognizer = _lazy_import(globals(), 'Charset_UTF_32_BERecognizer', 'aspose.foundation.charset.charset_utf_32_berecognizer', 'Charset_UTF_32_BERecognizer')
    Charset_UTF_32_LERecognizer = _lazy_import(globals(), 'Charset_UTF_32_LERecognizer', 'aspose.foundation.charset.charset_utf_32_lerecognizer', 'Charset_UTF_32_LERecognizer')
    CharsetISO_2022RecognizerJP = _lazy_import(globals(), 'CharsetISO_2022RecognizerJP', 'aspose.foundation.charset.charsetiso_2022recognizerjp', 'CharsetISO_2022RecognizerJP')
    CharsetISO_2022RecognizerCN = _lazy_import(globals(), 'CharsetISO_2022RecognizerCN', 'aspose.foundation.charset.charsetiso_2022recognizercn', 'CharsetISO_2022RecognizerCN')
    CharsetISO_2022RecognizerKR = _lazy_import(globals(), 'CharsetISO_2022RecognizerKR', 'aspose.foundation.charset.charsetiso_2022recognizerkr', 'CharsetISO_2022RecognizerKR')
    CharsetRecog_gb_18030 = _lazy_import(globals(), 'CharsetRecog_gb_18030', 'aspose.foundation.charset.charsetrecog_gb_18030', 'CharsetRecog_gb_18030')
    CharsetRecog_euc_jp = _lazy_import(globals(), 'CharsetRecog_euc_jp', 'aspose.foundation.charset.charsetrecog_euc_jp', 'CharsetRecog_euc_jp')
    CharsetRecog_euc_kr = _lazy_import(globals(), 'CharsetRecog_euc_kr', 'aspose.foundation.charset.charsetrecog_euc_kr', 'CharsetRecog_euc_kr')
    CharsetRecog_sjis = _lazy_import(globals(), 'CharsetRecog_sjis', 'aspose.foundation.charset.charsetrecog_sjis', 'CharsetRecog_sjis')
    CharsetRecog_big5 = _lazy_import(globals(), 'CharsetRecog_big5', 'aspose.foundation.charset.charsetrecog_big5', 'CharsetRecog_big5')
    CharsetRecog_8859_1 = _lazy_import(globals(), 'CharsetRecog_8859_1', 'aspose.foundation.charset.charsetrecog_8859_1', 'CharsetRecog_8859_1')
    CharsetRecog_8859_2 = _lazy_import(globals(), 'CharsetRecog_8859_2', 'aspose.foundation.charset.charsetrecog_8859_2', 'CharsetRecog_8859_2')
    CharsetRecog_8859_5_ru = _lazy_import(globals(), 'CharsetRecog_8859_5_ru', 'aspose.foundation.charset.charsetrecog_8859_5_ru', 'CharsetRecog_8859_5_ru')
    CharsetRecog_8859_6_ar = _lazy_import(globals(), 'CharsetRecog_8859_6_ar', 'aspose.foundation.charset.charsetrecog_8859_6_ar', 'CharsetRecog_8859_6_ar')
    CharsetRecog_8859_7_el = _lazy_import(globals(), 'CharsetRecog_8859_7_el', 'aspose.foundation.charset.charsetrecog_8859_7_el', 'CharsetRecog_8859_7_el')
    CharsetRecog_8859_8_he = _lazy_import(globals(), 'CharsetRecog_8859_8_he', 'aspose.foundation.charset.charsetrecog_8859_8_he', 'CharsetRecog_8859_8_he')
    CharsetRecog_8859_8_I_he = _lazy_import(globals(), 'CharsetRecog_8859_8_I_he', 'aspose.foundation.charset.charsetrecog_8859_8_i_he', 'CharsetRecog_8859_8_I_he')
    CharsetRecog_windows_1251 = _lazy_import(globals(), 'CharsetRecog_windows_1251', 'aspose.foundation.charset.charsetrecog_windows_1251', 'CharsetRecog_windows_1251')
    CharsetRecog_windows_1256 = _lazy_import(globals(), 'CharsetRecog_windows_1256', 'aspose.foundation.charset.charsetrecog_windows_1256', 'CharsetRecog_windows_1256')
    CharsetRecog_KOI8_R = _lazy_import(globals(), 'CharsetRecog_KOI8_R', 'aspose.foundation.charset.charsetrecog_koi8_r', 'CharsetRecog_KOI8_R')
    CharsetRecog_8859_9_tr = _lazy_import(globals(), 'CharsetRecog_8859_9_tr', 'aspose.foundation.charset.charsetrecog_8859_9_tr', 'CharsetRecog_8859_9_tr')


class CharsetDetector:
    __charset_recognizers: list[CharsetRecognizer]
    __max_input_buf_size: int = 1024 * 3
    __max_raw_buf_size: int = 1024 * 3

    def __init__(self, inputStream: typing.IO[bytes]) -> None:
        self.__raw_input: list[int] = streamutil.read_stream(inputStream, CharsetDetector.__max_raw_buf_size)

        inputStream.seek(0)
        # Set the input text (byte) data whose charset is to be detected.
        self.__input_bytes: list[int] = CharsetDetector.read_stream_filtered(
            inputStream, CharsetDetector.__max_input_buf_size, CharsetDetector.get_ignorable_text_ranges())

        self.__has_c_1_bytes: bool = CharsetDetector.has_c_1_bytes(self.__input_bytes)

    @overload
    @staticmethod
    def detect(stream: typing.IO[bytes], /) -> Encoding: ...
    @overload
    @staticmethod
    def detect(self) -> CharsetMatch: ...
    @staticmethod
    def detect(stream: typing.IO[bytes] = ..., /) -> Encoding | CharsetMatch:
        if isinstance(stream, CharsetDetector):
            return stream.__detect_best()
        pos = stream.tell()
        try:
            stream.seek(0)
            detector = CharsetDetector(stream)
            match = detector.__detect_best()
            if match is None:
                return Encoding.UTF8
            return CharsetDetector.get_encoding(match)
        except Exception as ex:
            # The line will be removed from production both in .Net and Java.
            pass
        finally:
            stream.seek(pos)

        return None

    def __detect_best(self) -> CharsetMatch:
        # Iterate over all possible charsets, remember all that give a match quality > 0.
        best_match = None
        for charset_recognizer in CharsetDetector.__charset_recognizers:
            cur_match = charset_recognizer.match_(self)
            if cur_match is None:
                continue
            if cur_match.compare_to(best_match) >= 0:
                best_match = cur_match
        return best_match

    @staticmethod
    def get_encoding(match: CharsetMatch) -> Encoding:
        charset_name = match.get_name()
        encoding = encodingutil.get_encoding(charset_name)

        # Some windows-125X and iso8859-Y charsets are very similar, but ICU4J reports
        # ISO-8859-* by default. It reports windows-125* only if short input text
        # contains bytes in the range 0x80 - 0x9F.
        # Lets reverse defaults for Windows platform.
        #
        # See also CharsetSingleByteRecognizer and
        # http://www.i18nqa.com/debug/table-iso8859-1-vs-windows-1252.html,
        # http://konfiguracja.c0.pl/iso02vscp1250en.html and google "windows-125X vs iso8859-Y".
        if platformutilpal.is_windows():
            language = match.get_language()
            if charset_name == "ISO-8859-1":
                encoding = Encoding.get_encoding("Windows-1252")
            elif charset_name == "ISO-8859-2":
                encoding = Encoding.get_encoding("Windows-1250")
            elif charset_name == "ISO-8859-7" and language == "el":
                encoding = Encoding.get_encoding("Windows-1253")
            elif charset_name == "ISO-8859-8" and language == "he":
                encoding = Encoding.get_encoding("Windows-1255")
            elif charset_name == "ISO-8859-8-I" and language == "he":
                encoding = Encoding.get_encoding("Windows-1255")
            elif charset_name == "ISO-8859-9" and language == "tr":
                encoding = Encoding.get_encoding("Windows-1254")

        return encoding

    @staticmethod
    def get_ignorable_text_ranges() -> list[TextRange]:
        ignorable_text_ranges: list[TextRange] = []

        # WORDSNET-24148 Strip base64 image data from the array of detecting bytes.
        ignorable_text_ranges.append(TextRange('"data:image', '"', ["base64"]))

        # WORDSNET-27980 Strip javascript and styles html tags from the array.
        ignorable_text_ranges.append(TextRange("<script", "script>", ['type="text/javascript"']))
        ignorable_text_ranges.append(TextRange("<style", "style>", ['type="text/css"']))

        # WORDSNET-28178 Ignore more HTML tags in detection buffer.
        # Note, that only tag names are ignored, but not the text inside them.
        # For example, in the following snippet: <td>text</td>,
        # the tags <td> and </td> will be ignored, but the 'text'
        # will be considered.
        html_tag_names = [
            "title", "body", "table", "tr", "td", "th", "font", "center", "b", "i", "div"
        ]
        for html_tag_name in html_tag_names:
            ignorable_text_ranges.append(TextRange("<" + html_tag_name, ">"))
            ignorable_text_ranges.append(TextRange("</" + html_tag_name, ">"))

        return ignorable_text_ranges

    def get_input_bytes(self) -> list[int]:
        return self.__input_bytes

    def get_input_len(self) -> int:
        return len(self.__input_bytes)

    def get_raw_input(self) -> list[int]:
        return self.__raw_input

    def get_raw_length(self) -> int:
        return len(self.__raw_input)

    @overload
    def has_c_1_bytes(self) -> bool: ...
    @overload
    def has_c_1_bytes(array: list[int], /) -> bool: ...
    def has_c_1_bytes(self, array: list[int] = ..., /) -> bool:
        if isinstance(self, CharsetDetector):
            return self.__has_c_1_bytes
        for b in self:
            if b >= 0x80:
                return True
        return False

    @staticmethod
    def read_stream_filtered(stream: typing.IO[bytes], length: int, textRangesToRemove: list[TextRange]) -> list[int]:
        # Initial read.
        src_buf = streamutil.read_stream(stream, length)
        if len(src_buf) == 0:
            return src_buf

        # Result array.
        dst_buf = [0] * len(src_buf)

        src_index = 0
        dst_index = 0
        while dst_index < len(dst_buf):
            # Read next portion of bytes to buffer being analyzed.
            if src_index >= len(src_buf):
                src_buf = streamutil.read_stream(stream, length)
                if len(src_buf) == 0:
                    return arrayutil.resize_array(dst_buf, dst_index)

                src_index = 0

            # Find text range with minimal start position to filter out.
            range_to_remove = None
            for range_ in textRangesToRemove:
                if range_.find(src_buf, src_index) and range_.is_before(range_to_remove):
                    range_to_remove = range_

            # Copy either whole source buffer, or only bytes before text being removed.
            count = 0
            length_to_copy = length if range_to_remove is None else range_to_remove.start_index - src_index
            if length_to_copy > 0:
                count = arrayutil.copy(src_buf, src_index, length_to_copy, dst_buf, dst_index)
                if count == 0:
                    return arrayutil.resize_array(dst_buf, dst_index)

            src_index += count
            dst_index += count

            if range_to_remove is None:
                continue

            # There is a range of text to remove, but its end has not been found yet.
            while range_to_remove.end_index == -1:
                # Read next portion of bytes to find end of range to remove.
                src_buf = streamutil.read_stream(stream, length)
                if len(src_buf) == 0:
                    return arrayutil.resize_array(dst_buf, dst_index)

                range_to_remove.find_end(src_buf, 0)

            # There is no end of range, exit.
            if range_to_remove.end_index == -1:
                return arrayutil.resize_array(dst_buf, dst_index)

            # Skip filtered out range of text.
            src_index = range_to_remove.next_index

        return dst_buf

    @classmethod
    def _static_init(cls) -> None:
        cls.__charset_recognizers = [
            CharsetUTF7Recognizer(),
            CharsetUTF8Recognizer(),
            Charset_UTF_16_BERecognizer(),
            Charset_UTF_16_LERecognizer(),
            Charset_UTF_32_BERecognizer(),
            Charset_UTF_32_LERecognizer(),

            CharsetISO_2022RecognizerJP(),
            CharsetISO_2022RecognizerCN(),
            CharsetISO_2022RecognizerKR(),
            CharsetRecog_gb_18030(),
            CharsetRecog_euc_jp(),
            CharsetRecog_euc_kr(),
            CharsetRecog_sjis(),
            CharsetRecog_big5(),

            CharsetRecog_8859_1(),
            CharsetRecog_8859_2(),
            CharsetRecog_8859_5_ru(),
            CharsetRecog_8859_6_ar(),
            CharsetRecog_8859_7_el(),
            CharsetRecog_8859_8_I_he(),
            CharsetRecog_8859_8_he(),
            CharsetRecog_windows_1251(),
            CharsetRecog_windows_1256(),
            CharsetRecog_KOI8_R(),
            CharsetRecog_8859_9_tr(),
        ]


CharsetDetector._static_init()