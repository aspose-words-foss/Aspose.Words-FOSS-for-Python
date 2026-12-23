from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.document.loadformat import LoadFormat
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.formatting.paraprexpandflags import ParaPrExpandFlags
    from aspose.words_foss.model.document.revisionsview import RevisionsView
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    ParaPrExpandFlags = _lazy_import(globals(), 'ParaPrExpandFlags', 'aspose.words_foss.model.formatting.paraprexpandflags', 'ParaPrExpandFlags')

if TYPE_CHECKING:
    from aspose.words_foss.model.text.parapr import ParaPr


class ParaPr_partial_part_2:
    def accept_format_revision(self) -> None:
        if self.has_list_revision:
            # WORDSNET-14997 It seems that Word removes left indent when accepts list revision.
            # I believe that actually Word removes all list related attributes
            # (LeftIndent, FirstLineIndent and TabStop) but lets limit solution for a while.
            self.remove(paraattr.LeftIndent)
            # WORDSNET-19608 Word removes "hanging" attribute when numbering changed within revision.
            self.remove(paraattr.FirstLineIndent)

        from aspose.words_foss.model.text.parapr import ParaPr
        self.accept_format_revision_core(paraattr.Istd, ParaPr._ParaPr__revision_preserved_attributes)

    def clear_para_attrs(self) -> None:
        self.clear()

    @property
    def default_capacity(self) -> int:
        # WORDSNET-21593 Reduce default capacity to optimize memory consumption.
        return 2

    def fetch_inherited_para_attr(self, key: int) -> object:
        return self.fetch_inherited_attr(key)

    def fetch_para_attr(self, key: int) -> object:
        value = self.get_direct_attr(key)
        return value if value is not None else self.fetch_inherited_para_attr(key)

    @overload
    def get_direct_para_attr(self, key: int, /) -> object: ...

    @overload
    def get_direct_para_attr(self, key: int, revisionsView: RevisionsView, /) -> object: ...

    def get_direct_para_attr(self, key: int, revisionsView: RevisionsView = ..., /) -> object:
        if revisionsView is ...:
            return self.get_direct_attr(key)
        return self.get_direct_attr(key, revisionsView)

    def get_source_para_pr(self, flags: ParaPrExpandFlags) -> ParaPr:
        source_pr = self
        if self.format_revision is not None:
            if (flags & ParaPrExpandFlags.Revised) != 0:
                source_pr = attrcollectionextension.clone(self)
                source_pr.accept_format_revision()
            elif (flags & ParaPrExpandFlags.AfterChanges) != 0:
                source_pr = self.format_revision.rev_pr
        return source_pr

    @property
    def has_istd_revision(self) -> bool:
        if self.format_revision is None:
            return False

        own_istd = int(self.fetch_attr(paraattr.Istd))
        final_istd = int(self.format_revision.rev_pr.fetch_attr(paraattr.Istd))
        return own_istd != final_istd

    @property
    def has_list_revision(self) -> bool:
        if self.format_revision is None:
            return False

        # Get final list.
        val = self.format_revision.rev_pr[paraattr.ListId]
        if val is None:
            return False

        list_id_final = int(val)

        # Get original list.
        val = self[paraattr.ListId]
        list_id_original = int(val) if val is not None else 0

        return list_id_original != list_id_final

    @staticmethod
    def is_no_list_attr(key: int) -> bool:
        return (
            (key == paraattr.LeftIndent)
            or (key == paraattr.FirstLineIndent)
            or (key == paraattr.LeftIndentUnits)
            or (key == paraattr.FirstLineIndentUnits)
        )

    @staticmethod
    def is_valid_indent(indent: int, lf: LoadFormat) -> bool:
        from aspose.words_foss.model.text.parapr import ParaPr
        if lf == LoadFormat.Doc:
            return indent <= ParaPr._ParaPr__doc_max_indent
        if lf == LoadFormat.Rtf:
            return abs(indent) <= ParaPr._ParaPr__rtf_max_indent
        return True

    def remove_para_attr(self, key: int) -> None:
        self.remove(key)