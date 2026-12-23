class BitWriter:
    def __init__(self, bytes: list[int]) -> None:
        self.__bit_value: int = 0
        self.__byte_index: int = 0
        self.__byte_value: int = 0
        self.__bytes: list[int] = bytes
        self.reset_value()

    @property
    def byte_index(self) -> int:
        return self.__byte_index

    @byte_index.setter
    def byte_index(self, value: int) -> None:
        self.flush()  # Write current value
        self.reset_value()
        self.__byte_index = value

    def flush(self) -> None:
        if self.__bit_value != 128 and self.__byte_index < len(self.__bytes):
            self.write_current_byte()

    @property
    def is_byte_ended(self) -> bool:
        return self.__bit_value == 1

    def move_to_next_bit(self) -> None:
        if self.is_byte_ended:
            self.write_current_byte()
            self.byte_index = self.byte_index + 1
        else:
            self.__bit_value >>= 1

    def reset_value(self) -> None:
        self.__bit_value = 128
        self.__byte_value = 0

    def write_current_byte(self) -> None:
        index = self.byte_index
        # .NET throws IndexOutOfRangeException for an index outside the array,
        # a negative one too, where a Python list would wrap it around.
        if not 0 <= index < len(self.__bytes):
            raise IndexError("Index was outside the bounds of the array.")
        self.__bytes[index] = self.__byte_value & 0xFF

    def write_one_in_current_bit(self) -> None:
        self.__byte_value += self.__bit_value & 0xFF