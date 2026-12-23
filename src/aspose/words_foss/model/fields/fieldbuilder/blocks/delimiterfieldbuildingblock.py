from __future__ import annotations
from aspose.words_foss.model.fields.fieldbuilder.blocks.textfieldbuildingblock import TextFieldBuildingBlock
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fieldbuilder.blocks.ifieldbuildingblock import IFieldBuildingBlock
    from aspose.words_foss.model.text import controlchar
else:
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')


class DelimiterFieldBuildingBlock(TextFieldBuildingBlock):
    Instance: IFieldBuildingBlock

    def __init__(self) -> None:
        super().__init__(controlchar.Space)

    @classmethod
    def _static_init(cls) -> None:
        cls.Instance = cls()


DelimiterFieldBuildingBlock._static_init()