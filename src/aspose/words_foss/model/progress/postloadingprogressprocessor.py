from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.progress.incrementalloadingprogressprocessor import IncrementalLoadingProgressProcessor
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.progress.loadingstagetype import LoadingStageType
else:
    LoadingStageType = _lazy_import(globals(), 'LoadingStageType', 'aspose.words_foss.model.progress.loadingstagetype', 'LoadingStageType')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.loading.loadoptions import LoadOptions


class PostLoadingProgressProcessor(IncrementalLoadingProgressProcessor):
    def __init__(self, docBase: DocumentBase, loadOptions: LoadOptions) -> None:
        super().__init__(docBase, loadOptions.progress_callback, LoadingStageType.Processing, 0)
        if self.has_callback and self.is_progress_supported():
            self._overall_count = self._doc.get_child_nodes(NodeType.Paragraph, True).count