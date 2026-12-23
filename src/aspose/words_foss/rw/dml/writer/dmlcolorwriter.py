from __future__ import annotations
from typing import overload

from aspose.words_foss.model.nrx.docxnamespace import DocxNamespace
from aspose.words_foss.model.nrx.docxnamespaces import DocxNamespaces
from aspose.words_foss.model.drawing.core.dml.colors.dmlhexrgbcolor import DmlHexRgbColor
from aspose.words_foss.model.drawing.core.dml.colors.dmlplaceholdercolor import DmlPlaceholderColor
from aspose.words_foss.model.drawing.core.dml.colors.dmlpresetcolor import DmlPresetColor
from aspose.words_foss.model.drawing.core.dml.colors.dmlschemecolor import DmlSchemeColor
from aspose.words_foss.model.drawing.core.dml.colors.dmlsystemcolor import DmlSystemColor
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore

from aspose.words_foss.model.drawing.core.dml.themes import themecolorconverter
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from dotnet.exceptions import ArgumentException
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolortype import DmlColorType
    from aspose.words_foss.model.drawing.core.dml.colors.dmlhslcolor import DmlHslColor
    from aspose.words_foss.model.drawing.core.dml.colors.dmlpercentagergbcolor import DmlPercentageRgbColor
    from aspose.words_foss.rw.dml.writer.idmlshapewritercontext import IDmlShapeWriterContext
    from aspose.words_foss.rw.dml.writer import dmlcolormodifierswriter
    from aspose.words_foss.rw.dml import dmlextensionsnamespace
    from aspose.words_foss.rw.dml.writer import dmlnamespaceutil
    from aspose.words_foss.model.drawing.core.dml import dmlpercentageutil
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    DmlColorType = _lazy_import(globals(), 'DmlColorType', 'aspose.words_foss.model.drawing.core.dml.colors.dmlcolortype', 'DmlColorType')
    dmlcolormodifierswriter = _lazy_import(globals(), 'dmlcolormodifierswriter', 'aspose.words_foss.rw.dml.writer', 'dmlcolormodifierswriter')
    dmlextensionsnamespace = _lazy_import(globals(), 'dmlextensionsnamespace', 'aspose.words_foss.rw.dml', 'dmlextensionsnamespace')
    dmlnamespaceutil = _lazy_import(globals(), 'dmlnamespaceutil', 'aspose.words_foss.rw.dml.writer', 'dmlnamespaceutil')
    dmlpercentageutil = _lazy_import(globals(), 'dmlpercentageutil', 'aspose.words_foss.model.drawing.core.dml', 'dmlpercentageutil')


@overload
def write(color: DmlColor, writer: IDmlShapeWriterContext, /) -> None: ...
@overload
def write(prefix: str, color: DmlColor, writer: IDmlShapeWriterContext, /) -> None: ...
def write(color: DmlColor | str, writer: IDmlShapeWriterContext | DmlColor, writer_3: IDmlShapeWriterContext = ..., /) -> None:
    if writer_3 is ...:
        prefix = "a"
    else:
        prefix, color, writer = color, writer, writer_3
    if color is None:
        return
    color_type = color.color_type
    if color_type == DmlColorType.HexRgbColor:
        write_hex_rgb_color(prefix, color, writer)
    elif color_type == DmlColorType.HslColor:
        write_hsl_color(prefix, color, writer)
    elif color_type == DmlColorType.PercentageRgbColor:
        write_percentage_rgb_color(prefix, color, writer)
    elif color_type == DmlColorType.PlaceholderColor:
        write_placeholder_color(prefix, color, writer)
    elif color_type == DmlColorType.PresetColor:
        write_preset_color(prefix, color, writer)
    elif color_type == DmlColorType.SchemeColor:
        write_scheme_color(prefix, color, writer)
    elif color_type == DmlColorType.SystemColor:
        write_system_color(prefix, color, writer)
    else:
        raise ArgumentException("Unexpected Dml color type.")


def write_hex_rgb_color(prefix: str, hexRgbColor: DmlHexRgbColor, writer: IDmlShapeWriterContext) -> None:
    tag_name = f"{prefix}:srgbClr"
    builder = writer.builder

    builder.start_element(tag_name)

    builder.write_attribute(dmlnamespaceutil.get_attr_name(prefix, "val"), hexRgbColor.value)
    write_hex_rgb_color_index(hexRgbColor, writer)
    dmlcolormodifierswriter.write(prefix, hexRgbColor.color_modifiers, writer)

    builder.end_element(tag_name)


def write_hex_rgb_color_index(hexRgbColor: DmlHexRgbColor, writer: IDmlShapeWriterContext) -> None:

    if hexRgbColor.color_index is None:
        return

    builder = writer.builder

    clr_index_prefix = "a14"
    clr_index_val = f"{clr_index_prefix}:legacySpreadsheetColorIndex"

    is_iso_strict = writer.compliance == OoxmlComplianceCore.IsoStrict
    name_space = DocxNamespaces.get_namespace(DocxNamespace.MarkupCompatibility, is_iso_strict)

    builder.write_attribute(clr_index_val, hexRgbColor.color_index)
    builder.write_attribute("mc:Ignorable", clr_index_prefix)

    builder.write_attribute("xmlns:a14", dmlextensionsnamespace.DrawingMain)

    builder.write_attribute("xmlns:mc", name_space)


def write_hsl_color(prefix: str, hslColor: DmlHslColor, writer: IDmlShapeWriterContext) -> None:
    tag_name = f"{prefix}:hslClr"
    builder = writer.builder
    is_iso_strict = writer.compliance == OoxmlComplianceCore.IsoStrict

    builder.start_element(tag_name)
    builder.write_attribute(
        dmlnamespaceutil.get_attr_name(prefix, "hue"),
        hslColor.hue.value,
    )
    builder.write_attribute(
        dmlnamespaceutil.get_attr_name(prefix, "sat"),
        dmlpercentageutil.to_percent_or_dml_percent(hslColor.saturation, is_iso_strict),
    )
    builder.write_attribute(
        dmlnamespaceutil.get_attr_name(prefix, "lum"),
        dmlpercentageutil.to_percent_or_dml_percent(hslColor.luminance, is_iso_strict),
    )

    dmlcolormodifierswriter.write(prefix, hslColor.color_modifiers, writer)

    builder.end_element(tag_name)


def write_percent_with_zero_check(writer: IDmlShapeWriterContext, prefix: str, attribute: str, value: float) -> None:
    str_value = dmlpercentageutil.to_percent_or_dml_percent(
        value if not mathutil.is_zero(value) else 0.0,
        writer.compliance == OoxmlComplianceCore.IsoStrict,
    )
    writer.builder.write_attribute(dmlnamespaceutil.get_attr_name(prefix, attribute), str_value)


def write_percentage_rgb_color(prefix: str, percentageRgbColor: DmlPercentageRgbColor, writer: IDmlShapeWriterContext) -> None:
    tag_name = f"{prefix}:scrgbClr"
    builder = writer.builder

    builder.start_element(tag_name)

    write_percent_with_zero_check(writer, prefix, "r", percentageRgbColor.r)
    write_percent_with_zero_check(writer, prefix, "g", percentageRgbColor.g)
    write_percent_with_zero_check(writer, prefix, "b", percentageRgbColor.b)

    dmlcolormodifierswriter.write(prefix, percentageRgbColor.color_modifiers, writer)
    builder.end_element(tag_name)


def write_placeholder_color(prefix: str, placeholderColor: DmlPlaceholderColor, writer: IDmlShapeWriterContext) -> None:
    tag_name = f"{prefix}:schemeClr"
    builder = writer.builder

    builder.start_element(tag_name)
    builder.write_attribute(dmlnamespaceutil.get_attr_name(prefix, "val"), "phClr")

    dmlcolormodifierswriter.write(prefix, placeholderColor.color_modifiers, writer)

    builder.end_element(tag_name)


def write_preset_color(prefix: str, presetColor: DmlPresetColor, writer: IDmlShapeWriterContext) -> None:
    tag_name = f"{prefix}:prstClr"
    builder = writer.builder

    builder.start_element(tag_name)
    builder.write_attribute(dmlnamespaceutil.get_attr_name(prefix, "val"), presetColor.value)

    dmlcolormodifierswriter.write(prefix, presetColor.color_modifiers, writer)

    builder.end_element(tag_name)


def write_scheme_color(prefix: str, schemeColor: DmlSchemeColor, writer: IDmlShapeWriterContext) -> None:
    tag_name = f"{prefix}:schemeClr"
    builder = writer.builder

    builder.start_element(tag_name)
    builder.write_attribute(
        dmlnamespaceutil.get_attr_name(prefix, "val"),
        themecolorconverter.to_string(schemeColor.value),
    )

    dmlcolormodifierswriter.write(prefix, schemeColor.color_modifiers, writer)

    builder.end_element(tag_name)


def write_system_color(prefix: str, systemColor: DmlSystemColor, writer: IDmlShapeWriterContext) -> None:
    tag_name = f"{prefix}:sysClr"
    builder = writer.builder

    builder.start_element(tag_name)
    builder.write_attribute(dmlnamespaceutil.get_attr_name(prefix, "val"), systemColor.value)
    builder.write_attribute_if_not_default(
        dmlnamespaceutil.get_attr_name(prefix, "lastClr"),
        systemColor.last_color,
        "",
    )

    dmlcolormodifierswriter.write(prefix, systemColor.color_modifiers, writer)

    builder.end_element(tag_name)