from dotnet.encoding._shared import Shared


class DecoderFallback:

    dotnet_name = "System.Text.DecoderFallback"

    replacement_fallback = Shared("DecoderFallback.ReplacementFallback")
    exception_fallback = Shared("DecoderFallback.ExceptionFallback")

    def create_fallback_buffer(self):
        raise NotImplementedError

    @property
    def max_char_count(self):
        raise NotImplementedError

    def equals(self, value):
        return self is value

    def get_hash_code(self):
        return id(self) & 0x7FFFFFFF
