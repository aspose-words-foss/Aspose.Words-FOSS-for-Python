from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.revisions.editrevision import EditRevision
    from aspose.words_foss.model.text.font import Font
    from aspose.words_foss.model.document.revisionsview import RevisionsView
else:
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    Font = _lazy_import(globals(), 'Font', 'aspose.words_foss.model.text.font', 'Font')


class Paragraph_partial_part_4:
    def clear_para_attrs(self) -> None:
        self._Paragraph__para_pr.clear()

    def clear_run_attrs(self) -> None:
        self._Paragraph__paragraph_break_run_pr.clear()

    @property
    def delete_revision(self) -> EditRevision:
        return self.paragraph_break_run_pr.delete_revision

    @delete_revision.setter
    def delete_revision(self, value: EditRevision) -> None:
        self.paragraph_break_run_pr.delete_revision = value

    @overload
    def get_direct_para_attr(self, key: int, /) -> object: ...

    @overload
    def get_direct_para_attr(self, key: int, revisionsView: RevisionsView, /) -> object: ...

    def get_direct_para_attr(self, key: int, revisionsView: RevisionsView = ..., /) -> object:
        if revisionsView is ...:
            return self._Paragraph__para_pr.get_direct_attr(key)
        return self._Paragraph__para_pr.get_direct_attr(key, revisionsView)

    def get_end_text(self) -> str:
        if self.is_end_of_cell:
            return controlchar.Cell
        elif self.is_end_of_section:
            return controlchar.SectionBreak
        else:
            return controlchar.ParagraphBreak

    @property
    def insert_revision(self) -> EditRevision:
        return self.paragraph_break_run_pr.insert_revision

    @insert_revision.setter
    def insert_revision(self, value: EditRevision) -> None:
        self.paragraph_break_run_pr.insert_revision = value

    @property
    def is_end_of_document(self) -> bool:
        if not self.is_end_of_section:
            return False

        # DV NodeType.System is used during merge. We don't need it to be considered as other nodes.
        from aspose.words_foss.model.sections.section import Section

        node = self.document.last_child
        while node is not None:
            if isinstance(node, Section):
                return node is self.parent_section
            node = node.previous_sibling

        # This happens if document has no sections which shall never happen.
        return True

    @property
    def is_format_revision(self) -> bool:
        return self._Paragraph__para_pr.has_format_revision

    @property
    def paragraph_break_font(self) -> Font:
        # I don't expect this to be used often so it is easier to create the object everytime than to cache it.
        return Font(self, self.document)

    def remove_duplicate_direct_formatting(self, view: RevisionsView) -> None:
        # We enumerate attributes in the reverse order, because we remove duplicate attributes in place and want to make
        # sure this doesn't change indexes of other attributes that we haven't checked yet.
        para_pr = self._Paragraph__para_pr
        for i in range(para_pr.count - 1, -1, -1):
            key = para_pr.get_key(i)

            # We don't want the style or list properties of the paragraph to change in the process,
            # because resolution of inherited formatting depends on these values.
            if key == paraattr.Istd or key == paraattr.ListId or key == paraattr.ListLevel:
                continue

            value = para_pr.get_direct_attr(key, view)
            inherited_reference_value = self.fetch_inherited_para_attr(key, view)
            if value == inherited_reference_value:
                # Remove direct formatting. The inherited value will be used instead.
                para_pr.remove_at(i)

    def remove_para_attr(self, key: int) -> None:
        self._Paragraph__para_pr.remove(key)

    def remove_run_attr(self, key: int) -> None:
        self._Paragraph__paragraph_break_run_pr.remove(key)

    def set_para_attr(self, key: int, value: object) -> None:
        self._Paragraph__para_pr.set_attr(key, value)

        if key in (
            paraattr.SpaceBeforeUnits,
            paraattr.SpaceAfterUnits,
            paraattr.LeftIndentUnits,
            paraattr.RightIndentUnits,
            paraattr.FirstLineIndentUnits,
        ):
            # Setting unit spacing/indent updates normal spacing/indent accordingly.
            self.update_from_units()

    def set_run_attr(self, key: int, value: object) -> None:
        self._Paragraph__paragraph_break_run_pr.set_attr(key, value)