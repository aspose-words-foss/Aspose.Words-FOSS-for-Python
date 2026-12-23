from __future__ import annotations

from aspose.words_foss.model.tables.cell import Cell
from aspose.words_foss.model.fields.expressions.iexecutionitem import IExecutionItem
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.aggregateconstant import AggregateConstant
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.expressions.constants.constantstack import ConstantStack
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.model.fields.expressions.constants.doubleconstant import DoubleConstant
    from aspose.words_foss.model.fields.expressions.constants.errorconstant import ErrorConstant
    from aspose.words_foss.model.fields.expressions.expressionevaluator import evaluate_reference_expression
    from aspose.words_foss.model.fields.expressions.fieldcontext import FieldContext
    from aspose.words_foss.model.fields.expressions.references.icellrange import ICellRange
    from aspose.words_foss.model.nodes.manipulation.nodetextcollector import NodeTextCollector
    from aspose.words_foss.model.fields.expressions.constants.nullcellreference import NullCellReference
    from aspose.words_foss.model.fields.expressions.constants.nullconstant import NullConstant
    from aspose.words_foss.model.fields.expressions.references.onedimensioncellrange import OneDimensionCellRange
    from aspose.words_foss.model.fields.expressions.references.rectangularcellrange import RectangularCellRange
else:
    AggregateConstant = _lazy_import(globals(), 'AggregateConstant', 'aspose.words_foss.model.fields.expressions.constants.aggregateconstant', 'AggregateConstant')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    DoubleConstant = _lazy_import(globals(), 'DoubleConstant', 'aspose.words_foss.model.fields.expressions.constants.doubleconstant', 'DoubleConstant')
    ErrorConstant = _lazy_import(globals(), 'ErrorConstant', 'aspose.words_foss.model.fields.expressions.constants.errorconstant', 'ErrorConstant')
    evaluate_reference_expression = _lazy_import(globals(), 'evaluate_reference_expression', 'aspose.words_foss.model.fields.expressions.expressionevaluator', 'evaluate_reference_expression')
    NodeTextCollector = _lazy_import(globals(), 'NodeTextCollector', 'aspose.words_foss.model.nodes.manipulation.nodetextcollector', 'NodeTextCollector')
    NullCellReference = _lazy_import(globals(), 'NullCellReference', 'aspose.words_foss.model.fields.expressions.constants.nullcellreference', 'NullCellReference')
    NullConstant = _lazy_import(globals(), 'NullConstant', 'aspose.words_foss.model.fields.expressions.constants.nullconstant', 'NullConstant')
    OneDimensionCellRange = _lazy_import(globals(), 'OneDimensionCellRange', 'aspose.words_foss.model.fields.expressions.references.onedimensioncellrange', 'OneDimensionCellRange')
    RectangularCellRange = _lazy_import(globals(), 'RectangularCellRange', 'aspose.words_foss.model.fields.expressions.references.rectangularcellrange', 'RectangularCellRange')


class CellReference(IExecutionItem):
    class CellValue:
        Empty: CellReference.CellValue

        def __init__(self, value: DoubleConstant, isParsedConstant: bool) -> None:
            self.__value: DoubleConstant = value
            self.__is_parsed_constant: bool = isParsedConstant

        @property
        def is_parsed_constant(self) -> bool:
            return self.__is_parsed_constant

        @property
        def value(self) -> DoubleConstant:
            return self.__value

    class EvaluationState:
        def __init__(self) -> None:
            self.__is_parsed_constant_reached: bool = False
            self.__is_started: bool = False
            self.__previous_value_has_all_digits: bool = False
            self.__starts_with_end_non_digits: bool = False

        @property
        def is_parsed_constant_reached(self) -> bool:
            return self.__is_parsed_constant_reached

        @is_parsed_constant_reached.setter
        def is_parsed_constant_reached(self, value: bool) -> None:
            self.__is_parsed_constant_reached = value

        @property
        def is_started(self) -> bool:
            return self.__is_started

        @is_started.setter
        def is_started(self, value: bool) -> None:
            self.__is_started = value

        @property
        def previous_value_has_all_digits(self) -> bool:
            return self.__previous_value_has_all_digits

        @previous_value_has_all_digits.setter
        def previous_value_has_all_digits(self, value: bool) -> None:
            self.__previous_value_has_all_digits = value

        @property
        def starts_with_end_non_digits(self) -> bool:
            return self.__starts_with_end_non_digits

        @starts_with_end_non_digits.setter
        def starts_with_end_non_digits(self, value: bool) -> None:
            self.__starts_with_end_non_digits = value

    def __init__(self, range: ICellRange, context: FieldContext, isAggregateFunctionParameter: bool) -> None:
        self.__range: ICellRange = range
        self.__context: FieldContext = context
        self.__is_aggregate_function_parameter: bool = isAggregateFunctionParameter

    def evaluate(self, calculationStack: ConstantStack) -> Constant:
        return self.evaluate_single_cell() if self.__range.is_one_cell else self.evaluate_multiple_cells()

    def evaluate_multiple_cells(self) -> Constant:
        state = CellReference.EvaluationState()
        result = AggregateConstant()
        for cell in self.__range:
            if not self.try_evaluate_cell_in_range(cell, result, state):
                break
        return result

    def evaluate_single_cell(self) -> Constant:
        if self.__range.start.cell is not None:
            cell_value = self.get_cell_value(self.__range.start.cell, True).value
            if cell_value is not None:
                return cell_value
            return NullConstant.Instance if self.__is_aggregate_function_parameter else DoubleConstant(0.0)
        if self.__is_aggregate_function_parameter:
            return NullCellReference.Instance
        return ErrorConstant("!" + str(self.__range.start) + " Is Not In Table")

    def get_cell_value(self, cell: Cell, evaluateCellText: bool) -> CellReference.CellValue:
        if not cell.has_child_nodes:
            return CellReference.CellValue.Empty
        builder = StringBuilder()
        cell_paragraphs = cell.get_child_nodes(NodeType.Paragraph, True)
        for paragraph in cell_paragraphs:
            if not paragraph.has_child_nodes:
                continue
            paragraph_text = NodeTextCollector.get_text(paragraph.first_child, True, paragraph.last_child, True, True)
            builder.append(paragraph_text).append(' ')
        cell_text = builder.to_string()
        cell_value = DoubleConstant.try_parse(cell_text)
        if cell_value is not None:
            return CellReference.CellValue(cell_value, True)
        if evaluateCellText or self.__range.always_evaluate_cell_text:
            cell_value = evaluate_reference_expression(self.__context, cell_text)
        return CellReference.CellValue(cell_value, False)

    def try_evaluate_cell_in_range(self, cell: Cell, result: AggregateConstant, state: CellReference.EvaluationState) -> bool:
        cell_value = self.get_cell_value(cell, not state.is_parsed_constant_reached)
        state.is_parsed_constant_reached = state.is_parsed_constant_reached or cell_value.is_parsed_constant

        if cell_value.value is not None:
            if not state.is_started:
                result.values.add(cell_value.value)
                state.is_started = True
                state.starts_with_end_non_digits = cell_value.value.has_end_non_digits
                state.previous_value_has_all_digits = not state.starts_with_end_non_digits
                return True

            if cell_value.value.has_end_non_digits:
                if state.previous_value_has_all_digits:
                    return False
                result.values.add(cell_value.value)
            else:
                result.values.add(cell_value.value)
                state.previous_value_has_all_digits = True
        elif not self.__range.is_rectangular:
            if not state.is_started or state.starts_with_end_non_digits:
                result.values.add(self.__range.empty_cell_value)
            else:
                return False

        return True

    @staticmethod
    def try_parse(context: FieldContext, referenceName: str) -> IExecutionItem:
        reference = CellReference.try_parse_as_one_dimension_range(context, referenceName)
        return reference if reference is not None else CellReference.try_parse_as_rectangular_range(context, referenceName, True)

    @staticmethod
    def try_parse_as_one_dimension_range(context: FieldContext, referenceName: str) -> IExecutionItem:
        result, cell_range = OneDimensionCellRange.try_parse(context, referenceName)
        if result is not None:
            return result
        return CellReference(cell_range, context, False) if cell_range is not None else None

    @staticmethod
    def try_parse_as_rectangular_range(context: FieldContext, referenceName: str, isAggregateFunctionParameter: bool) -> IExecutionItem:
        result, cell_range = RectangularCellRange.try_parse(context, referenceName, isAggregateFunctionParameter)
        if result is not None:
            return result
        return CellReference(cell_range, context, isAggregateFunctionParameter) if cell_range is not None else None


CellReference.CellValue.Empty = CellReference.CellValue(None, False)