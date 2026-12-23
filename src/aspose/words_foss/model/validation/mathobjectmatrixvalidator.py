from __future__ import annotations

from enum import IntEnum
from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.objtointdictionary import ObjToIntDictionary
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.math.mathobjectargumentbase import MathObjectArgumentBase
    from aspose.words_foss.model.math.mathobjecttype import MathObjectType
    from aspose.words_foss.model.math.officemath import OfficeMath
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    ObjToIntDictionary = _lazy_import(globals(), 'ObjToIntDictionary', 'aspose.foundation.collections.auto.objtointdictionary', 'ObjToIntDictionary')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    MathObjectArgumentBase = _lazy_import(globals(), 'MathObjectArgumentBase', 'aspose.words_foss.model.math.mathobjectargumentbase', 'MathObjectArgumentBase')
    MathObjectType = _lazy_import(globals(), 'MathObjectType', 'aspose.words_foss.model.math.mathobjecttype', 'MathObjectType')
    OfficeMath = _lazy_import(globals(), 'OfficeMath', 'aspose.words_foss.model.math.officemath', 'OfficeMath')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbase import DocumentBase


class MathObjectMatrixValidator:
    class ValidatorStatus(IntEnum):
        InsideMatrix = 0
        InsideRow = 1
        InsideCell = 2

        @classmethod
        def _missing_(cls, value):
            if not isinstance(value, int):
                return None
            member = int.__new__(cls, value)
            member._name_ = str(value)
            member._value_ = value
            return member

    def __init__(self, reconstructMissingArguments: bool, doc: DocumentBase) -> None:
        self.__status: MathObjectMatrixValidator.ValidatorStatus = (
            MathObjectMatrixValidator.ValidatorStatus.InsideMatrix
        )
        self.__column_count: int = 0
        self.__argument_counter: int = 0
        self.__max_columns: int = 0
        self.__reconstruct_missing_arguments: bool = reconstructMissingArguments
        self.__matrix_rows_cache: ObjToIntDictionary[OfficeMath] = (
            ObjToIntDictionary() if reconstructMissingArguments else None
        )
        self.__doc: DocumentBase = doc

    def create_missing_elements(self) -> None:
        enumerator = self.__matrix_rows_cache.get_enumerator()
        while enumerator.move_next():
            office_math = enumerator.current_key
            columns_to_add = self.__max_columns - enumerator.current_value

            for _ in range(columns_to_add):

                # mimic MS Word behavior, which prepends empty arguments in case if matrix has rows with fewer els than needed.
                office_math.prepend_child(
                    OfficeMath(self.__doc, MathObjectArgumentBase(MathObjectType.Argument))
                )

    @staticmethod
    def need_to_validate_node(officeMath: OfficeMath) -> bool:
        object_type = officeMath.math_object.math_object_type
        return (object_type == MathObjectType.MatrixRow) or (object_type == MathObjectType.Argument)

    def visit_office_math_end(self, officeMath: OfficeMath) -> VisitorAction:
        validator_status = MathObjectMatrixValidator.ValidatorStatus
        status = self.__status

        if status == validator_status.InsideMatrix:
            # processed all rows, leaving cur nested matrix.
            if officeMath.math_object.math_object_type == MathObjectType.Matrix:
                # now when we know number of columns per se, pass it to ColumnPrCollection for validation.
                officeMath.math_object.column_pr_collection.validate_collection(self.__max_columns)

                if self.__reconstruct_missing_arguments:
                    self.create_missing_elements()

        elif status == validator_status.InsideRow:
            if officeMath.math_object.math_object_type == MathObjectType.MatrixRow:
                self.__status = validator_status.InsideMatrix
                if self.__max_columns < self.__column_count:
                    self.__max_columns = self.__column_count

                if self.__reconstruct_missing_arguments:
                    self.__matrix_rows_cache.add(officeMath, self.__column_count)

        elif status == validator_status.InsideCell:
            if officeMath.math_object.math_object_type == MathObjectType.Argument:
                # we've returned from nested level of one more argument.
                self.__argument_counter -= 1

                # means we have come to the original argument, denoting the cur cell.
                if self.__argument_counter == 0:
                    self.__status = validator_status.InsideRow

        else:
            raise InvalidOperationException("Please report exception")

        return VisitorAction.Continue

    def visit_office_math_start(self, officeMath: OfficeMath) -> VisitorAction:
        validator_status = MathObjectMatrixValidator.ValidatorStatus
        status = self.__status

        if status == validator_status.InsideMatrix:
            if officeMath.math_object.math_object_type == MathObjectType.MatrixRow:
                self.__status = validator_status.InsideRow
                self.__column_count = 0

        elif status == validator_status.InsideRow:
            if officeMath.math_object.math_object_type == MathObjectType.Argument:
                self.__column_count += 1
                # first argument belongs to matrix cell itself.
                self.__argument_counter = 1
                self.__status = validator_status.InsideCell

        elif status == validator_status.InsideCell:
            if officeMath.math_object.math_object_type == MathObjectType.Argument:
                # while parsing throught the cell content, we've found one more nested argument
                self.__argument_counter += 1

        else:
            raise InvalidOperationException("Please report exception")

        return VisitorAction.Continue
