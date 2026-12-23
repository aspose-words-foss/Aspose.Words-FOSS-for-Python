from aspose.foundation.charset.charset_utf_32recognizer import Charset_UTF_32Recognizer


class Charset_UTF_32_BERecognizer(Charset_UTF_32Recognizer):
    def get_char(self, input: list[int], index: int) -> int:
        if index < 0 or index + 3 >= len(input):
            raise IndexError("Index was outside the bounds of the array.")
        value = (
            (input[index] & 0xFF) << 24
            | (input[index + 1] & 0xFF) << 16
            | (input[index + 2] & 0xFF) << 8
            | (input[index + 3] & 0xFF)
        )
        # C# int is 32-bit signed: a first byte of 0x80 or more gives a negative value
        if value >= 0x80000000:
            value -= 0x100000000
        return value

    def get_name(self) -> str:
        return "UTF-32BE"