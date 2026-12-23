from __future__ import annotations
import copy
from typing import TYPE_CHECKING

from aspose.words_foss.model.borders.border import Border
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.formatting.htmlblocktype import HtmlBlockType
    from aspose.words_foss.model.text.parapr import ParaPr
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    HtmlBlockType = _lazy_import(globals(), 'HtmlBlockType', 'aspose.words_foss.model.formatting.htmlblocktype', 'HtmlBlockType')
    ParaPr = _lazy_import(globals(), 'ParaPr', 'aspose.words_foss.model.text.parapr', 'ParaPr')

if TYPE_CHECKING:
    from aspose.words_foss.model.formatting.htmlblockcollection import HtmlBlockCollection


def _int32(value: int) -> int:
    return ((value + 2**31) & 0xFFFFFFFF) - 2**31


class HtmlBlock:
    __margin_keys: list[int] = [1592, 1593, 1594, 1595]

    def __init__(self, id: int) -> None:
        self.__id = id
        self.__parent_id = 0
        self.__para_pr = None
        self.__html_block_type = HtmlBlockType.Div
        self.__itap = 0
        self.__html_block_collection = None

    def clone(self) -> "HtmlBlock":
        lhs = copy.copy(self)
        if self.__para_pr is not None:
            lhs.__para_pr = attrcollectionextension.clone(self.__para_pr)
        return lhs

    def get_hash_code(self) -> int:
        hash_code = self.__id
        hash_code = _int32(hash_code * 397) ^ self.__parent_id
        para_hash = self.__para_pr.get_hash_code() if self.__para_pr is not None else 0
        hash_code = _int32(hash_code * 397) ^ para_hash
        hash_code = _int32(hash_code * 397) ^ int(self.__html_block_type)
        hash_code = _int32(hash_code * 397) ^ self.__itap
        return hash_code

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def has_child(self) -> bool:
        if self.__html_block_collection is None:
            return False
        i = 0
        while i < self.__html_block_collection.count:
            if self.__html_block_collection.get_html_block_by_index(i).parent_id == self.id:
                return True
            i += 1
        return False

    @property
    def html_block_collection(self) -> "HtmlBlockCollection":
        return self.__html_block_collection

    @html_block_collection.setter
    def html_block_collection(self, value: "HtmlBlockCollection") -> None:
        self.__html_block_collection = value

    @property
    def html_block_type(self) -> HtmlBlockType:
        return self.__html_block_type

    @html_block_type.setter
    def html_block_type(self, value: HtmlBlockType) -> None:
        self.__html_block_type = value

    @property
    def id(self) -> int:
        return self.__id

    @property
    def itap(self) -> int:
        return self.__itap

    @itap.setter
    def itap(self, value: int) -> None:
        self.__itap = value

    @property
    def para_pr(self) -> ParaPr:
        if self.__para_pr is None:
            self.__para_pr = ParaPr()
        return self.__para_pr

    @property
    def parent_id(self) -> int:
        return self.__parent_id

    @parent_id.setter
    def parent_id(self, value: int) -> None:
        self.__parent_id = value

    def refine(self) -> None:
        for key in HtmlBlock.__margin_keys:
            if int(self.para_pr.fetch_attr(key)) == 0:
                self.para_pr.remove(key)
        for key in ParaPr.PossibleBorderKeys.values:
            value = self.para_pr.get_direct_attr(key)
            if value is Border.Empty or (value is not None and value == Border.Empty):
                self.para_pr.remove(key)