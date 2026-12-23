from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.rw.html.parser.feature import Feature
else:
    StringToObjDictionary = _lazy_import(globals(), 'StringToObjDictionary', 'aspose.foundation.collections.auto.stringtoobjdictionary', 'StringToObjDictionary')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')


class Features:
    def __init__(self, *features: Feature) -> None:
        self.__features: StringToObjDictionary[Feature] = StringToObjDictionary()
        for feature in features:
            self.__features[feature.name] = feature

    def add(self, feature: Feature) -> None:
        self.__features[feature.name] = feature

    def get(self, featureName: str) -> Feature:
        return self.__features[featureName]

    def to_string(self) -> str:
        result = StringBuilder()
        for feature in self.__features.values:
            if result.length > 0:
                result.append("; ")
            result.append(feature)
        return result.to_string()

    def __str__(self) -> str:
        return self.to_string()