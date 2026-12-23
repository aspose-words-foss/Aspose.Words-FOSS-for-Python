class QuadByteQueue:
    def __init__(self) -> None:
        self.__tale_index: int = -1
        self.__buffer: list[int] = [0] * 4

    def enqueue(self, item: int) -> None:
        self.__tale_index = (self.__tale_index + 1) if self.__tale_index < 3 else 0
        if not 0 <= self.__tale_index < len(self.__buffer):
            raise IndexError("Index was outside the bounds of the array.")
        self.__buffer[self.__tale_index] = item

    @property
    def int_value(self) -> int:
        index = self.__tale_index
        result = 0
        for i in range(0, 32, 8):
            # C# indexes the array here: index is -1 before the first Enqueue
            if not 0 <= index < len(self.__buffer):
                raise IndexError("Index was outside the bounds of the array.")
            result |= self.__buffer[index] << i
            index = 3 if index == 0 else index - 1
        # C# int is 32-bit: wrap the result to a signed value
        result &= 0xFFFFFFFF
        return result - 0x100000000 if result & 0x80000000 else result