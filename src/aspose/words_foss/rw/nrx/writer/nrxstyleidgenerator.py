from __future__ import annotations
import re

from aspose.words_foss.model.styles import styleconvertutil
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.foundation.collections.caseinsensitivehashset import CaseInsensitiveHashSet
    from aspose.foundation.collections.generic.isetgeneric import ISetGeneric
    from aspose.words_foss.model.styles.style import Style
    from aspose.words_foss.model.styles.stylecollection import StyleCollection
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')
    CaseInsensitiveHashSet = _lazy_import(globals(), 'CaseInsensitiveHashSet', 'aspose.foundation.collections.caseinsensitivehashset', 'CaseInsensitiveHashSet')


class NrxStyleIdGenerator:
    __regex_make_style_id: re.Pattern[str] = re.compile("[^-a-zA-Z0-9]*", re.DOTALL)

    def __init__(self, styles: StyleCollection) -> None:

        styles_count = styles.count
        self.__style_id_by_istd_table: IntToObjDictionary[str] = IntToObjDictionary(styles_count)
        self.__style_aliases_ids_by_istd_table: IntToObjDictionary[list[str]] = IntToObjDictionary()
        self.__style_id_table: ISetGeneric[str] = CaseInsensitiveHashSet()

        for i in range(styles_count):
            self.add_style_id(styles[i])

    def add_style_id(self, style: Style) -> None:
        if style.built_in:
            # This gives a locale-independent DOCX name of a built-in style, suitable for most cases.
            style_name = styleconvertutil.style_identifier_to_xml(style.style_identifier, style.name)
            # However, some DOCX names, such as "annotation reference" are not what we need.
            # We do a trick of converting a DOCX name to a DOC/model name such as "Comment Reference".
            style_name = styleconvertutil.xml_to_style_name(style_name)
        else:
            style_name = style.name

        # If the resulting style name is an empty string, then "a" is taken as a name.
        style_istd = style.istd
        style_id = self.generate_style_id_by_name("a", style_name)
        self.__style_id_by_istd_table.add(style_istd, style_id)

        # Style aliases if any present. They are comma separated.
        aliases = style.styles.get_aliases(style, False)
        if stringutil.has_chars(aliases):
            aliases_array = aliases.split(",")
            for i in range(len(aliases_array) - 1, -1, -1):
                aliases_array[i] = self.generate_style_id_by_name(style_id, aliases_array[i])

            self.__style_aliases_ids_by_istd_table.add(style_istd, aliases_array)

    def ensure_unique_style_id(self, styleId: str) -> str:
        argumentutil.check_has_chars(styleId, "styleId")

        new_style_id = styleId

        k = 0
        while self.__style_id_table.contains(new_style_id):
            new_style_id = styleId + str(k)
            k += 1

        return new_style_id

    def generate_style_id_by_name(self, defaultPrefix: str, styleName: str) -> str:
        # Remove all characters from the style name that are not -, A-Z, a-z, 0-9.
        style_id = NrxStyleIdGenerator.__regex_make_style_id.sub("", styleName)

        if style_id == "":
            style_id = defaultPrefix

        style_id = self.ensure_unique_style_id(style_id)
        self.__style_id_table.add(style_id)
        return style_id

    def get_style_aliases_ids(self, istd: int) -> list[str]:
        return self.__style_aliases_ids_by_istd_table[istd]

    def get_style_id(self, istd: int) -> str:
        return self.__style_id_by_istd_table[istd]