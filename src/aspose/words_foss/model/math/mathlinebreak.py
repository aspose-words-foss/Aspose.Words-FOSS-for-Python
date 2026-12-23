import copy

from aspose.words_foss.model.formatting.icomplexattr import IComplexAttr


class MathLineBreak(IComplexAttr):
    def __init__(self) -> None:
        self.__alignment: int = 0

    @property
    def alignment(self) -> int:
        return self.__alignment

    @alignment.setter
    def alignment(self, value: int) -> None:
        self.__alignment = 255 if value > 255 else (0 if value < 0 else value)

    def deep_clone_complex_attr(self) -> IComplexAttr:
        return copy.copy(self)

    def get_hash_code(self) -> int:
        return self.__alignment

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def is_default_alignment(self) -> bool:
        return self.__alignment == 0

    @property
    def is_inherited_complex_attr(self) -> bool:
        return False