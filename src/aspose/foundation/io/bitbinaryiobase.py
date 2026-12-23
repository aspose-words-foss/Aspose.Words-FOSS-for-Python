class BitBinaryIoBase:
    _buffer_size: int = 8

    def __init__(self, useMsbFirstBitOrdering: bool) -> None:
        self._use_msb_first_bit_ordering: bool = useMsbFirstBitOrdering
        self.init_buffer()

    def get_current_mask(self) -> int:
        # C# masks an int shift count to its low five bits; (byte) keeps the low eight bits
        shift = self._current_buffer_position & 0x1F
        if self._use_msb_first_bit_ordering:
            return (0x80 >> shift) & 0xFF
        return (0x01 << shift) & 0xFF

    def init_buffer(self) -> None:
        self._buffer: int = 0
        self._current_buffer_position: int = 0