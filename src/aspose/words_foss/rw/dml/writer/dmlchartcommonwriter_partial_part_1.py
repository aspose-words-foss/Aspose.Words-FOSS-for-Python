from __future__ import annotations
import math
from typing import overload

from aspose.words_foss.model.nrx.docxnamespace import DocxNamespace
from aspose.words_foss.model.nrx.docxnamespaces import DocxNamespaces

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdata import DmlChartData
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatasource import DmlChartDataSource
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartformula import DmlChartFormula
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartprotection import DmlChartProtection
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttx import DmlChartTx
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxpr import DmlChartTxPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxtype import DmlChartTxType
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvalue import DmlChartValue
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluecollection import DmlChartValueCollection
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvalueref import DmlChartValueRef
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype import DmlChartValueType
    from dotnet.exceptions import ArgumentException
    from aspose.words_foss.model.drawing.charts.core.simpletypes.formuladirection import FormulaDirection
    from aspose.words_foss.rw.dml.writer.idmlshapewritercontext import IDmlShapeWriterContext
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
    from aspose.words_foss.rw.dml import dmlchartsenum
    from aspose.words_foss.rw.dml.writer import dmlextensionlistwriter
    from aspose.words_foss.rw.dml.writer import dmltextshapewriter
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    DmlChartTxType = _lazy_import(globals(), 'DmlChartTxType', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxtype', 'DmlChartTxType')
    DmlChartValueType = _lazy_import(globals(), 'DmlChartValueType', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype', 'DmlChartValueType')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    FormulaDirection = _lazy_import(globals(), 'FormulaDirection', 'aspose.words_foss.model.drawing.charts.core.simpletypes.formuladirection', 'FormulaDirection')
    dmlchartsenum = _lazy_import(globals(), 'dmlchartsenum', 'aspose.words_foss.rw.dml', 'dmlchartsenum')
    dmlextensionlistwriter = _lazy_import(globals(), 'dmlextensionlistwriter', 'aspose.words_foss.rw.dml.writer', 'dmlextensionlistwriter')
    dmltextshapewriter = _lazy_import(globals(), 'dmltextshapewriter', 'aspose.words_foss.rw.dml.writer', 'dmltextshapewriter')


def get_value_collection_tag_name(values: DmlChartValueCollection, isCache: bool, isChartEx: bool) -> str:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter

    value_type = values.value_type
    if value_type == DmlChartValueType.String:
        return dmlchartcommonwriter.get_tag_name("strCache" if isCache else "strLit", isChartEx)
    if value_type == DmlChartValueType.Numeric:
        return dmlchartcommonwriter.get_tag_name("numCache" if isCache else "numLit", isChartEx)
    if value_type == DmlChartValueType.MultiLvlString:
        # There is a special namespace for the multiLvlStrLit element in pre-Word 2016 charts.
        if not isCache and not isChartEx:
            return "c16ac:multiLvlStrLit"
        return dmlchartcommonwriter.get_tag_name("multiLvlStrCache", isChartEx)
    raise ArgumentException("Unexpected Dml Chart Value Type")


def get_value_ref_tag_name(refType: DmlChartValueType, isChartEx: bool) -> str:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter

    if refType == DmlChartValueType.String:
        return dmlchartcommonwriter.get_tag_name("strRef", isChartEx)
    if refType == DmlChartValueType.Numeric:
        return dmlchartcommonwriter.get_tag_name("numRef", isChartEx)
    if refType == DmlChartValueType.MultiLvlString:
        return dmlchartcommonwriter.get_tag_name("strDim" if isChartEx else "multiLvlStrRef", isChartEx)
    if refType == DmlChartValueType.MultiLvlNumeric:
        if isChartEx:
            return dmlchartcommonwriter.get_tag_name("numDim", isChartEx)
        raise ArgumentException("Unexpected Dml Chart Value Reference Type")
    raise ArgumentException("Unexpected Dml Chart Value Reference Type")


def write_chart_value_levels(values: DmlChartValueCollection, builder: NrxXmlBuilder, isChartEx: bool) -> None:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter

    levels = 0
    if isChartEx:
        levels = len(values.level_properties)
    else:
        for index in range(values.value_count):
            value = values[index]
            levels = max(len(value.levels), levels)

    for i in range(levels):
        builder.start_element(dmlchartcommonwriter.get_tag_name("lvl", isChartEx))
        if isChartEx:
            properties = values.level_properties[i]
            if properties is not None:
                builder.write_attribute("ptCount", properties.value_count)
                builder.write_attribute("formatCode", properties.format_code)
                builder.write_attribute("name", properties.name)

        # Let's write sorted by index.
        for j in range(values.last_non_empty_value_index + 1):
            value = values[j]
            if value is None:
                continue

            # WORDSNET-11644 Levels can have a different number of <c:pt> elements.
            if len(value.levels) > i and value.levels[i] is not None:
                builder.start_element(dmlchartcommonwriter.get_tag_name("pt", isChartEx))
                builder.write_attribute("idx", value.index)
                if isChartEx:
                    builder.write_string(
                        value.levels[i]
                        if values.value_type == DmlChartValueType.MultiLvlString
                        else formatterpal.double_to_str(value.levels[i]))
                else:
                    builder.write_element(dmlchartcommonwriter.get_tag_name("v", isChartEx), value.levels[i])
                builder.end_element(dmlchartcommonwriter.get_tag_name("pt", isChartEx))

        builder.end_element(dmlchartcommonwriter.get_tag_name("lvl", isChartEx))


def write_chart_value_point(val: DmlChartValue, builder: NrxXmlBuilder, isChartEx: bool) -> None:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter

    if val.value_type == DmlChartValueType.None_:
        return

    builder.start_element(dmlchartcommonwriter.get_tag_name("pt", isChartEx))
    builder.write_attribute("idx", val.index)

    if val.value_type == DmlChartValueType.String:
        builder.write_element(dmlchartcommonwriter.get_tag_name("v", isChartEx), val.string_value)

    if val.value_type == DmlChartValueType.Numeric:
        if stringutil.has_chars(val.source_format_code):
            builder.write_attribute("formatCode", val.source_format_code)
        # NaN value must be written as #N/A. See TestJira8965.
        builder.write_element(
            dmlchartcommonwriter.get_tag_name("v", isChartEx),
            "#N/A" if math.isnan(val.value) else formatterpal.double_to_str_roundtrip(val.value))

    builder.end_element(dmlchartcommonwriter.get_tag_name("pt", isChartEx))


def write_data(data: DmlChartData, writer: IDmlShapeWriterContext, isChartEx: bool) -> None:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter

    builder = writer.builder

    builder.start_element(dmlchartcommonwriter.get_tag_name("data", isChartEx))
    builder.write_attribute("id", data.id)

    for data_source in data.data_sources:
        write_value_ref(data_source.value_ref, writer, True)

    dmlextensionlistwriter.write(
        dmlchartcommonwriter.get_tag_prefix(isChartEx), data.extensions, writer)

    builder.end_element(dmlchartcommonwriter.get_tag_name("data", isChartEx))


def write_data_source(tagName: str, dataSource: DmlChartDataSource, writer: IDmlShapeWriterContext, isChartEx: bool) -> None:
    values = dataSource.values
    if values is None:
        return

    builder = writer.builder

    builder.start_element(tagName)

    if not dataSource.value_ref.is_literal_data:
        # Writes data as xxxRef/xxxCache elements.
        write_value_ref(dataSource.value_ref, writer, isChartEx)
    else:
        # This code is intended to write xxxLit element, not xxxCache. Otherwise wrong markup is written.
        if (not isChartEx) and (values.value_type == DmlChartValueType.MultiLvlString):
            # Need to write AlternateContent element.
            builder.start_element("mc:AlternateContent")
            builder.write_attribute(
                "xmlns:mc",
                DocxNamespaces.get_namespace(DocxNamespace.MarkupCompatibility, False))

            builder.start_element("mc:Choice")
            builder.write_attribute("Requires", "c16ac")
            builder.write_attribute(
                "xmlns:c16ac",
                DocxNamespaces.get_namespace(DocxNamespace.Chart16Ac, False))
            write_value_collection(values, writer, False, False)
            builder.end_element("mc:Choice")

            builder.start_element("mc:Fallback")
            fallback_values = dataSource.get_or_generate_fallback_values()
            write_value_collection(fallback_values, writer, False, False)
            builder.end_element("mc:Fallback")

            builder.end_element("mc:AlternateContent")
        else:
            write_value_collection(values, writer, False, isChartEx)

    builder.end_element(tagName)


def write_formula(elementName: str, formula: DmlChartFormula, builder: NrxXmlBuilder) -> None:
    if (formula is None) or (not stringutil.has_chars(formula.value)):
        return

    builder.start_element(elementName)

    if formula.direction != FormulaDirection.Column:
        builder.write_attribute("dir", dmlchartsenum.formula_direction_to_dml(formula.direction))
    builder.write_string(formula.value)

    builder.end_element()


def write_protection(protection: DmlChartProtection, builder: NrxXmlBuilder, isChartEx: bool) -> None:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter

    if (protection is None) or (not protection.has_protection):
        return

    builder.start_element(dmlchartcommonwriter.get_tag_name("protection", isChartEx))
    write_wrapped_boolean_if_true(
        dmlchartcommonwriter.get_tag_name("chartObject", isChartEx), protection.chart_object, builder)
    write_wrapped_boolean_if_true(
        dmlchartcommonwriter.get_tag_name("data", isChartEx), protection.data, builder)
    write_wrapped_boolean_if_true(
        dmlchartcommonwriter.get_tag_name("formatting", isChartEx), protection.formatting, builder)
    write_wrapped_boolean_if_true(
        dmlchartcommonwriter.get_tag_name("selection", isChartEx), protection.selection, builder)
    write_wrapped_boolean_if_true(
        dmlchartcommonwriter.get_tag_name("userInterface", isChartEx), protection.user_interface, builder)
    builder.end_element(dmlchartcommonwriter.get_tag_name("protection", isChartEx))


def write_rich(tx: DmlChartTx, writer: IDmlShapeWriterContext, isChartEx: bool) -> None:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter

    builder = writer.builder

    builder.start_element(dmlchartcommonwriter.get_tag_name("rich", isChartEx))

    dmltextshapewriter.write_dml_text_shape_body_pr("a:bodyPr", tx.rich_text.properties, writer)
    # According to the specs lstStyle element is not supported within chart, write it as empty tag.
    builder.write_empty_element("a:lstStyle")
    for paragraph in tx.rich_text.paragraphs:
        dmltextshapewriter.write_paragraph(paragraph, writer)

    builder.end_element(dmlchartcommonwriter.get_tag_name("rich", isChartEx))


def write_text_properties(txPr: DmlChartTxPr, writer: IDmlShapeWriterContext, isChartEx: bool) -> None:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter

    if (txPr is None) or txPr.is_empty:
        return

    builder = writer.builder

    builder.start_element(dmlchartcommonwriter.get_tag_name("txPr", isChartEx))

    dmltextshapewriter.write_dml_text_shape_body_pr("a:bodyPr", txPr.body_pr, writer)
    # According to the specs lstStyle element is not supported within chart, write it as empty tag.
    builder.write_empty_element("a:lstStyle")
    dmltextshapewriter.write_paragraph(txPr.first_paragraph, writer)

    builder.end_element(dmlchartcommonwriter.get_tag_name("txPr", isChartEx))


def write_tx(tx: DmlChartTx, writer: IDmlShapeWriterContext, isChartEx: bool) -> None:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter

    if tx is None:
        return

    if (tx.tx_type == DmlChartTxType.ChartText) and (len(tx.rich_text.paragraphs) == 0):
        return

    builder = writer.builder

    builder.start_element(dmlchartcommonwriter.get_tag_name("tx", isChartEx))

    if tx.str_ref is None:
        if tx.tx_type == DmlChartTxType.ChartText:
            write_rich(tx, writer, isChartEx)
        else:
            if isChartEx:
                write_tx_data(tx, writer)
            else:
                # "c:v" is required so write even if SourcePlainText is empty.
                builder.write_element(
                    dmlchartcommonwriter.get_tag_name("v", isChartEx), tx.source_plain_text)
    else:
        write_value_ref(tx.str_ref, writer, False)

    dmlextensionlistwriter.write(
        dmlchartcommonwriter.get_tag_prefix(isChartEx), tx.extensions, writer)

    builder.end_element(dmlchartcommonwriter.get_tag_name("tx", isChartEx))


def write_tx_data(tx: DmlChartTx, writer: IDmlShapeWriterContext) -> None:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter

    builder = writer.builder

    builder.start_element(dmlchartcommonwriter.get_tag_name("txData", True))

    if tx.formula is not None:
        write_formula(dmlchartcommonwriter.get_tag_name("f", True), tx.formula, builder)

    if tx.plain_text is not None:
        builder.start_element(dmlchartcommonwriter.get_tag_name("v", True))
        builder.write_string(tx.plain_text)
        builder.end_element(dmlchartcommonwriter.get_tag_name("v", True))

    builder.end_element(dmlchartcommonwriter.get_tag_name("txData", True))


@overload
def write_value_collection(tagName: str, values: DmlChartValueCollection, writer: IDmlShapeWriterContext, isChartEx: bool, /) -> None: ...
@overload
def write_value_collection(values: DmlChartValueCollection, writer: IDmlShapeWriterContext, isCache: bool, isChartEx: bool, /) -> None: ...
def write_value_collection(tagName: str | DmlChartValueCollection, values: DmlChartValueCollection | IDmlShapeWriterContext, writer: IDmlShapeWriterContext | bool, isChartEx: bool, /) -> None:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter

    if isinstance(tagName, str):
        tag_name = tagName
        collection = values
        shape_writer = writer
    else:
        collection = tagName
        shape_writer = values
        tag_name = get_value_collection_tag_name(collection, writer, isChartEx)

    if (collection is None) or (collection.value_count <= 0) or (collection.value_type == DmlChartValueType.None_):
        return

    builder = shape_writer.builder

    builder.start_element(tag_name)

    if (collection.value_type == DmlChartValueType.Numeric) and stringutil.has_chars(collection.format_code):
        builder.write_element(
            dmlchartcommonwriter.get_tag_name("formatCode", isChartEx), collection.format_code)

    builder.write_element_with_attributes(
        dmlchartcommonwriter.get_tag_name("ptCount", isChartEx), "val", collection.value_count)

    if collection.value_type == DmlChartValueType.MultiLvlString:
        write_chart_value_levels(collection, builder, False)
    else:
        # Let's order by value index.
        for i in range(collection.value_count):
            value = collection[i]
            if value is not None:
                write_chart_value_point(value, builder, isChartEx)

    dmlextensionlistwriter.write(
        dmlchartcommonwriter.get_tag_prefix(isChartEx), collection.extensions, shape_writer)

    builder.end_element(tag_name)


def write_value_ref(valueRef: DmlChartValueRef, writer: IDmlShapeWriterContext, isChartEx: bool) -> None:
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter

    builder = writer.builder

    tag_name = get_value_ref_tag_name(valueRef.values.value_type, isChartEx)

    builder.start_element(tag_name)
    if isChartEx:
        builder.write_attribute(
            "type", dmlchartsenum.dimension_type_to_dml(valueRef.dimension_type))

        write_formula(dmlchartcommonwriter.get_tag_name("f", isChartEx), valueRef.formula, builder)
        write_formula(dmlchartcommonwriter.get_tag_name("nf", isChartEx), valueRef.name_formula, builder)

        write_chart_value_levels(valueRef.values, builder, isChartEx)
    else:
        builder.write_element(
            dmlchartcommonwriter.get_tag_name("f", isChartEx), valueRef.formula.value)
        write_value_collection(valueRef.values, writer, True, isChartEx)
        dmlextensionlistwriter.write(
            dmlchartcommonwriter.get_tag_prefix(isChartEx), valueRef.extensions, writer)

    builder.end_element(tag_name)


def write_wrapped_boolean_if_true(tagName: str, value: bool, builder: NrxXmlBuilder) -> None:
    if value:
        builder.write_element_with_attributes(tagName, "val", value)