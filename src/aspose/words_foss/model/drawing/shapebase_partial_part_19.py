from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import revisionattr
    from aspose.words_foss.model.revisions.editrevision import EditRevision
    from aspose.words_foss.model.revisions.moverevision.moverevision import MoveRevision
    from aspose.words_foss.model.document.revisionsview import RevisionsView
else:
    revisionattr = _lazy_import(globals(), 'revisionattr', 'aspose.words_foss.model.formatting', 'revisionattr')


class ShapeBase_partial_part_19:
    def clear_run_attrs(self) -> None:
        self._ShapeBase__run_pr.clear()

    @property
    def delete_revision(self) -> EditRevision:
        return self.run_pr.delete_revision

    @delete_revision.setter
    def delete_revision(self, value: EditRevision) -> None:
        self.run_pr.delete_revision = value

    @overload
    def get_direct_run_attr(self, fontAttr: int, /) -> object: ...
    @overload
    def get_direct_run_attr(self, key: int, revisionsView: RevisionsView, /) -> object: ...
    def get_direct_run_attr(self, fontAttr: int, revisionsView: RevisionsView = ..., /) -> object:
        if revisionsView is ...:
            return self._ShapeBase__run_pr.get_direct_attr(fontAttr)
        return self._ShapeBase__run_pr.get_direct_attr(fontAttr, revisionsView)

    def get_direct_shape_attr(self, key: int) -> object:
        return self._ShapeBase__shape_pr.get_direct_attr(key)

    @property
    def insert_revision(self) -> EditRevision:
        return self.run_pr.insert_revision

    @insert_revision.setter
    def insert_revision(self, value: EditRevision) -> None:
        self.run_pr.insert_revision = value

    @property
    def move_from_revision(self) -> MoveRevision:
        return self.run_pr.move_from_revision

    @move_from_revision.setter
    def move_from_revision(self, value: MoveRevision) -> None:
        self.run_pr.move_from_revision = value

    @property
    def move_to_revision(self) -> MoveRevision:
        return self.run_pr.move_to_revision

    @move_to_revision.setter
    def move_to_revision(self, value: MoveRevision) -> None:
        self.run_pr.move_to_revision = value

    def remove_move_revisions(self) -> None:
        self.run_pr.remove(revisionattr.MoveFromRevision)
        self.run_pr.remove(revisionattr.MoveToRevision)

    def remove_run_attr(self, key: int) -> None:
        self._ShapeBase__run_pr.remove(key)

    def remove_shape_attr(self, key: int) -> None:
        self._ShapeBase__shape_pr.remove(key)

    def set_run_attr(self, fontAttr: int, value: object) -> None:
        self._ShapeBase__run_pr.set_attr(fontAttr, value)

    def set_shape_attr(self, key: int, value: object) -> None:
        self._ShapeBase__shape_pr.set_attr(key, value)