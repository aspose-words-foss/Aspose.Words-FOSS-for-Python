from __future__ import annotations
from aspose.foundation.collections.bidirectionalmaps.stringtointbidirectionalmap import StringToIntBidirectionalMap
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.bibliography.sourcetype import SourceType
else:
    SourceType = _lazy_import(globals(), 'SourceType', 'aspose.words_foss.model.bibliography.sourcetype', 'SourceType')

__static_init_arg_1: list[int] = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]
__static_init_arg_0: list[str] = [
    'ArticleInAPeriodical', 'Book', 'BookSection', 'JournalArticle', 'ConferenceProceedings',
    'Report', 'SoundRecording', 'Performance', 'Art', 'DocumentFromInternetSite', 'InternetSite',
    'Film', 'Interview', 'Patent', 'ElectronicSource', 'Case', 'Misc',
]
__map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()


def _static_init() -> None:
    for table_index in range(len(__static_init_arg_0)):
        __map.add_entry(__static_init_arg_0[table_index], __static_init_arg_1[table_index])


def enum_to_string(sourceType: SourceType) -> str:
    return __map.get_value(int(sourceType))


def string_to_enum(sourceType: str) -> SourceType:
    return SourceType(__map.get_value(sourceType, int(SourceType.Misc)))


_static_init()