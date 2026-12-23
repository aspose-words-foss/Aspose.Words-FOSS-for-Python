from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections import dictionaryextension
    from aspose.foundation.common import systempal
else:
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    systempal = _lazy_import(globals(), 'systempal', 'aspose.foundation.common', 'systempal')

__titles: dict[str, str] = {}
__default_title_label: str = "Axis Title"


def get_title() -> str:
    result = dictionaryextension.get_value_or_null(__titles, systempal.get_current_culture_name())
    if result is None:
        return __default_title_label
    return result


def prepare_titles() -> None:
    __titles["en"] = "Axis Title"                  # English
    __titles["en-AU"] = "Axis Title"               # English (Australia)
    __titles["en-BZ"] = "Axis Title"               # English (Belize)
    __titles["en-CA"] = "Axis Title"               # English (Canada)
    __titles["en-IN"] = "Axis Title"               # English (India)
    __titles["en-IE"] = "Axis Title"               # English (Ireland)
    __titles["en-JM"] = "Axis Title"               # English (Jamaica)
    __titles["en-MY"] = "Axis Title"               # English (Malaysia)
    __titles["en-NZ"] = "Axis Title"               # English (New Zealand)
    __titles["en-PH"] = "Axis Title"               # English (Republic of the Philippines)
    __titles["en-SG"] = "Axis Title"               # English (Singapore)
    __titles["en-ZA"] = "Axis Title"               # English (South Africa)
    __titles["en-TT"] = "Axis Title"               # English (Trinidad and Tobago)
    __titles["en-GB"] = "Axis Title"               # English (United Kingdom)
    __titles["en-US"] = "Axis Title"               # English (United States)
    __titles["en-ZW"] = "Axis Title"               # English (Zimbabwe)

    __titles["ja"] = "軸ラベル"                    # Japanese
    __titles["ja-JP"] = "軸ラベル"                 # Japanese (Japan)
    __titles["ru"] = "Название оси"                # Russian
    __titles["ru-RU"] = "Название оси"             # Russian (Russia)


def _static_init() -> None:
    prepare_titles()


_static_init()