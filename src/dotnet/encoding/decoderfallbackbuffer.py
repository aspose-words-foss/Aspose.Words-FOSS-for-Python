class DecoderFallbackBuffer:

    dotnet_name = "System.Text.DecoderFallbackBuffer"

    def fallback(self, bytesUnknown, index):
        raise NotImplementedError

    def get_next_char(self):
        raise NotImplementedError

    def move_previous(self):
        raise NotImplementedError

    @property
    def remaining(self):
        raise NotImplementedError

    def reset(self):
        while self.get_next_char() != "\x00":
            pass
