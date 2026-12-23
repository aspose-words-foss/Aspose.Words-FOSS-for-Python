from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.html.css.rules.csslistruleselector import CssListRuleSelector
    from aspose.words_foss.rw.html.css.rules.csslistruletype import CssListRuleType
    from dotnet.encoding import StringBuilder
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    CssListRuleType = _lazy_import(globals(), 'CssListRuleType', 'aspose.words_foss.rw.html.css.rules.csslistruletype', 'CssListRuleType')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')


class CssListRulePrelude:
    def __init__(self, listDefName: str, listLevelName: str, lfoName: str) -> None:

        self.__list_def_name = listDefName
        self.__list_level_name = listLevelName.lower()
        self.__lfo_name = lfoName

        has_list_level_name = stringutil.has_chars(self.__list_level_name)
        if stringutil.has_chars(self.__lfo_name):
            self.__list_rule_type = (
                CssListRuleType.ListLevelLfo if has_list_level_name else CssListRuleType.ListLfo
            )
        else:
            self.__list_rule_type = (
                CssListRuleType.ListLevel if has_list_level_name else CssListRuleType.ListDef
            )

    @property
    def lfo_name(self) -> str:
        return self.__lfo_name

    @property
    def list_def_name(self) -> str:
        return self.__list_def_name

    @property
    def list_level_name(self) -> str:
        return self.__list_level_name

    @property
    def list_rule_type(self) -> CssListRuleType:
        return self.__list_rule_type

    def matches(self, listRuleType: CssListRuleType, selector: CssListRuleSelector) -> bool:
        if listRuleType != self.__list_rule_type:
            return False

        if not stringutil.equals_ignore_case(selector.list_def_name, self.__list_def_name):
            return False

        list_level_name_matches = stringutil.equals_ignore_case(
            selector.list_level_name, self.__list_level_name
        )
        lfo_name_matches = stringutil.equals_ignore_case(selector.lfo_name, self.__lfo_name)

        if listRuleType == CssListRuleType.ListDef:
            # We have already checked that the list def name matches.
            return True
        if listRuleType == CssListRuleType.ListLevel:
            return list_level_name_matches
        if listRuleType == CssListRuleType.ListLfo:
            return lfo_name_matches
        if listRuleType == CssListRuleType.ListLevelLfo:
            return list_level_name_matches and lfo_name_matches

        return False

    def to_css(self) -> str:
        css_builder = StringBuilder()

        css_builder.append("@list ")
        css_builder.append(self.__list_def_name)

        if stringutil.has_chars(self.__list_level_name):
            css_builder.append(':')
            css_builder.append(self.__list_level_name)

        if stringutil.has_chars(self.__lfo_name):
            css_builder.append(' ')
            css_builder.append(self.__lfo_name)

        return css_builder.to_string()