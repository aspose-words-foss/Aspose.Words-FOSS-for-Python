from __future__ import annotations
from typing import overload

from aspose.words_foss.model.document.idocumentfragmentwriter import IDocumentFragmentWriter
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.saving.txtsaveoptions import TxtSaveOptions
    from aspose.words_foss.rw.txt.writer.txtwriter import TxtWriter
else:
    TxtSaveOptions = _lazy_import(globals(), 'TxtSaveOptions', 'aspose.words_foss.model.saving.txtsaveoptions', 'TxtSaveOptions')
    TxtWriter = _lazy_import(globals(), 'TxtWriter', 'aspose.words_foss.rw.txt.writer.txtwriter', 'TxtWriter')


class TxtDocumentFragmentWriter(IDocumentFragmentWriter):
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, saveOptions: TxtSaveOptions, /) -> None: ...
    def __init__(self, saveOptions: TxtSaveOptions = ..., /) -> None:
        if saveOptions is ...:
            self.__save_options: TxtSaveOptions = TxtSaveOptions()
        else:
            self.__save_options = saveOptions

    def save_to_string(self, node: Node) -> str:
        writer = TxtWriter()
        return writer.save_to_string(node, self.__save_options)