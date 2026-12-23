from dotnet.exceptions import ArgumentException


class DecoderFallbackException(ArgumentException):

    dotnet_name = "System.Text.DecoderFallbackException"

    def __init__(self, message=None, bytesUnknown=None, index=0):
        inner = None
        if isinstance(bytesUnknown, BaseException):
            inner, bytesUnknown = bytesUnknown, None
        super().__init__("Value does not fall within the expected range." if message is None else message, inner)
        self._bytes_unknown = None if bytesUnknown is None else list(bytesUnknown)
        self._index = index
        self.h_result = -2147024809

    @classmethod
    def _of(cls, unknown, index):
        shown = "".join(f"[{b:02X}]" for b in unknown[:20]) + (" ..." if len(unknown) > 20 else "")
        return cls(f"Unable to translate bytes {shown} at index {index} from specified code page to Unicode.",
                   unknown, index)

    @property
    def bytes_unknown(self):
        return self._bytes_unknown

    @property
    def index(self):
        return self._index
