from __future__ import annotations

import copy
from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.settings.customcompatibilitysetting import CustomCompatibilitySetting
    from dotnet.exceptions import NotImplementedException
    from aspose.words_foss.model.settings.mswordversion import MsWordVersion
    from aspose.words_foss.model.settings.mswordversioncore import MsWordVersionCore
else:
    CustomCompatibilitySetting = _lazy_import(globals(), 'CustomCompatibilitySetting', 'aspose.words_foss.model.settings.customcompatibilitysetting', 'CustomCompatibilitySetting')
    NotImplementedException = _lazy_import(globals(), 'NotImplementedException', 'dotnet.exceptions', 'NotImplementedException')
    MsWordVersion = _lazy_import(globals(), 'MsWordVersion', 'aspose.words_foss.model.settings.mswordversion', 'MsWordVersion')
    MsWordVersionCore = _lazy_import(globals(), 'MsWordVersionCore', 'aspose.words_foss.model.settings.mswordversioncore', 'MsWordVersionCore')

if TYPE_CHECKING:
    from aspose.words_foss.model.settings.compatibilityoptions import CompatibilityOptions


class CompatibilityOptions_partial_part_2:
    def clone(self) -> CompatibilityOptions:
        lhs = copy.copy(self)
        lhs._CompatibilityOptions__custom_settings = (
            self._CompatibilityOptions__custom_settings.clone()
        )
        return lhs

    @staticmethod
    def init_word_2010_options(co: CompatibilityOptions) -> None:
        from aspose.words_foss.model.settings.compatibilityoptions import CompatibilityOptions

        schema_uri = CompatibilityOptions._CompatibilityOptions__schema_uri
        value = CompatibilityOptions._CompatibilityOptions__value
        co.custom_compatibility_settings.add(
            CustomCompatibilitySetting("compatibilityMode", schema_uri, "14")
        )
        co.custom_compatibility_settings.add(
            CustomCompatibilitySetting(
                "overrideTableStyleFontSizeAndJustification", schema_uri, value
            )
        )
        co.custom_compatibility_settings.add(
            CustomCompatibilitySetting("enableOpenTypeFeatures", schema_uri, value)
        )
        co.custom_compatibility_settings.add(
            CustomCompatibilitySetting("doNotFlipMirrorIndents", schema_uri, value)
        )

    @staticmethod
    def init_word_2013_options(co: CompatibilityOptions) -> None:
        from aspose.words_foss.model.settings.compatibilityoptions import CompatibilityOptions

        schema_uri = CompatibilityOptions._CompatibilityOptions__schema_uri
        value = CompatibilityOptions._CompatibilityOptions__value
        CompatibilityOptions.init_word_2010_options(co)
        co.custom_compatibility_settings["compatibilityMode"].value = "15"
        co.custom_compatibility_settings.add(
            CustomCompatibilitySetting(
                "differentiateMultirowTableHeaders", schema_uri, value
            )
        )

    @staticmethod
    def init_word_2016_options(co: CompatibilityOptions) -> None:
        from aspose.words_foss.model.settings.compatibilityoptions import CompatibilityOptions

        # No changes in comparison with MS Word 2013.
        CompatibilityOptions.init_word_2013_options(co)

    @staticmethod
    def init_word_2019_options(co: CompatibilityOptions) -> None:
        from aspose.words_foss.model.settings.compatibilityoptions import CompatibilityOptions

        # No changes in comparison with MS Word 2013.
        CompatibilityOptions.init_word_2013_options(co)

    @property
    def is_need_convert_to_newer_version(self) -> bool:
        return self._CompatibilityOptions__is_optimized and (
            self._CompatibilityOptions__ms_word_version >= MsWordVersionCore.Word2007
        )

    @property
    def is_optimized(self) -> bool:
        return self._CompatibilityOptions__is_optimized

    @is_optimized.setter
    def is_optimized(self, value: bool) -> None:
        self._CompatibilityOptions__is_optimized = value

    @property
    def is_word_2013_or_later_compatible(self) -> bool:
        return self._CompatibilityOptions__ms_word_version >= MsWordVersionCore.Word2013

    @property
    def msw_version(self) -> MsWordVersionCore:
        return self._CompatibilityOptions__ms_word_version

    @msw_version.setter
    def msw_version(self, value: MsWordVersionCore) -> None:
        self._CompatibilityOptions__ms_word_version = value

    def optimize_for(self, version: MsWordVersion) -> None:
        from aspose.words_foss.model.settings.compatibilityoptions import CompatibilityOptions

        self.clear()
        if version == MsWordVersion.Word2000:
            self._CompatibilityOptions__ms_word_version = MsWordVersionCore.Word2000
            CompatibilityOptions.init_word_2000_options(self)
        elif version == MsWordVersion.Word2002:
            self._CompatibilityOptions__ms_word_version = MsWordVersionCore.Word2002
            CompatibilityOptions.init_word_2002_options(self)
        elif version == MsWordVersion.Word2003:
            self._CompatibilityOptions__ms_word_version = MsWordVersionCore.Word2003
            CompatibilityOptions.init_word_2003_options(self)
        elif version == MsWordVersion.Word2007:
            self._CompatibilityOptions__ms_word_version = MsWordVersionCore.Word2007
            # 2007 options already set by default.
        elif version == MsWordVersion.Word2010:
            self._CompatibilityOptions__ms_word_version = MsWordVersionCore.Word2010
            CompatibilityOptions.init_word_2010_options(self)
        elif version == MsWordVersion.Word2013:
            self._CompatibilityOptions__ms_word_version = MsWordVersionCore.Word2013
            CompatibilityOptions.init_word_2013_options(self)
        elif version == MsWordVersion.Word2016:
            self._CompatibilityOptions__ms_word_version = MsWordVersionCore.Word2016
            CompatibilityOptions.init_word_2016_options(self)
        elif version == MsWordVersion.Word2019:
            self._CompatibilityOptions__ms_word_version = MsWordVersionCore.Word2019
            CompatibilityOptions.init_word_2019_options(self)
        else:
            # This should never happen, so report it if it does.
            raise NotImplementedException("Please report exception.")

        self._CompatibilityOptions__is_optimized = True