from aspose.words_foss.model.fields.expressions.operators.operator import Operator


class LeftParenthesisOperator(Operator):

    @property
    def is_left_parenthesis(self) -> bool:
        return True

    @property
    def order(self) -> int:
        return 9