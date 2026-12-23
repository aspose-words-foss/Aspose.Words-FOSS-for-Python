from typing import TYPE_CHECKING

from aspose.words_foss.model.fields.ifieldreplacelistener import IFieldReplaceListener

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.field import Field


class UnlinkFieldReplaceListener(IFieldReplaceListener):
    def __init__(self, field: "Field") -> None:
        self.__field: "Field" = field

    def before_replace_with_result(self) -> None:
        self.__field.before_unlink()