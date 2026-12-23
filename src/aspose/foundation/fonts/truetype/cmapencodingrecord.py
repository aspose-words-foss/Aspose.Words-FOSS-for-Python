class CmapEncodingRecord:
    def __init__(self, platformId: int, encodingId: int, format: int, position: int) -> None:
        self.__platform_id: int = platformId
        self.__encoding_id: int = encodingId
        self.__format: int = format
        self.__position: int = position

    @property
    def encoding_id(self) -> int:
        return self.__encoding_id

    @property
    def format(self) -> int:
        return self.__format

    @property
    def platform_id(self) -> int:
        return self.__platform_id

    @property
    def position(self) -> int:
        return self.__position