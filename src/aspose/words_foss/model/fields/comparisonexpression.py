from aspose.words_foss import _public_api as _api  # integrate_port public_api
class ComparisonExpression:
    def __init__(self, leftExpression: str, comparisonOperator: str, rightExpression: str) -> None:
        self.__left_expression = leftExpression
        self.__comparison_operator = comparisonOperator
        self.__right_expression = rightExpression

    @property
    def comparison_operator(self) -> str:
        return self.__comparison_operator

    @property
    def left_expression(self) -> str:
        return self.__left_expression

    @property
    def right_expression(self) -> str:
        return self.__right_expression


from inspect import getattr_static as _static

ComparisonExpression.__init__ = _api.keywords(_static(ComparisonExpression, '__init__'), False, [['leftExpression', 'comparisonOperator', 'rightExpression']])
