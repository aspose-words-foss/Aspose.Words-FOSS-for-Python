from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.validation.mathobjectmatrixvalidator import MathObjectMatrixValidator
    from aspose.words_foss.model.math.mathobjecttype import MathObjectType
    from aspose.words_foss.model.math.officemath import OfficeMath
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    MathObjectMatrixValidator = _lazy_import(globals(), 'MathObjectMatrixValidator', 'aspose.words_foss.model.validation.mathobjectmatrixvalidator', 'MathObjectMatrixValidator')
    MathObjectType = _lazy_import(globals(), 'MathObjectType', 'aspose.words_foss.model.math.mathobjecttype', 'MathObjectType')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')


class MathValidator:

    def __init__(self, doc: DocumentBase) -> None:
        self.__doc: DocumentBase = doc
        self.__matrix_validator_stack: list[MathObjectMatrixValidator] = []

    def visit_office_math_end(self, officeMath: OfficeMath) -> VisitorAction:
        if officeMath.math_object.math_object_type == MathObjectType.Matrix:
            # we are leaving current nested matrix, remove validator from stack.
            self.__matrix_validator_stack.pop().visit_office_math_end(officeMath)
        elif len(self.__matrix_validator_stack) != 0 and MathObjectMatrixValidator.need_to_validate_node(officeMath):
            # Finish processing rows and arguments(children of row)
            self.__matrix_validator_stack[-1].visit_office_math_end(officeMath)
        return VisitorAction.Continue

    def visit_office_math_start(self, officeMath: OfficeMath) -> VisitorAction:
        if officeMath.math_object.math_object_type == MathObjectType.Matrix:
            # found one more matrix, create a validator for it.
            self.__matrix_validator_stack.append(MathObjectMatrixValidator(True, self.__doc))
        elif len(self.__matrix_validator_stack) != 0 and MathObjectMatrixValidator.need_to_validate_node(officeMath):
            # Start processing rows and arguments(children of row)
            self.__matrix_validator_stack[-1].visit_office_math_start(officeMath)
        return VisitorAction.Continue