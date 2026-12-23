from __future__ import annotations
from typing import overload

from aspose.words_foss.model.nodes.navigation.inodemodifier import INodeModifier
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.importing.importformatmode import ImportFormatMode
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
    from aspose.words_foss.model.importing.importcontext import ImportContext
    from aspose.foundation.collections.bidirectionalmaps.inttointbidirectionalmap import IntToIntBidirectionalMap
else:
    ImportFormatMode = _lazy_import(globals(), 'ImportFormatMode', 'aspose.words_foss.model.importing.importformatmode', 'ImportFormatMode')
    ImportContext = _lazy_import(globals(), 'ImportContext', 'aspose.words_foss.model.importing.importcontext', 'ImportContext')


class ExternalDocumentModifier(INodeModifier):
    @overload
    def __init__(self, sourceDocument: DocumentBase, destinationDocument: DocumentBase, importedIstds: IntToIntBidirectionalMap, /) -> None: ...

    @overload
    def __init__(self, sourceDocument: DocumentBase, destinationDocument: DocumentBase, importFormatMode: ImportFormatMode, /) -> None: ...

    @overload
    def __init__(self, sourceDocument: DocumentBase, destinationDocument: DocumentBase, importFormatMode: ImportFormatMode, importedIstds: IntToIntBidirectionalMap, /) -> None: ...

    def __init__(self, sourceDocument: DocumentBase, destinationDocument: DocumentBase, importedIstds: IntToIntBidirectionalMap | ImportFormatMode, importedIstds_4: IntToIntBidirectionalMap = ..., /) -> None:
        if importedIstds_4 is ...:
            if isinstance(importedIstds, ImportFormatMode):
                import_format_mode = importedIstds
                imported_istds = None
            else:
                import_format_mode = ImportFormatMode.UseDestinationStyles
                imported_istds = importedIstds
        else:
            import_format_mode = importedIstds
            imported_istds = importedIstds_4
        from aspose.words_foss.model.importing.nodeimporter import NodeImporter
        context = ImportContext(sourceDocument, destinationDocument, import_format_mode, None, imported_istds)
        self.__node_importer: 'NodeImporter' = NodeImporter(sourceDocument, destinationDocument, context)

    def modify(self, referenceNode: Node, nodeToModify: Node, modifyChildren: bool, cloningListener: INodeCloningListener) -> Node:
        return self.__node_importer.import_node(nodeToModify, modifyChildren, cloningListener)