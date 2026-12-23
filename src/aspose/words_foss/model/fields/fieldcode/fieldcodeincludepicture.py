from __future__ import annotations

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.nodes.fieldbundle import FieldBundle
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.fields.fields.linksandreferences.ifieldincludepicturecode import IFieldIncludePictureCode


class FieldCodeIncludePicture:
    def __init__(self) -> None:
        self.__source_full_name: str = ""
        self.__is_link_only: bool = False

    @property
    def is_link_only(self) -> bool:
        return self.__is_link_only

    @is_link_only.setter
    def is_link_only(self, value: bool) -> None:
        self.__is_link_only = value

    @staticmethod
    def parse(fieldBundle: FieldBundle) -> FieldCodeIncludePicture:

        field: IFieldIncludePictureCode = fieldBundle.get_field()
        result = FieldCodeIncludePicture()

        result.source_full_name = field.source_full_name
        result.is_link_only = field.is_linked

        return result

    @property
    def source_full_name(self) -> str:
        return self.__source_full_name

    @source_full_name.setter
    def source_full_name(self, value: str) -> None:
        self.__source_full_name = "" if value is None else value