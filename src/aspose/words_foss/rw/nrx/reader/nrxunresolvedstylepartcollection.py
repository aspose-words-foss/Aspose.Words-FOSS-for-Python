from __future__ import annotations
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.nrx.reader.inrxstyleidtoistd import INrxStyleIdToIstd
    from aspose.words_foss.model.styles import styleindex
else:
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')


class NrxUnresolvedStylePartCollection(list):
    def resolve_style_links(self, resolver: INrxStyleIdToIstd) -> None:
        for unresolved in self:
            style = unresolved.Style

            # WORDSNET-22587, WORDSNET-26219 Word seems to remove `BasedOn` style in a Normal style.
            if unresolved.BasedOn is not None and style.style_identifier != StyleIdentifier.Normal:
                style.based_on_istd = resolver.resolve_style_id_to_istd(unresolved.BasedOn, styleindex.Nil)

            if unresolved.Next is not None:
                style.next_istd = resolver.resolve_style_id_to_istd(unresolved.Next, style.istd)

            if unresolved.Link is not None:
                style.linked_istd = resolver.resolve_style_id_to_istd(unresolved.Link, styleindex.Nil)