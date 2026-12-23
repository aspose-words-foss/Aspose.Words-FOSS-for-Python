from __future__ import annotations

from typing import TYPE_CHECKING, overload

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.format.resultformat.ifieldresultformatapplier import IFieldResultFormatApplier


class FieldResultApplier:
    @overload
    def __init__(self, field: Field, /) -> None: ...
    @overload
    def __init__(self, field: Field, applyFormat: bool, /) -> None: ...
    def __init__(self, field: Field, applyFormat: bool = ..., /) -> None:
        if applyFormat is ...:
            applyFormat = True
        self.__field: Field = field
        self.__apply_format: bool = applyFormat

    def apply_result(self) -> None:
        # Obtain format applier.
        format_applier: IFieldResultFormatApplier | None = (
            self.__field.format.get_field_result_format_provider().get_format_applier()
            if self.__apply_format
            else None
        )

        # Forcibly insert field separator here.
        self.__field.ensure_separator(True)

        # Remove the old result.
        self.__field.remove_field_result()

        # Apply the new result.
        self.apply_result_core()

        # Apply result format.
        if format_applier is not None:
            format_applier.apply_format(self.__field.get_field_result_range())

    def apply_result_core(self) -> None:
        raise NotImplementedError

    @property
    def field(self) -> Field:
        return self.__field