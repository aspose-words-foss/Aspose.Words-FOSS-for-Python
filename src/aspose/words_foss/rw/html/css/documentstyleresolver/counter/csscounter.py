from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.intlist import IntList
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.rw.html.css.documentstyleresolver.counter.csscounterscope import CssCounterScope
else:
    IntList = _lazy_import(globals(), 'IntList', 'aspose.foundation.collections.auto.intlist', 'IntList')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    CssCounterScope = _lazy_import(globals(), 'CssCounterScope', 'aspose.words_foss.rw.html.css.documentstyleresolver.counter.csscounterscope', 'CssCounterScope')


class CssCounter:
    def __init__(self, initialNestingLevel: int) -> None:

        self.__scopes: list[CssCounterScope] = []

        # The counter might have been first encountered at a nested level. In that case, we need to fill all upper-level
        # scopes with null placeholders, so that nesting increase/decrease will work correctly.
        for _ in range(initialNestingLevel + 1):
            self.__scopes.append(None)

        # At least one topmost scope is always created. The topmost (global) scope cannot be closed but it can be replaced.

    def decrease_nesting(self) -> None:
        # If a child element has created a new scoped version of the counter via 'counter-reset', it is destroyed here.
        self.__scopes.pop()


    def get_all_values(self) -> list[int]:

        # Find out different scopes and collect values from them.
        values = IntList()
        current_scope = None
        # The stack enumerates its values from innermost to outermost.
        for scope in reversed(self.__scopes):
            # Every time the scope changes we add a new scoped value.
            if scope is not current_scope:
                if scope is not None:
                    values.add(scope.value)
                current_scope = scope

        if values.count > 0:
            # The stack enumerates its values from innermost to outermost and we need to reverse the order.
            values.reverse()
            return values.to_array()

        # The counter hasn't been initialized yet and we need to create it here.
        new_scope = self.get_or_create_innermost_scope()
        return [new_scope.value]

    def get_or_create_innermost_scope(self) -> CssCounterScope:
        scope = self.__scopes[-1]
        if scope is None:
            # Create a new scope.
            self.reset(0)
            scope = self.__scopes[-1]
        return scope

    def get_value(self) -> int:
        current_scope = self.get_or_create_innermost_scope()
        return current_scope.value

    def increase_nesting(self) -> None:

        # Here we don't introduce a new scoped version of the counter. We link the current scope to the parent's scope
        # in order to reuse it.
        self.__scopes.append(self.__scopes[-1])

    def increment(self, incrementValue: int) -> None:
        current_scope = self.get_or_create_innermost_scope()
        current_scope.increment(incrementValue)

    def reset(self, initialValue: int) -> None:

        # Remove the current counter scope in order to replace it with a new one.
        self.__scopes.pop()
        new_scope = CssCounterScope(initialValue)

        # If the current HTML element has a parent (is not the root HTML element), we need to replace the parent's scope
        # as well, because according to CSS rules, a counter scope introduced on a child element lasts until the end
        # of the parent element. For details, see http://www.w3.org/TR/CSS2/generate.html#scope
        if len(self.__scopes) > 0:
            self.__scopes.pop()
            self.__scopes.append(new_scope)

        # Replace the current counter scope.
        self.__scopes.append(new_scope)


    def to_string(self) -> str:
        current_scope = self.__scopes[-1]
        if current_scope is not None:
            return formatterpal.int_to_str(current_scope.value)
        return "0 <uninitialized>"

    def __str__(self) -> str:
        return self.to_string()