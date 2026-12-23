import copy

from aspose.words_foss.model.markup.sdt.sdtcontrolproperties import SdtControlProperties


class SdtDocPart(SdtControlProperties):
    def __init__(self) -> None:
        super().__init__()
        self.__is_unique: bool = False
        self.__building_block_type: str = ""
        self.__building_block_category: str = ""

    @property
    def building_block_category(self) -> str:
        return self.__building_block_category

    @building_block_category.setter
    def building_block_category(self, value: str) -> None:
        self.__building_block_category = value

    @property
    def building_block_type(self) -> str:
        return self.__building_block_type

    @building_block_type.setter
    def building_block_type(self, value: str) -> None:
        self.__building_block_type = value

    def clone(self) -> SdtControlProperties:
        return copy.copy(self)

    @property
    def is_unique(self) -> bool:
        return self.__is_unique

    @is_unique.setter
    def is_unique(self, value: bool) -> None:
        self.__is_unique = value