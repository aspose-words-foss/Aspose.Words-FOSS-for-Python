from __future__ import annotations
import math
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fieldcode.fieldcodexe import FieldCodeXE
    from aspose.words_foss.model.fields.update.ifieldupdatedataprovider import IFieldUpdateDataProvider

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fields.numbering.fieldseq import FieldSeq
    from aspose.words_foss.model.fields.fields.numbering.fieldseqdataprovider import FieldSeqDataProvider
    from aspose.words_foss.model.fields.fields.indexandtables.fieldxe import FieldXE


def _double_to_int32(value: float) -> int:
    if math.isnan(value):
        return 0
    if value >= 2147483647.0:
        return 2147483647
    if value <= -2147483648.0:
        return -2147483648
    return int(value)


class IndexEntryPageNumberInfo:
    InvalidPageNumber: int = -1

    def __init__(
        self,
        firstPageNumber: int,
        lastPageNumber: int,
        firstFieldSeq: 'FieldSeq',
        lastFieldSeq: 'FieldSeq',
        refFieldCode: FieldCodeXE,
        refField: 'FieldXE',
        fieldSeqDataProvider: 'FieldSeqDataProvider',
    ) -> None:
        self.__field_seq_data_provider: IFieldUpdateDataProvider = fieldSeqDataProvider
        self.__first_page_number: int = firstPageNumber
        self.__last_page_number: int = lastPageNumber
        self.__first_field_seq: 'FieldSeq' = firstFieldSeq
        self.__ref_field_code: FieldCodeXE = refFieldCode
        self.__ref_field: 'FieldXE' = refField
        self.__last_field_seq: 'FieldSeq' = lastFieldSeq

    @property
    def first_page_number(self) -> int:
        return self.__first_page_number

    @property
    def first_sequence_number(self) -> int:
        return self.get_sequence_number(self.__first_field_seq)

    def get_sequence_number(self, field: 'FieldSeq') -> int:
        if field is None:
            return 0
        constant = self.__field_seq_data_provider.get_value(field)
        if constant is None:
            return 0
        return _double_to_int32(constant.value_double)

    @property
    def has_page_range(self) -> bool:
        return self.last_page_number != IndexEntryPageNumberInfo.InvalidPageNumber

    @property
    def has_single_page_range(self) -> bool:
        return self.first_page_number == self.last_page_number

    @property
    def last_page_number(self) -> int:
        return self.__last_page_number

    @property
    def last_sequence_number(self) -> int:
        return self.get_sequence_number(self.__last_field_seq)

    @property
    def ref_field(self) -> 'FieldXE':
        return self.__ref_field

    @property
    def ref_field_code(self) -> FieldCodeXE:
        return self.__ref_field_code