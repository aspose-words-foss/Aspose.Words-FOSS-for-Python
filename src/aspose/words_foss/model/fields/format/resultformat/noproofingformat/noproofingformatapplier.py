from __future__ import annotations
from aspose.words_foss.model.fields.format.resultformat.ifieldresultformatapplier import IFieldResultFormatApplier
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text.inline import Inline
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
else:
    Inline = _lazy_import(globals(), 'Inline', 'aspose.words_foss.model.text.inline', 'Inline')


class NoProofingFormatApplier(IFieldResultFormatApplier):
    def __init__(self) -> None:
        super().__init__()

    def apply_format(self, result: NodeRange) -> None:
        for node in result:
            inline = node if isinstance(node, Inline) else None
            if inline is None:
                continue
            inline.font.no_proofing = True


NoProofingFormatApplier.Instance = NoProofingFormatApplier()