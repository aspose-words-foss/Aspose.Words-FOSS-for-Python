from aspose.foundation.charset.charsetrecognizer import CharsetRecognizer


class CharsetUnicodeRecognizer(CharsetRecognizer):
    @staticmethod
    def adjust_confidence(codeUnit: int, confidence: int) -> int:
        if codeUnit == 0:
            confidence -= 10
        elif (codeUnit >= 0x20 and codeUnit <= 0xFF) or codeUnit == 0x0A:
            confidence += 10
        if confidence < 0:
            confidence = 0
        elif confidence > 100:
            confidence = 100
        return confidence

    @staticmethod
    def code_unit_16_from_bytes(hi: int, lo: int) -> int:
        return ((hi & 0xFF) << 8) | (lo & 0xFF)