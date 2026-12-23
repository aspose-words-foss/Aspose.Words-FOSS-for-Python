from __future__ import annotations
from typing import overload

from aspose.words_foss.model.formatting.irunattrsource import IRunAttrSource
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import InvalidOperationException
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.foundation.drawing.hslcolor import HSLColor
    from aspose.words_foss.model.text.complexfontname import ComplexFontName
    from aspose.words_foss.model.drawing.charts.core.defaults import dmlchartfontdefaults
    from aspose.words_foss.model.drawing.charts.core.dmlchartspace import DmlChartSpace
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxpr import DmlChartTxPr
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
    from aspose.words_foss.model.drawing.core.dml.text.dmlparagraph import DmlParagraph
    from aspose.words_foss.model.drawing.core.dml.text.dmlrunproperties import DmlRunProperties
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.model.drawing.core.dml.text import runprconverter
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.themes.theme import Theme
    from aspose.words_foss.model.drawing.core.dml.themes.themefontcore import ThemeFontCore
else:
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    HSLColor = _lazy_import(globals(), 'HSLColor', 'aspose.foundation.drawing.hslcolor', 'HSLColor')
    ComplexFontName = _lazy_import(globals(), 'ComplexFontName', 'aspose.words_foss.model.text.complexfontname', 'ComplexFontName')
    dmlchartfontdefaults = _lazy_import(globals(), 'dmlchartfontdefaults', 'aspose.words_foss.model.drawing.charts.core.defaults', 'dmlchartfontdefaults')
    DmlFill = _lazy_import(globals(), 'DmlFill', 'aspose.words_foss.model.drawing.core.dml.fills.dmlfill', 'DmlFill')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    runprconverter = _lazy_import(globals(), 'runprconverter', 'aspose.words_foss.model.drawing.core.dml.text', 'runprconverter')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    Theme = _lazy_import(globals(), 'Theme', 'aspose.words_foss.model.themes.theme', 'Theme')
    ThemeFontCore = _lazy_import(globals(), 'ThemeFontCore', 'aspose.words_foss.model.drawing.core.dml.themes.themefontcore', 'ThemeFontCore')


class ChartDmlRunPropertiesSourceBase(IRunAttrSource):
    def __init__(self, chartSpace: DmlChartSpace) -> None:
        self.__chart_space: DmlChartSpace = chartSpace

    @property
    def chart_space_tx_pr(self) -> DmlChartTxPr:
        return self.__chart_space.tx_pr

    def clear_all_run_properties(self) -> None:
        for run_properties in self.get_run_properties_enumerable():
            run_properties.remove_all()

    def clear_run_attrs(self) -> None:
        self.clear_all_run_properties()

    @staticmethod
    def clone_run_property_value(value: object) -> object:
        if isinstance(value, DmlFill):
            return value.clone()

        return value

    def ensure_general_run_properties_exist(self, toSetProperty: bool) -> None:
        raise NotImplementedError

    def fetch_default_run_property_value(self, key: int) -> object:
        # See DmlChartFontDefaults.GetDefaultRunPr for more information.
        if key == fontattr.NameAscii:
            theme = self.theme
            font_name = theme.get_font_name(ThemeFontCore.MinorAscii) if theme is not None else None
            return ComplexFontName.from_name(
                font_name if font_name is not None else dmlchartfontdefaults.DefaultFontName
            )
        if key == fontattr.Size:
            return convertutilcore.point_to_half_point(
                9 if self.is_chart_ex else dmlchartfontdefaults.DefaultFontSizeInPoints
            )
        if key == fontattr.Kerning:
            return 0 if self.is_chart_ex else 24  # half points
        if key == fontattr.Color:
            return self.get_default_text_color()
        return RunPr.fetch_default_attr(key)

    def fetch_inherited_run_attr(self, key: int) -> object:
        value = self.fetch_inherited_run_property_value(key)
        if value is not None:
            return value

        return self.fetch_default_run_property_value(key)

    def fetch_inherited_run_property_value(self, key: int) -> object:
        raise NotImplementedError

    @property
    def general_run_properties(self) -> DmlRunProperties:
        raise NotImplementedError

    def get_default_text_color(self) -> DrColor:
        if not self.is_chart_ex:
            return DrColor.Empty

        hsl_color = HSLColor(DrColor.from_native_color(self.theme.colors.dark_1))
        # It seems MS Word calculates the color in this way.
        hsl_color.lum = 1 - (1 - hsl_color.lum) * 0.65
        return hsl_color.to_dr_color()

    @overload
    def get_direct_run_attr(self, key: int, /) -> object: ...
    @overload
    def get_direct_run_attr(self, key: int, revisionsView: RevisionsView, /) -> object: ...
    def get_direct_run_attr(self, key: int, revisionsView: RevisionsView = ..., /) -> object:
        if (self.general_run_properties is not None) and runprconverter.is_property_specified(
            self.general_run_properties, key
        ):
            return self.get_property_value(key, self.general_run_properties)

        # A Font object doesn't try to get inherited Fill attribute: do it here.
        if key == fontattr.EffectFill:
            return self.fetch_inherited_run_property_value(key)

        return None

    def get_paragraph_enumerable(self) -> list[DmlParagraph]:
        raise NotImplementedError

    def get_property_value(self, key: int, runProperties: DmlRunProperties) -> object:
        theme = self.theme
        # Let's resolve theme font names like "+mn-cs".
        if (theme is None) and self.is_font_name_key(key):
            theme = Theme.built_in_theme()

        return runprconverter.get_property(runProperties, key, theme, True)

    def get_run_properties_enumerable(self) -> list[DmlRunProperties]:
        raise NotImplementedError

    def get_value_from_parent_run_properties(self, key: int, parentRunProperties: DmlRunProperties) -> object:
        value = self.get_property_value(key, parentRunProperties)
        if (value is not None) and self.need_clone_inherited_run_property_value(key):
            # The 'value' is a mutable object instance: we need to make a clone and put to GeneralRunProperties.
            value = self.clone_run_property_value(value)
            self.ensure_general_run_properties_exist(False)
            runprconverter.set_property(self.general_run_properties, key, value, self.theme)

        return value

    @property
    def is_chart_ex(self) -> bool:
        return self.__chart_space.is_chart_ex

    @staticmethod
    def is_font_name_key(key: int) -> bool:
        return key in (
            fontattr.NameAscii,
            fontattr.NameBi,
            fontattr.NameFarEast,
            fontattr.NameOther,
        )

    @staticmethod
    def need_clone_inherited_run_property_value(key: int) -> bool:
        return key == fontattr.EffectFill

    @staticmethod
    def need_throw_exception_when_setting_run_attr(key: int) -> bool:
        # These Font properties are currently not supported by chart objects. Font.Border.get and
        # Font.Shading.get have a behavior that if the property value is null, a new instance is
        # created and set to IRunAttrSource: do not generate the exception at this case.
        if key in (fontattr.Border, fontattr.Shading):
            return False

        return not runprconverter.is_property_supported(key)

    def remove_run_attr(self, key: int) -> None:
        # Clear the property in the all runs/fields and paragraphs of the text.
        for run_properties in self.get_run_properties_enumerable():
            runprconverter.clear_property(run_properties, key)

    def set_run_attr(self, key: int, value: object) -> None:
        if self.need_throw_exception_when_setting_run_attr(key):
            raise InvalidOperationException("The property is not supported on a chart object.")

        self.ensure_general_run_properties_exist(True)

        # Set the property for all runs/fields and paragraphs of the text.
        for run_properties in self.get_run_properties_enumerable():
            runprconverter.set_property(run_properties, key, value, self.theme)

        # Set the flag indicating that run properties of the paragraphs are not empty.
        for paragraph in self.get_paragraph_enumerable():
            paragraph.properties.has_default_run_properties = True

    @property
    def theme(self) -> Theme:
        return self.__chart_space.dml.document.get_theme_internal()