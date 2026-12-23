from typing import overload


class AttrCollectionBackup:
    def __init__(self, pr: "WordAttrCollection") -> None:
        self.__pr: "WordAttrCollection" = pr

    @overload
    def equals(self, obj: object, /) -> bool: ...
    @overload
    def equals(self, rhs: "AttrCollectionBackup", /) -> bool: ...
    def equals(self, obj: "object | AttrCollectionBackup", /) -> bool:
        if obj is None:
            return False
        if self is obj:
            return True
        if type(obj) is not AttrCollectionBackup:
            return False
        return self.__pr.equals(obj.pr, None)

    def get_hash_code(self) -> int:
        return self.__pr.get_hash_code() if self.__pr is not None else 0

    @property
    def pr(self) -> "WordAttrCollection":
        return self.__pr

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()