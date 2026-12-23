from __future__ import annotations
import re

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import systempal
else:
    systempal = _lazy_import(globals(), 'systempal', 'aspose.foundation.common', 'systempal')

__titles: dict[str, str] = {}
__separator: list[str] = ['-', '_']
__english_title_label: str = "Chart Title"


def _static_init() -> None:
    __titles["en"] = __english_title_label  # English
    __titles["ru"] = "Название диаграммы"  # Russian
    __titles["ja"] = "グラフ タイトル"  # Japanese
    __titles["zh"] = "图表标题"  # ChineseChina
    __titles["zh-cn"] = "图表标题"  # ChineseChina
    __titles["zh-tw"] = "圖表標題"  # ChineseTaiwan
    __titles["fr"] = "Titre du graphique"  # French
    __titles["es"] = "Título del gráfico"  # Spanish
    __titles["pt"] = "Título do gráfico"  # Portuguese


def get_title() -> str:
    culture_name = systempal.get_current_culture_name().lower()

    if culture_name is None:
        return __english_title_label

    if culture_name in __titles:
        return __titles[culture_name]

    lang_only = re.split("|".join(re.escape(c) for c in __separator), culture_name)[0].lower()

    if lang_only in __titles:
        return __titles[lang_only]

    return __english_title_label


_static_init()