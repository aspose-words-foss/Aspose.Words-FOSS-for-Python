from __future__ import annotations
from aspose.words_foss.model.formatting.iexpandedattrsaver import IExpandedAttrSaver
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.settings import docpr
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.formatting.attrcollection import AttrCollection
    from aspose.words_foss.model.text.parapr import ParaPr
else:
    docpr = _lazy_import(globals(), 'docpr', 'aspose.words_foss.model.settings', 'docpr')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')


class ImportParaPrSaver(IExpandedAttrSaver):
    def __init__(self, srcPr: ParaPr, dstPr: ParaPr) -> None:
        super().__init__()
        self.__src_pr: ParaPr = srcPr
        self.__dst_pr: ParaPr = dstPr

    def save(self, dstAttrs: AttrCollection, key: int, value: object) -> None:
        if dstAttrs.contains_key(key):
            return

        # Mimic MSW and use left indent equal to default tab stop when source
        # properties does not contain appropriate attribute and value
        # cannot be inherited from destination definition properties.
        # It is operation with boxing, however it does not happened often.
        if key == paraattr.LeftIndent and not self.__src_pr.contains_key(key):
            if int(self.__dst_pr.fetch_attr(paraattr.LeftIndent)) == docpr.DocPr.DefaultTabStopDefault:
                dstAttrs.remove(key)
                return

            value = docpr.DocPr.DefaultTabStopDefault

        dstAttrs[key] = value