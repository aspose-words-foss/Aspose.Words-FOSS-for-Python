from aspose.foundation.charset.charsetmultibyterecognizer import CharsetMultiByteRecognizer


class CharsetRecog_euc(CharsetMultiByteRecognizer):
    def next_char(self, it: CharsetMultiByteRecognizer.IteratedChar, det: 'CharsetDetector') -> bool:
        it.index = it.nextIndex
        it.error = False
        first_byte = it.charValue = it.next_byte(det)
        if first_byte < 0:
            # Ran off the end of the input data
            it.done = True
            return not it.done

        if first_byte <= 0x8D:
            # single byte char
            return not it.done

        second_byte = it.next_byte(det)
        it.charValue = (it.charValue << 8) | second_byte

        if 0xA1 <= first_byte <= 0xFE:
            # Two byte Char
            if second_byte < 0xA1:
                it.error = True
            return not it.done

        if first_byte == 0x8E:
            # Code Set 2.
            # In EUC-JP, total char size is 2 bytes, only one byte of actual char value.
            # In EUC-TW, total char size is 4 bytes, three bytes contribute to char value.
            # We don't know which we've got.
            # Treat it like EUC-JP.  If the data really was EUC-TW, the following two
            # bytes will look like a well formed 2 byte char.
            if second_byte < 0xA1:
                it.error = True
            return not it.done

        if first_byte == 0x8F:
            # Code set 3.
            # Three byte total char size, two bytes of actual char value.
            third_byte = it.next_byte(det)
            it.charValue = (it.charValue << 8) | third_byte
            if third_byte < 0xA1:
                it.error = True

        return not it.done