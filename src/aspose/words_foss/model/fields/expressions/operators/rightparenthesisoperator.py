from aspose.words_foss.model.fields.expressions.operators.operator import Operator


class RightParenthesisOperator(Operator):
    @property
    def is_right_parenthesis(self) -> bool:
        return True

    @property
    def order(self) -> int:
        return 8