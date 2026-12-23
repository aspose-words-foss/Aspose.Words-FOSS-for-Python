from __future__ import annotations
from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from aspose.words_foss import _conversion_cache
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.styles import styleindex
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.document.revisionsview import RevisionsView
else:
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    ParaPr = _lazy_import(globals(), 'ParaPr', 'aspose.words_foss.model.text.parapr', 'ParaPr')
    RevisionsView = _lazy_import(globals(), 'RevisionsView', 'aspose.words_foss.model.document.revisionsview', 'RevisionsView')

if TYPE_CHECKING:
    from aspose.words_foss.model.styles.style import Style


class Paragraph_partial_part_1:
    @overload
    def fetch_inherited_para_attr(self, key: int, /) -> object: ...
    @overload
    def fetch_inherited_para_attr(self, key: int, view: RevisionsView, /) -> object: ...
    def fetch_inherited_para_attr(self, key: int, view: RevisionsView = ..., /) -> object:
        c = _conversion_cache.CURRENT.get()
        if c is None:
            return self._fetch_inherited_para_attr_port(key, view)
        if view is ...:
            view = RevisionsView.Original
        ck = (id(self), view)
        ctx = c.para_ctx.get(ck)
        if ctx is None:
            doc = self.document
            list_level = doc.lists.get_direct_list_level(self.para_pr, view)
            no_list = False
            if list_level is None:
                list_id = self._Paragraph__para_pr.get_direct_attr(paraattr.ListId, view)
                no_list = list_id is not None and int(list_id) == 0
            table_style = self.parent_table.style if self.is_table_style_affected else None
            ctx = c.para_ctx[ck] = (list_level.para_pr if list_level is not None else None, no_list,
                                    self.get_paragraph_style(view), table_style, self.parent_cell,
                                    doc.styles.default_para_pr)
            c.hold(self)
        list_pr, no_list, para_style, table_style, cell, default_para_pr = ctx

        # 1. RK When fetching inherited value we need to look at the list formatting first.
        if list_pr is not None:
            value = list_pr.get_direct_attr(key)
            if value is not None:
                return value
        elif no_list and ParaPr.is_no_list_attr(key):
            # WORDSNET-18137 (related to 1545) and WORDSNET-21040: listId explicitly set to zero.
            return 0

        # 2. Look at the paragraph styles but skip document-wide or global defaults.
        value = para_style.get_para_attr(key, view)
        if value is not None:
            return value

        # 3. Return either from table styles or defaults.
        if table_style is not None:
            value = table_style.get_para_attr(key, cell)
            if value is not None:
                return value

        return default_para_pr.fetch_attr(key)

    def _fetch_inherited_para_attr_port(self, key: int, view: RevisionsView = ..., /) -> object:
        if view is ...:
            view = RevisionsView.Original
        # 1. RK When fetching inherited value we need to look at the list formatting first.
        list_level = self.document.lists.get_direct_list_level(self.para_pr, view)
        if list_level is not None:
            value = list_level.para_pr.get_direct_attr(key)
            if value is not None:
                return value
        else:
            list_id = self._Paragraph__para_pr.get_direct_attr(paraattr.ListId, view)
            # WORDSNET-18137 (related to 1545) and WORDSNET-21040: listId explicitly set to zero.
            if list_id is not None and int(list_id) == 0 and ParaPr.is_no_list_attr(key):
                return 0

        # 2. Look at the paragraph styles but skip document-wide or global defaults.
        value = self.get_paragraph_style(view).get_para_attr(key, view)
        if value is not None:
            return value

        # 3. Return either from table styles or defaults.
        if self.is_table_style_affected:
            table_style = self.parent_table.style
            value = table_style.get_para_attr(key, self.parent_cell)
            if value is not None:
                return value

        return self.document.styles.default_para_pr.fetch_attr(key)

    @overload
    def fetch_para_attr(self, key: int, /) -> object: ...
    @overload
    def fetch_para_attr(self, key: int, view: RevisionsView, /) -> object: ...
    def fetch_para_attr(self, key: int, view: RevisionsView = ..., /) -> object:
        if view is ...:
            view = RevisionsView.Original
        value = self._Paragraph__para_pr.get_direct_attr(key, view)
        return value if value is not None else self.fetch_inherited_para_attr(key, view)

    def get_list(self, isRevised: bool) -> 'List':
        view = RevisionsView.Final if isRevised else RevisionsView.Original
        list_id = int(self.fetch_para_attr(paraattr.ListId, view))
        if list_id == 0:
            return None
        lst = self.document.lists.fetch_list_by_list_id(list_id)
        return lst

    def get_list_level(self, isRevised: bool) -> 'ListLevel':
        view = RevisionsView.Final if isRevised else RevisionsView.Original
        list_id = int(self.fetch_para_attr(paraattr.ListId, view))
        if list_id == 0:
            return None
        lst = self.document.lists.fetch_list_by_list_id(list_id)
        level_index = int(self.fetch_para_attr(paraattr.ListLevel, view))
        level = lst.get_list_level_override_aware(level_index)
        return level

    def get_paragraph_style(self, view: RevisionsView) -> 'Style':
        value = self._Paragraph__para_pr.get_direct_attr(paraattr.Istd, view)
        istd = int(value) if value is not None else styleindex.Normal
        return self.document.styles.fetch_by_istd(istd, styleindex.Normal)

    @property
    def is_list_item_final(self) -> bool:
        return int(self.fetch_para_attr(paraattr.ListId, RevisionsView.Final)) != 0

    @property
    def is_list_item_original(self) -> bool:
        return int(self.fetch_para_attr(paraattr.ListId, RevisionsView.Original)) != 0

    @property
    def is_table_style_affected(self) -> bool:
        from aspose.words_foss.model.styles.tablestyle import TableStyle

        cell = self.parent_cell
        if cell is None:
            return False

        row = cell.parent_row
        if row is None:
            return False

        table = row.parent_table
        if table is None:
            return False

        table_style = self.document.styles.get_by_istd(self.parent_table.istd, False)
        if not isinstance(table_style, TableStyle):
            return False

        # TableNormal style has predefined attribute set and has no paragraph properties.
        if table_style.style_identifier == StyleIdentifier.TableNormal:
            return False

        return True

    @property
    def list_level(self) -> 'ListLevel':
        return self.get_list_level(False)

    @property
    def paragraph_style(self) -> 'Style':
        return self.get_paragraph_style(RevisionsView.Original)