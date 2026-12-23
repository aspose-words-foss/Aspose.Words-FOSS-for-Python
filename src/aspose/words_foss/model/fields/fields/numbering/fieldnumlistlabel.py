from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.lists.listnumberstate import ListNumberState
    from aspose.words_foss.model.text.runpr import RunPr
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')


class FieldNumListLabel:
    @overload
    def __init__(self, text: str, runPrOverrides: RunPr, /) -> None: ...
    @overload
    def __init__(self, text: str, runPrOverrides: RunPr, state: ListNumberState, /) -> None: ...
    def __init__(self, text: str, runPrOverrides: RunPr, state: ListNumberState = ..., /) -> None:
        self.__text = text
        self.__run_pr_overrides = runPrOverrides
        if state is Ellipsis:
            self.__state = None
        else:
            self.__state = state.snapshot()

    @property
    def has_run_pr_overrides(self) -> bool:
        return self.__run_pr_overrides is not None

    @property
    def has_text(self) -> bool:
        return stringutil.has_chars(self.__text)

    @property
    def run_pr_overrides(self) -> RunPr:
        return self.__run_pr_overrides

    @property
    def state(self) -> ListNumberState:
        return self.__state

    @property
    def text(self) -> str:
        return self.__text