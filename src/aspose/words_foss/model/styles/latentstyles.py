from __future__ import annotations

import copy

from aspose.words_foss.model.styles.latentstyles_partial_part_1 import LatentStyles_partial_part_1
from aspose.words_foss.model.styles.latentstyles_partial_part_2 import LatentStyles_partial_part_2
from aspose.words_foss.model.styles.latentstyles_partial_part_3 import LatentStyles_partial_part_3
from aspose.words_foss.model.styles.latentstyles_partial_part_4 import LatentStyles_partial_part_4
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.generic.sortedintegerlistgeneric import SortedIntegerListGeneric
    from aspose.words_foss.model.styles.latentstyle import LatentStyle
    from aspose.words_foss.model.styles.stylecollection import StyleCollection
else:
    SortedIntegerListGeneric = _lazy_import(globals(), 'SortedIntegerListGeneric', 'aspose.foundation.collections.generic.sortedintegerlistgeneric', 'SortedIntegerListGeneric')
    LatentStyle = _lazy_import(globals(), 'LatentStyle', 'aspose.words_foss.model.styles.latentstyle', 'LatentStyle')
    StyleCollection = _lazy_import(globals(), 'StyleCollection', 'aspose.words_foss.model.styles.stylecollection', 'StyleCollection')


class LatentStyles(LatentStyles_partial_part_1, LatentStyles_partial_part_2, LatentStyles_partial_part_3, LatentStyles_partial_part_4):
    def __init__(self) -> None:
        self.__items: SortedIntegerListGeneric[LatentStyle] = SortedIntegerListGeneric()
        self.__default_locked_state: bool = False
        self.__default_quick_format: bool = False
        self.__default_semi_hidden: bool = True
        self.__default_ui_priority: int = 99
        self.__default_unhide_when_used: bool = True
        self.__known_styles_count: int = StyleCollection.MaxKnownSti2007

    def add(self, latentStyle: LatentStyle) -> None:
        self.__items.add(int(latentStyle.style_identifier), latentStyle)

    def add_default(self, sti: StyleIdentifier, uiPriority: int, semiHidden: bool, unhideWhenUsed: bool, quickFormat: bool) -> None:
        self.add(LatentStyle(sti, False, quickFormat, semiHidden, uiPriority, unhideWhenUsed))

    def clone(self) -> LatentStyles:
        latent_styles = copy.copy(self)
        latent_styles.__items = SortedIntegerListGeneric()
        for i in range(self.__items.count):
            latent_style = self.__items.get_by_index(i)
            latent_styles.__items.add(self.__items.get_key(i), latent_style.clone())
        return latent_styles

    @property
    def count(self) -> int:
        return self.__items.count

    def equals(self, defLatentStyles: LatentStyles) -> bool:
        if defLatentStyles.count != self.count:
            return False
        for i in range(self.count):
            if not defLatentStyles[i].equals(self[i]):
                return False
        return True


    @property
    def known_styles_count(self) -> int:
        return self.__known_styles_count

    @known_styles_count.setter
    def known_styles_count(self, value: int) -> None:
        self.__known_styles_count = value

    def __getitem__(self, styleIdenitifier: StyleIdentifier | int) -> LatentStyle:
        if isinstance(styleIdenitifier, StyleIdentifier):
            return self.__items[int(styleIdenitifier)]
        return self.__items.get_by_index(styleIdenitifier)