from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.bookmarks.bookmark import Bookmark


class FieldIndexValidateResult:
    @overload
    def __init__(self, errorMessage: str, fieldCode: "FieldCodeIndex", bookmark: Bookmark, /) -> None: ...
    @overload
    def __init__(self) -> None: ...
    def __init__(self, errorMessage: str = ..., fieldCode: "FieldCodeIndex" = ..., bookmark: Bookmark = ..., /) -> None:
        if errorMessage is ... and fieldCode is ... and bookmark is ...:
            # default(FieldIndexValidateResult): every field is zero
            from aspose.words_foss.model.fields.fieldcode.fieldcodeindex import FieldCodeIndex

            errorMessage = None
            fieldCode = FieldCodeIndex(0)
            bookmark = None
        self.__error_message = errorMessage
        self.__field_code = fieldCode
        self.__bookmark = bookmark

    @property
    def bookmark(self) -> Bookmark:
        return self.__bookmark

    @property
    def error_message(self) -> str:
        return self.__error_message

    @property
    def field_code(self) -> "FieldCodeIndex":
        return self.__field_code

    @property
    def is_error(self) -> bool:
        return self.__error_message is not None

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, FieldIndexValidateResult):
            return NotImplemented
        return (
            self.__error_message == other.__error_message
            and self.__field_code == other.__field_code
            and self.__bookmark == other.__bookmark
        )

    def __hash__(self) -> int:
        return hash((self.__error_message, self.__field_code))