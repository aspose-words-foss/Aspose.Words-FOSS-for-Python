from dotnet.encoding._shared import Shared


class EncoderFallback:

    dotnet_name = "System.Text.EncoderFallback"

    replacement_fallback = Shared("EncoderFallback.ReplacementFallback")
    exception_fallback = Shared("EncoderFallback.ExceptionFallback")

    def create_fallback_buffer(self):
        raise NotImplementedError

    @property
    def max_char_count(self):
        raise NotImplementedError

    def equals(self, value):
        return self is value

    def get_hash_code(self):
        return id(self) & 0x7FFFFFFF
