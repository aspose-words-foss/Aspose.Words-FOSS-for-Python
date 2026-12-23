from __future__ import annotations

from aspose.words_foss.model.fields.format.resultformat.ifieldresultformatprovider import IFieldResultFormatProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.format.resultformat.ifieldresultformatapplier import IFieldResultFormatApplier
    from aspose.words_foss.model.text.inline import Inline
    from aspose.words_foss.model.fields.format.resultformat.noproofingformat.noproofingformatapplier import NoProofingFormatApplier
else:
    NoProofingFormatApplier = _lazy_import(globals(), 'NoProofingFormatApplier', 'aspose.words_foss.model.fields.format.resultformat.noproofingformat.noproofingformatapplier', 'NoProofingFormatApplier')


class NoProofingFormatProvider(IFieldResultFormatProvider):
    Instance: NoProofingFormatProvider

    def __init__(self) -> None:
        pass

    def get_format_applier(self) -> IFieldResultFormatApplier:
        return NoProofingFormatApplier.Instance

    def get_source_node(self) -> Inline:
        return None


NoProofingFormatProvider.Instance = NoProofingFormatProvider()