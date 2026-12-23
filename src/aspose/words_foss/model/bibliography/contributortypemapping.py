from __future__ import annotations
from aspose.foundation.collections.bidirectionalmaps.stringtointbidirectionalmap import StringToIntBidirectionalMap
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.bibliography.contributortype import ContributorType
else:
    ContributorType = _lazy_import(globals(), 'ContributorType', 'aspose.words_foss.model.bibliography.contributortype', 'ContributorType')

__static_init_arg_1: list[int] = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
__static_init_arg_0: list[str] = [
    'Artist', 'Author', 'BookAuthor', 'Compiler', 'Composer', 'Conductor', 'Counsel', 'Director',
    'Editor', 'Interviewee', 'Interviewer', 'Inventor', 'Performer', 'ProducerName', 'Translator',
    'Writer',
]
__map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()


def _static_init() -> None:
    for table_index in range(len(__static_init_arg_0)):
        __map.add_entry(__static_init_arg_0[table_index], __static_init_arg_1[table_index])


def enum_to_string(contributorType: ContributorType) -> str:
    return __map.get_value(int(contributorType))


def try_string_to_enum(contributorType: str) -> tuple[bool, ContributorType]:
    int_result = __map.try_get_value(contributorType)
    result = ContributorType(int_result)
    return (not StringToIntBidirectionalMap.is_null_substitute(int_result), result)


_static_init()