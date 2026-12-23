from typing import overload

from aspose.foundation.charset.charsetrecognizer import CharsetRecognizer


class CharsetSingleByteRecognizer(CharsetRecognizer):
    class NGramParser:
        __g_gram_mask: int = 0xFFFFFF

        def __init__(self, theNgramList: list[int], theByteMap: list[int]) -> None:
            self.__byte_index: int = 0
            self.__ngram: int = 0
            self.__ngram_list: list[int] = theNgramList
            self.__byte_map: list[int] = theByteMap
            self.__ngram_count: int = 0
            self.__hit_count: int = 0
            self.__space_char: int = 0

        def add_byte(self, b: int) -> None:
            self.__ngram = ((self.__ngram << 8) + (b & 0xFF)) & self.__g_gram_mask
            self.lookup(self.__ngram)

        def lookup(self, thisNgram: int) -> None:
            self.__ngram_count += 1
            if self.search(self.__ngram_list, thisNgram) >= 0:
                self.__hit_count += 1

        def next_byte(self, det: 'CharsetDetector') -> int:
            if self.__byte_index >= det.get_input_len():
                return -1

            value = det.get_input_bytes()[self.__byte_index] & 0xFF
            self.__byte_index += 1
            return value

        def parse(self, det: 'CharsetDetector', spaceCh: int) -> int:
            self.__space_char = spaceCh
            self.parse_characters(det)

            # TODO: Is this OK? The buffer could have ended in the middle of a word...
            self.add_byte(self.__space_char)
            raw_percent = float(self.__hit_count) / float(self.__ngram_count)

            # TODO - This is a bit of a hack to take care of a case
            # were we were getting a confidence of 135...
            if raw_percent > 0.33:
                return 98

            return int(raw_percent * 300.0)

        def parse_characters(self, det: 'CharsetDetector') -> None:
            ignore_space = False
            b = self.next_byte(det)
            while b >= 0:
                mb = self.__byte_map[b]

                # TODO: 0x20 might not be a space in all character sets...
                if mb != 0:
                    if not (mb == self.__space_char and ignore_space):
                        self.add_byte(mb)

                    ignore_space = (mb == self.__space_char)

                b = self.next_byte(det)

        @staticmethod
        def search(table: list[int], value: int) -> int:
            index = 0
            if table[index + 32] <= value:
                index += 32

            if table[index + 16] <= value:
                index += 16

            if table[index + 8] <= value:
                index += 8

            if table[index + 4] <= value:
                index += 4

            if table[index + 2] <= value:
                index += 2

            if table[index + 1] <= value:
                index += 1

            if table[index] > value:
                index -= 1

            if index < 0 or table[index] != value:
                return -1

            return index

    class NGramsPlusLang:
        def __init__(self, la: str, ng: list[int]) -> None:
            self.mLang: str = la
            self.mNGrams: list[int] = ng

    @overload
    @staticmethod
    def match_(det: 'CharsetDetector', ngrams: list[int], byteMap: list[int], /) -> int: ...

    @overload
    @staticmethod
    def match_(det: 'CharsetDetector', ngrams: list[int], byteMap: list[int], spaceChar: int, /) -> int: ...

    @staticmethod
    def match_(det: 'CharsetDetector', ngrams: list[int], byteMap: list[int], spaceChar: int = ..., /) -> int:
        if spaceChar is ...:
            spaceChar = 0x20

        parser = CharsetSingleByteRecognizer.NGramParser(ngrams, byteMap)
        return parser.parse(det, spaceChar)