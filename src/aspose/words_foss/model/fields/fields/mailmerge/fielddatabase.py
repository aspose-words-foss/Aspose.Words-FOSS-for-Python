from __future__ import annotations

from abc import ABC, abstractmethod
from enum import IntEnum
from typing import overload

from aspose.foundation.base import debug
from aspose.words_foss.model.borders.border import Border
from aspose.words_foss.model.tables.cell import Cell
from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.fields.mailmerge.fielddatabase_partial_part_1 import FieldDatabase_partial_part_1
from aspose.words_foss.model.fields.fieldcode.ifieldcodetokeninfoprovider import IFieldCodeTokenInfoProvider
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.tables.preferredwidth import PreferredWidth
from aspose.words_foss.model.tables.row import Row
from aspose.words_foss.model.text.run import Run
from aspose.words_foss.model.borders.shading import Shading
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from aspose.words_foss.model.tables.table import Table
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.foundation.base import arrayutil
    from aspose.foundation.base import mathutil
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.formatting.attrcollection import AttrCollection
    from aspose.words_foss.model.formatting import cellattr
    from aspose.words_foss.model.styles.conditionalstyle import ConditionalStyle
    from aspose.words_foss.model.styles.conditionalstyletype import ConditionalStyleType
    from aspose.words_foss.model.fields.fields.mailmerge.fielddatabaseformatattributes import FieldDatabaseFormatAttributes
    from aspose.words_foss.model.fields.fields.mailmerge.fielddatabasetableformat import FieldDatabaseTableFormat
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.formatting import tableattr
    from aspose.words_foss.model.styles.tablestyle import TableStyle
    from aspose.words_foss.model.borders.textureindex import TextureIndex
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    cellattr = _lazy_import(globals(), 'cellattr', 'aspose.words_foss.model.formatting', 'cellattr')
    ConditionalStyleType = _lazy_import(globals(), 'ConditionalStyleType', 'aspose.words_foss.model.styles.conditionalstyletype', 'ConditionalStyleType')
    FieldDatabaseFormatAttributes = _lazy_import(globals(), 'FieldDatabaseFormatAttributes', 'aspose.words_foss.model.fields.fields.mailmerge.fielddatabaseformatattributes', 'FieldDatabaseFormatAttributes')
    FieldDatabaseTableFormat = _lazy_import(globals(), 'FieldDatabaseTableFormat', 'aspose.words_foss.model.fields.fields.mailmerge.fielddatabasetableformat', 'FieldDatabaseTableFormat')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    tableattr = _lazy_import(globals(), 'tableattr', 'aspose.words_foss.model.formatting', 'tableattr')
    TextureIndex = _lazy_import(globals(), 'TextureIndex', 'aspose.words_foss.model.borders.textureindex', 'TextureIndex')


class FieldDatabase(FieldDatabase_partial_part_1, Field, IFieldCodeTokenInfoProvider):
    __format_attributes_switch: str = "\\b"
    __connection_switch: str = "\\c"
    __file_name_switch: str = "\\d"
    __first_record_switch: str = "\\f"
    __insert_headings_switch: str = "\\h"
    __table_format_switch: str = "\\l"
    __insert_once_on_mail_merge_switch: str = "\\o"
    __query_switch: str = "\\s"
    __last_record_switch: str = "\\t"
    __table_format_to_style_map: dict[FieldDatabaseTableFormat, StyleIdentifier] = {}

    @classmethod
    def _static_init(cls) -> None:
        cls.__table_format_to_style_map.update({
            FieldDatabaseTableFormat.Simple1: StyleIdentifier.TableSimple1,
            FieldDatabaseTableFormat.Simple2: StyleIdentifier.TableSimple2,
            FieldDatabaseTableFormat.Simple3: StyleIdentifier.TableSimple3,
            FieldDatabaseTableFormat.Classic1: StyleIdentifier.TableClassic1,
            FieldDatabaseTableFormat.Classic2: StyleIdentifier.TableClassic2,
            FieldDatabaseTableFormat.Classic3: StyleIdentifier.TableClassic3,
            FieldDatabaseTableFormat.Classic4: StyleIdentifier.TableClassic4,
            FieldDatabaseTableFormat.Colorful1: StyleIdentifier.TableColorful1,
            FieldDatabaseTableFormat.Colorful2: StyleIdentifier.TableColorful2,
            FieldDatabaseTableFormat.Colorful3: StyleIdentifier.TableColorful3,
            FieldDatabaseTableFormat.Columns1: StyleIdentifier.TableColumns1,
            FieldDatabaseTableFormat.Columns2: StyleIdentifier.TableColumns2,
            FieldDatabaseTableFormat.Columns3: StyleIdentifier.TableColumns3,
            FieldDatabaseTableFormat.Columns4: StyleIdentifier.TableColumns4,
            FieldDatabaseTableFormat.Columns5: StyleIdentifier.TableColumns5,
            FieldDatabaseTableFormat.Grid1: StyleIdentifier.TableGrid1,
            FieldDatabaseTableFormat.Grid2: StyleIdentifier.TableGrid2,
            FieldDatabaseTableFormat.Grid3: StyleIdentifier.TableGrid3,
            FieldDatabaseTableFormat.Grid4: StyleIdentifier.TableGrid4,
            FieldDatabaseTableFormat.Grid5: StyleIdentifier.TableGrid5,
            FieldDatabaseTableFormat.Grid6: StyleIdentifier.TableGrid6,
            FieldDatabaseTableFormat.Grid7: StyleIdentifier.TableGrid7,
            FieldDatabaseTableFormat.Grid8: StyleIdentifier.TableGrid8,
            FieldDatabaseTableFormat.List1: StyleIdentifier.TableList1,
            FieldDatabaseTableFormat.List2: StyleIdentifier.TableList2,
            FieldDatabaseTableFormat.List3: StyleIdentifier.TableList3,
            FieldDatabaseTableFormat.List4: StyleIdentifier.TableList4,
            FieldDatabaseTableFormat.List5: StyleIdentifier.TableList5,
            FieldDatabaseTableFormat.List6: StyleIdentifier.TableList6,
            FieldDatabaseTableFormat.List7: StyleIdentifier.TableList7,
            FieldDatabaseTableFormat.List8: StyleIdentifier.TableList8,
            FieldDatabaseTableFormat.ThreeDimensionalFx1: StyleIdentifier.Table3DEffects1,
            FieldDatabaseTableFormat.ThreeDimensionalFx2: StyleIdentifier.Table3DEffects2,
            FieldDatabaseTableFormat.ThreeDimensionalFx3: StyleIdentifier.Table3DEffects3,
            FieldDatabaseTableFormat.Contemporary: StyleIdentifier.TableContemporary,
            FieldDatabaseTableFormat.Elegant: StyleIdentifier.TableElegant,
            FieldDatabaseTableFormat.Professional: StyleIdentifier.TableProfessional,
            FieldDatabaseTableFormat.Subtle1: StyleIdentifier.TableSubtle1,
            FieldDatabaseTableFormat.Subtle2: StyleIdentifier.TableSubtle2,
            FieldDatabaseTableFormat.Web1: StyleIdentifier.TableWeb1,
            FieldDatabaseTableFormat.Web2: StyleIdentifier.TableWeb2,
            FieldDatabaseTableFormat.Web3: StyleIdentifier.TableWeb3,
        })

    class FieldDatabaseTableStyleApplier:

        class AttrPrSource(IntEnum):
            TablePr = 0
            CellPr = 1
            RunPr = 2

            @classmethod
            def _missing_(cls, value):
                if not isinstance(value, int):
                    return None
                member = int.__new__(cls, value)
                member._name_ = str(value)
                member._value_ = value
                return member

        class ITableStyle(ABC):
            @abstractmethod
            def __getitem__(self, attrPrSource: FieldDatabase.FieldDatabaseTableStyleApplier.AttrPrSource) -> AttrCollection:
                raise NotImplementedError

        class ConditionalStyleAdapter(ITableStyle):
            def __init__(self, conditionalStyle: ConditionalStyle) -> None:
                self.__conditional_style: ConditionalStyle = conditionalStyle

            def __getitem__(self, attrPrSource: FieldDatabase.FieldDatabaseTableStyleApplier.AttrPrSource) -> AttrCollection:
                source = FieldDatabase.FieldDatabaseTableStyleApplier.AttrPrSource
                if attrPrSource == source.TablePr:
                    return self.__conditional_style.table_pr
                if attrPrSource == source.CellPr:
                    return self.__conditional_style.cell_pr
                if attrPrSource == source.RunPr:
                    return self.__conditional_style.run_pr
                raise ArgumentOutOfRangeException("attrPrSource")

        class TableStyleAdapter(ITableStyle):
            def __init__(self, tableStyle: TableStyle) -> None:
                self.__table_style: TableStyle = tableStyle

            def __getitem__(self, attrPrSource: FieldDatabase.FieldDatabaseTableStyleApplier.AttrPrSource) -> AttrCollection:
                source = FieldDatabase.FieldDatabaseTableStyleApplier.AttrPrSource
                if attrPrSource == source.TablePr:
                    return self.__table_style.table_pr
                if attrPrSource == source.CellPr:
                    return self.__table_style.cell_pr
                if attrPrSource == source.RunPr:
                    return self.__table_style.run_pr
                raise ArgumentOutOfRangeException("attrPrSource")

        class StyleMapping:
            def __init__(self) -> None:
                # Keys are tuples of the formats: a list cannot be a dict key,
                # and C# keys these arrays by reference, one per call.
                self.__last_formats: list[int] | None = None
                self.__table_attrs_mapping: dict[tuple[int, ...], list[int]] = {}
                self.__run_attrs_mapping: dict[tuple[int, ...], list[int]] = {}
                self.__cell_attrs_mapping: dict[tuple[int, ...], list[int]] = {}

            def get_attr_pr_source_mapping(self, attrPrSource: FieldDatabase.FieldDatabaseTableStyleApplier.AttrPrSource) -> dict[list[int], list[int]]:
                source = FieldDatabase.FieldDatabaseTableStyleApplier.AttrPrSource
                if attrPrSource == source.TablePr:
                    return self.__table_attrs_mapping
                if attrPrSource == source.CellPr:
                    return self.__cell_attrs_mapping
                if attrPrSource == source.RunPr:
                    return self.__run_attrs_mapping
                raise ArgumentOutOfRangeException("attrPrSource")

            def get_mapped_attrs(self, specifiedFormats: FieldDatabaseFormatAttributes, attrPrSource: FieldDatabase.FieldDatabaseTableStyleApplier.AttrPrSource) -> list[int]:
                result: list[int] = []
                attr_pr_source_mapping = self.get_attr_pr_source_mapping(attrPrSource)
                for formats in attr_pr_source_mapping:
                    if not FieldDatabase.FieldDatabaseTableStyleApplier.are_all_formats_specified(specifiedFormats, list(formats)):
                        continue
                    for key in attr_pr_source_mapping[formats]:
                        result.append(key)
                return result

            def map_attrs(self, attrPrSource: FieldDatabase.FieldDatabaseTableStyleApplier.AttrPrSource, keys: list[int]) -> FieldDatabase.FieldDatabaseTableStyleApplier.StyleMapping:
                attr_pr_source_mapping = self.get_attr_pr_source_mapping(attrPrSource)
                lookup = tuple(self.__last_formats)
                mapped_keys = attr_pr_source_mapping.get(lookup)
                if mapped_keys is None:
                    mapped_keys = []
                    attr_pr_source_mapping[lookup] = mapped_keys
                for key in keys:
                    mapped_keys.append(key)
                return self

            def then_copy_cell_attrs(self, *keys: int) -> FieldDatabase.FieldDatabaseTableStyleApplier.StyleMapping:
                return self.map_attrs(FieldDatabase.FieldDatabaseTableStyleApplier.AttrPrSource.CellPr, list(keys))

            def then_copy_run_attrs(self, *keys: int) -> FieldDatabase.FieldDatabaseTableStyleApplier.StyleMapping:
                return self.map_attrs(FieldDatabase.FieldDatabaseTableStyleApplier.AttrPrSource.RunPr, list(keys))

            def then_copy_table_attrs(self, *keys: int) -> FieldDatabase.FieldDatabaseTableStyleApplier.StyleMapping:
                return self.map_attrs(FieldDatabase.FieldDatabaseTableStyleApplier.AttrPrSource.TablePr, list(keys))

            def when_formats_are_specified(self, *formats: int) -> FieldDatabase.FieldDatabaseTableStyleApplier.StyleMapping:
                self.__last_formats = list(formats)
                return self

        __light: int = 192
        __dark: int = 128
        __mapping: FieldDatabase.FieldDatabaseTableStyleApplier.StyleMapping = StyleMapping()
        __bands_rows_cols_corners_order: list[ConditionalStyleType]
        __bands_cols_rows_corners_order: list[ConditionalStyleType]

        @classmethod
        def _static_init(cls) -> None:
            mapping = cls.__mapping
            mapping.when_formats_are_specified(int(FieldDatabaseFormatAttributes.Borders)) \
                .then_copy_table_attrs(tableattr.BorderTop, tableattr.BorderLeft, tableattr.BorderBottom, tableattr.BorderRight, tableattr.BorderHorizontal, tableattr.BorderVertical) \
                .then_copy_table_attrs(tableattr.LeftPadding, tableattr.TopPadding, tableattr.BottomPadding, tableattr.RightPadding) \
                .then_copy_table_attrs(tableattr.LeftIndent) \
                .then_copy_table_attrs(tableattr.CellSpacing) \
                .then_copy_cell_attrs(cellattr.BorderTop, cellattr.BorderLeft, cellattr.BorderBottom, cellattr.BorderRight, cellattr.BorderHorizontal, cellattr.BorderVertical) \
                .then_copy_cell_attrs(cellattr.BorderDiagonalDown, cellattr.BorderDiagonalUp)

            mapping.when_formats_are_specified(int(FieldDatabaseFormatAttributes.Shading)) \
                .then_copy_cell_attrs(cellattr.Shading)

            mapping.when_formats_are_specified(int(FieldDatabaseFormatAttributes.Font)) \
                .then_copy_run_attrs(fontattr.Bold, fontattr.Italic, fontattr.BoldBi, fontattr.ItalicBi, fontattr.AllCaps)

            mapping.when_formats_are_specified(int(FieldDatabaseFormatAttributes.Shading), int(FieldDatabaseFormatAttributes.Font)) \
                .then_copy_run_attrs(fontattr.Color)

            cls.__bands_rows_cols_corners_order = [
                ConditionalStyleType.OddRowBanding,
                ConditionalStyleType.EvenRowBanding,
                ConditionalStyleType.OddColumnBanding,
                ConditionalStyleType.EvenColumnBanding,
                ConditionalStyleType.FirstRow,
                ConditionalStyleType.LastRow,
                ConditionalStyleType.FirstColumn,
                ConditionalStyleType.LastColumn,
                ConditionalStyleType.TopLeftCell,
                ConditionalStyleType.TopRightCell,
                ConditionalStyleType.BottomLeftCell,
                ConditionalStyleType.BottomRightCell,
            ]
            cls.__bands_cols_rows_corners_order = [
                ConditionalStyleType.OddRowBanding,
                ConditionalStyleType.EvenRowBanding,
                ConditionalStyleType.OddColumnBanding,
                ConditionalStyleType.EvenColumnBanding,
                ConditionalStyleType.FirstColumn,
                ConditionalStyleType.LastColumn,
                ConditionalStyleType.FirstRow,
                ConditionalStyleType.LastRow,
                ConditionalStyleType.TopLeftCell,
                ConditionalStyleType.TopRightCell,
                ConditionalStyleType.BottomLeftCell,
                ConditionalStyleType.BottomRightCell,
            ]

        @staticmethod
        def apply(table: Table, style: TableStyle, tableFormat: FieldDatabaseTableFormat, specifiedFormats: FieldDatabaseFormatAttributes) -> None:
            applier = FieldDatabase.FieldDatabaseTableStyleApplier
            if (tableFormat == FieldDatabaseTableFormat.None_
                    or applier.is_format_specified(specifiedFormats, FieldDatabaseFormatAttributes.Borders)
                    or applier.is_format_specified(specifiedFormats, FieldDatabaseFormatAttributes.Shading)):
                applier.clear_table_style(table)

            if applier.is_format_specified(specifiedFormats, FieldDatabaseFormatAttributes.AutoFit):
                table.preferred_width = PreferredWidth.Auto
                table.allow_auto_fit = True
            else:
                table.preferred_width = PreferredWidth.from_percent(100)
                table.allow_auto_fit = False

            if style is None:
                return

            table.table_pr.set_attr(tableattr.StyleOptions, int(specifiedFormats))
            table.set_attr_on_all_rows(tableattr.StyleOptions, int(specifiedFormats))

            applier.copy_table_style(table, style, tableFormat, specifiedFormats)

        @overload
        @staticmethod
        def apply_gray_scale(value: object, /) -> object: ...
        @overload
        @staticmethod
        def apply_gray_scale(value: DrColor, /) -> DrColor: ...
        @overload
        @staticmethod
        def apply_gray_scale(value: Shading, /) -> Shading: ...
        @overload
        @staticmethod
        def apply_gray_scale(value: Border, /) -> Border: ...
        @staticmethod
        def apply_gray_scale(value: object | DrColor | Shading | Border, /) -> object | DrColor | Shading | Border:
            applier = FieldDatabase.FieldDatabaseTableStyleApplier
            if isinstance(value, DrColor):
                if value.is_gray:
                    return value
                light = applier.__light
                dark = applier.__dark
                if applier.is_light(value):
                    return DrColor(value.a, light, light, light)
                return DrColor(value.a, dark, dark, dark)

            if isinstance(value, Shading):
                if value.texture == TextureIndex.TextureSolid:
                    if (applier.is_black_or_white(value.background_pattern_color_internal)
                            and applier.is_black_or_white(value.foreground_pattern_color_internal)):
                        return value
                    result = value.clone()
                    result.texture = (TextureIndex.Texture30Percent
                                      if applier.is_light(result.background_pattern_color_internal)
                                      and applier.is_light(result.foreground_pattern_color_internal)
                                      else TextureIndex.Texture60Percent)
                    if not applier.is_black_or_white(result.background_pattern_color_internal):
                        result.background_pattern_color_internal = DrColor.Black
                    if not applier.is_black_or_white(result.foreground_pattern_color_internal):
                        result.foreground_pattern_color_internal = DrColor.Black
                    return result
                if value.background_pattern_color_internal.is_gray and value.foreground_pattern_color_internal.is_gray:
                    return value
                result = value.clone()
                result.background_pattern_color_internal = applier.apply_gray_scale(result.background_pattern_color_internal)
                result.foreground_pattern_color_internal = applier.apply_gray_scale(result.foreground_pattern_color_internal)
                return result

            if isinstance(value, Border):
                if value.color_internal.is_gray:
                    return value
                result = value.clone()
                result.color_internal = applier.apply_gray_scale(result.color_internal)
                return result

            return value

        @staticmethod
        def are_all_formats_specified(specifiedFormats: FieldDatabaseFormatAttributes, formats: list[int]) -> bool:
            applier = FieldDatabase.FieldDatabaseTableStyleApplier
            for i in formats:
                fmt = FieldDatabaseFormatAttributes(i)
                if not applier.is_format_specified(specifiedFormats, fmt):
                    return False
            return True

        @staticmethod
        def clear_table_style(table: Table) -> None:
            table.table_pr.clear()
            for row in table.rows:
                row.table_pr.clear()
                for cell in row.cells:
                    cell.cell_pr.clear()
                    for paragraph in cell.paragraphs:
                        paragraph.para_pr.clear()
                        for run in paragraph.runs:
                            run.run_pr.clear()

        @staticmethod
        def copy_attrs(specifiedFormats: FieldDatabaseFormatAttributes, dest: AttrCollection, style: FieldDatabase.FieldDatabaseTableStyleApplier.ITableStyle, attrPrSource: FieldDatabase.FieldDatabaseTableStyleApplier.AttrPrSource, *keysToIgnore: int) -> None:
            applier = FieldDatabase.FieldDatabaseTableStyleApplier
            source = style[attrPrSource]
            if source is None:
                return
            for key in applier.__mapping.get_mapped_attrs(specifiedFormats, attrPrSource):
                if arrayutil.contains(list(keysToIgnore), key):
                    continue
                value = source.get_direct_attr(key)
                if value is None:
                    continue
                if not applier.is_format_specified(specifiedFormats, FieldDatabaseFormatAttributes.Color):
                    value = applier.apply_gray_scale(value)
                dest.set_attr(key, value)

        @staticmethod
        def copy_cell_attrs(style: FieldDatabase.FieldDatabaseTableStyleApplier.ITableStyle, cell: Cell, specifiedFormats: FieldDatabaseFormatAttributes, *keysToIgnore: int) -> None:
            applier = FieldDatabase.FieldDatabaseTableStyleApplier
            applier.copy_attrs(specifiedFormats, cell.cell_pr, style, applier.AttrPrSource.CellPr, *keysToIgnore)
            for paragraph in cell.paragraphs:
                applier.copy_paragraph_attrs(style, paragraph, specifiedFormats, *keysToIgnore)

        @staticmethod
        def copy_paragraph_attrs(style: FieldDatabase.FieldDatabaseTableStyleApplier.ITableStyle, paragraph: Paragraph, specifiedFormats: FieldDatabaseFormatAttributes, *keysToIgnore: int) -> None:
            applier = FieldDatabase.FieldDatabaseTableStyleApplier
            applier.copy_attrs(specifiedFormats, paragraph.paragraph_break_run_pr, style, applier.AttrPrSource.RunPr, *keysToIgnore)
            for run in paragraph.runs:
                applier.copy_run_attrs(style, run, specifiedFormats, *keysToIgnore)

        @staticmethod
        def copy_row_attrs(style: FieldDatabase.FieldDatabaseTableStyleApplier.ITableStyle, row: Row, specifiedFormats: FieldDatabaseFormatAttributes, *keysToIgnore: int) -> None:
            applier = FieldDatabase.FieldDatabaseTableStyleApplier
            for cell in row.cells:
                applier.copy_cell_attrs(style, cell, specifiedFormats, *keysToIgnore)

        @staticmethod
        def copy_run_attrs(style: FieldDatabase.FieldDatabaseTableStyleApplier.ITableStyle, run: Run, specifiedFormats: FieldDatabaseFormatAttributes, *keysToIgnore: int) -> None:
            applier = FieldDatabase.FieldDatabaseTableStyleApplier
            applier.copy_attrs(specifiedFormats, run.run_pr, style, applier.AttrPrSource.RunPr, *keysToIgnore)

        @staticmethod
        def copy_table_attrs(style: FieldDatabase.FieldDatabaseTableStyleApplier.ITableStyle, table: Table, specifiedFormats: FieldDatabaseFormatAttributes, *keysToIgnore: int) -> None:
            applier = FieldDatabase.FieldDatabaseTableStyleApplier
            applier.copy_attrs(specifiedFormats, table.table_pr, style, applier.AttrPrSource.TablePr, *keysToIgnore)
            for row in table.rows:
                # table attributes must be specified for all rows. by design.
                applier.copy_attrs(specifiedFormats, row.table_pr, style, applier.AttrPrSource.TablePr, *keysToIgnore)
                applier.copy_row_attrs(style, row, specifiedFormats, *keysToIgnore)

        @staticmethod
        def copy_table_style(table: Table, style: TableStyle, tableFormat: FieldDatabaseTableFormat, specifiedFormats: FieldDatabaseFormatAttributes) -> None:
            applier = FieldDatabase.FieldDatabaseTableStyleApplier
            applier.copy_table_attrs(applier.TableStyleAdapter(style), table, specifiedFormats)

            tableStyleOverrideTypeOrder = applier.get_table_style_override_type_order(tableFormat)
            for tableStyleOverrideType in tableStyleOverrideTypeOrder:
                conditionalStyle = style.conditional_styles[tableStyleOverrideType]
                if not conditionalStyle.has_formatting:
                    continue

                tableStyle = applier.ConditionalStyleAdapter(conditionalStyle)

                if tableStyleOverrideType == ConditionalStyleType.FirstColumn:
                    if applier.is_format_specified(specifiedFormats, FieldDatabaseFormatAttributes.FirstColumn):
                        for row in table.rows:
                            keysToIgnore = ([cellattr.BorderRight]
                                            if (not mathutil.is_odd(row.row_index)
                                                and applier.ignore_first_column_even_cell_right_border(tableFormat))
                                            else [])
                            applier.copy_cell_attrs(tableStyle, row.first_cell, specifiedFormats, *keysToIgnore)
                elif tableStyleOverrideType == ConditionalStyleType.LastColumn:
                    if applier.is_format_specified(specifiedFormats, FieldDatabaseFormatAttributes.LastColumn):
                        for row in table.rows:
                            applier.copy_cell_attrs(tableStyle, row.last_cell, specifiedFormats)
                elif tableStyleOverrideType == ConditionalStyleType.FirstRow:
                    if applier.is_format_specified(specifiedFormats, FieldDatabaseFormatAttributes.FirstRow):
                        applier.copy_row_attrs(tableStyle, table.first_row, specifiedFormats)
                elif tableStyleOverrideType == ConditionalStyleType.LastRow:
                    if applier.is_format_specified(specifiedFormats, FieldDatabaseFormatAttributes.LastRow):
                        applier.copy_row_attrs(tableStyle, table.last_row, specifiedFormats)
                elif tableStyleOverrideType == ConditionalStyleType.TopLeftCell:
                    if applier.is_format_specified(specifiedFormats, applier.get_corner_format_attribute(tableFormat, tableStyleOverrideType)):
                        applier.copy_cell_attrs(tableStyle, table.first_row.first_cell, specifiedFormats)
                elif tableStyleOverrideType == ConditionalStyleType.TopRightCell:
                    if applier.is_format_specified(specifiedFormats, applier.get_corner_format_attribute(tableFormat, tableStyleOverrideType)):
                        applier.copy_cell_attrs(tableStyle, table.first_row.last_cell, specifiedFormats)
                elif tableStyleOverrideType == ConditionalStyleType.BottomLeftCell:
                    if applier.is_format_specified(specifiedFormats, applier.get_corner_format_attribute(tableFormat, tableStyleOverrideType)):
                        applier.copy_cell_attrs(tableStyle, table.last_row.first_cell, specifiedFormats)
                elif tableStyleOverrideType == ConditionalStyleType.BottomRightCell:
                    if applier.is_format_specified(specifiedFormats, applier.get_corner_format_attribute(tableFormat, tableStyleOverrideType)):
                        applier.copy_cell_attrs(tableStyle, table.last_row.last_cell, specifiedFormats)
                elif tableStyleOverrideType == ConditionalStyleType.OddRowBanding:
                    bandSize = style.table_pr.style_row_band_size
                    rowsCount = table.rows.count
                    for rowIndex in range(rowsCount):
                        if applier.is_row_banded(rowIndex, bandSize, True, rowsCount, specifiedFormats, tableFormat):
                            applier.copy_row_attrs(tableStyle, table.rows[rowIndex], specifiedFormats)
                elif tableStyleOverrideType == ConditionalStyleType.EvenRowBanding:
                    bandSize = style.table_pr.style_row_band_size
                    rowsCount = table.rows.count
                    for rowIndex in range(rowsCount):
                        if applier.is_row_banded(rowIndex, bandSize, False, rowsCount, specifiedFormats, tableFormat):
                            applier.copy_row_attrs(tableStyle, table.rows[rowIndex], specifiedFormats)
                elif tableStyleOverrideType == ConditionalStyleType.OddColumnBanding:
                    for row in table.rows:
                        for cellIndex in range(0, row.cells.count, 2):
                            applier.copy_cell_attrs(tableStyle, row.cells[cellIndex], specifiedFormats)
                elif tableStyleOverrideType == ConditionalStyleType.EvenColumnBanding:
                    for row in table.rows:
                        for cellIndex in range(1, row.cells.count, 2):
                            applier.copy_cell_attrs(tableStyle, row.cells[cellIndex], specifiedFormats)
                else:
                    raise ArgumentOutOfRangeException()

        @staticmethod
        def get_column_and_row_related_corner_format_attribute(tableStyleOverrideType: ConditionalStyleType) -> FieldDatabaseFormatAttributes:
            if tableStyleOverrideType == ConditionalStyleType.TopRightCell:
                return FieldDatabaseFormatAttributes.LastColumn
            if tableStyleOverrideType == ConditionalStyleType.BottomLeftCell:
                return FieldDatabaseFormatAttributes.LastRow
            if tableStyleOverrideType == ConditionalStyleType.TopLeftCell:
                return FieldDatabaseFormatAttributes.FirstRow
            if tableStyleOverrideType == ConditionalStyleType.BottomRightCell:
                return FieldDatabaseFormatAttributes.None_
            raise ArgumentOutOfRangeException()

        @staticmethod
        def get_column_related_corner_format_attribute(tableStyleOverrideType: ConditionalStyleType) -> FieldDatabaseFormatAttributes:
            if tableStyleOverrideType in (ConditionalStyleType.TopLeftCell, ConditionalStyleType.BottomLeftCell):
                return FieldDatabaseFormatAttributes.FirstColumn
            if tableStyleOverrideType in (ConditionalStyleType.TopRightCell, ConditionalStyleType.BottomRightCell):
                return FieldDatabaseFormatAttributes.LastColumn
            raise ArgumentOutOfRangeException()

        @staticmethod
        def get_corner_format_attribute(tableFormat: FieldDatabaseTableFormat, tableStyleOverrideType: ConditionalStyleType) -> FieldDatabaseFormatAttributes:
            applier = FieldDatabase.FieldDatabaseTableStyleApplier
            if tableFormat in (FieldDatabaseTableFormat.Columns1, FieldDatabaseTableFormat.Columns2, FieldDatabaseTableFormat.Columns3,
                               FieldDatabaseTableFormat.Grid5, FieldDatabaseTableFormat.Grid6, FieldDatabaseTableFormat.Grid7,
                               FieldDatabaseTableFormat.ThreeDimensionalFx1, FieldDatabaseTableFormat.ThreeDimensionalFx2,
                               FieldDatabaseTableFormat.ThreeDimensionalFx3, FieldDatabaseTableFormat.Subtle2):
                return applier.get_column_related_corner_format_attribute(tableStyleOverrideType)
            if tableFormat in (FieldDatabaseTableFormat.Classic1, FieldDatabaseTableFormat.Classic2):
                return applier.get_column_and_row_related_corner_format_attribute(tableStyleOverrideType)
            return applier.get_row_related_corner_format_attribute(tableStyleOverrideType)

        @staticmethod
        def get_row_related_corner_format_attribute(tableStyleOverrideType: ConditionalStyleType) -> FieldDatabaseFormatAttributes:
            if tableStyleOverrideType in (ConditionalStyleType.TopLeftCell, ConditionalStyleType.TopRightCell):
                return FieldDatabaseFormatAttributes.FirstRow
            if tableStyleOverrideType in (ConditionalStyleType.BottomLeftCell, ConditionalStyleType.BottomRightCell):
                return FieldDatabaseFormatAttributes.LastRow
            raise ArgumentOutOfRangeException()

        @staticmethod
        def get_table_style_override_type_order(tableFormat: FieldDatabaseTableFormat) -> list[ConditionalStyleType]:
            applier = FieldDatabase.FieldDatabaseTableStyleApplier
            if tableFormat in (FieldDatabaseTableFormat.Colorful2, FieldDatabaseTableFormat.Subtle2):
                return applier.__bands_cols_rows_corners_order
            return applier.__bands_rows_cols_corners_order

        @staticmethod
        def ignore_first_column_even_cell_right_border(tableFormat: FieldDatabaseTableFormat) -> bool:
            if tableFormat in (FieldDatabaseTableFormat.ThreeDimensionalFx2, FieldDatabaseTableFormat.ThreeDimensionalFx3):
                return True
            return False

        @staticmethod
        def is_black_or_white(color: DrColor) -> bool:
            return color == DrColor.Black or color == DrColor.White

        @staticmethod
        def is_format_specified(specifiedFormats: FieldDatabaseFormatAttributes, format: FieldDatabaseFormatAttributes) -> bool:
            return (specifiedFormats & format) == format

        @staticmethod
        def is_light(color: DrColor) -> bool:
            applier = FieldDatabase.FieldDatabaseTableStyleApplier
            return color.r >= applier.__light or color.g >= applier.__light or color.b >= applier.__light

        @staticmethod
        def is_row_banded(index: int, bandSize: int, odd: bool, rowsCount: int, specifiedFormats: FieldDatabaseFormatAttributes, tableFormat: FieldDatabaseTableFormat) -> bool:
            applier = FieldDatabase.FieldDatabaseTableStyleApplier
            if index == rowsCount - 1 and applier.is_format_specified(specifiedFormats, FieldDatabaseFormatAttributes.LastRow):
                if tableFormat not in (FieldDatabaseTableFormat.List6, FieldDatabaseTableFormat.List8,
                                       FieldDatabaseTableFormat.Contemporary,
                                       FieldDatabaseTableFormat.ThreeDimensionalFx2,
                                       FieldDatabaseTableFormat.ThreeDimensionalFx3):
                    return False
            # C# integer division truncates toward zero
            s = index + bandSize - 1
            q = abs(s) // abs(bandSize)
            if (s < 0) != (bandSize < 0):
                q = -q
            return mathutil.is_odd(q) == odd


FieldDatabase._static_init()
FieldDatabase.FieldDatabaseTableStyleApplier._static_init()
