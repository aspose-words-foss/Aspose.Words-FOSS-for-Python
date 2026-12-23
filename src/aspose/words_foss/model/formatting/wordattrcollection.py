from __future__ import annotations

from aspose.words_foss.model.formatting.attrcollection import AttrCollection
from enum import IntEnum
from typing import overload
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.formatting import revisionattr
    from aspose.words_foss.model.formatting.attrcollectionbackup import AttrCollectionBackup
    from aspose.words_foss.model.revisions.editrevision import EditRevision
    from aspose.words_foss.model.revisions.formatrevision import FormatRevision
    from aspose.words_foss.model.revisions.moverevision.moverevision import MoveRevision
    from aspose.words_foss.model.document.revisionsview import RevisionsView
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    revisionattr = _lazy_import(globals(), 'revisionattr', 'aspose.words_foss.model.formatting', 'revisionattr')
    AttrCollectionBackup = _lazy_import(globals(), 'AttrCollectionBackup', 'aspose.words_foss.model.formatting.attrcollectionbackup', 'AttrCollectionBackup')
    RevisionsView = _lazy_import(globals(), 'RevisionsView', 'aspose.words_foss.model.document.revisionsview', 'RevisionsView')


class WordAttrCollection(AttrCollection):

    class ValueVersion(IntEnum):
        Original = 0
        Final = 1
        AfterChanges = 2

        @classmethod
        def _missing_(cls, value):
            obj = int.__new__(cls, value)
            obj._name_ = str(value)
            obj._value_ = value
            return obj

    SysDirectAttrsBackup: int = 9999

    def accept_format_revision(self) -> None:
        # The default implementation does not perform any special handling when the style changes in the revision.
        self.accept_format_revision_core(-1, None)

    def accept_format_revision_core(self, istdKey: int, keysToPreserve: list[int]) -> None:
        revision = self.format_revision
        if revision is not None:
            rev_pr = revision.rev_pr

            # WORDSNET-3081 If the style was applied during a formatting revision it looks like
            # we should clear all existing attributes. Exclude special things like numbering revision.
            if istdKey >= 0 and rev_pr.get_direct_attr(istdKey) is not None and keysToPreserve is not None:
                self.clear(keysToPreserve)

            # We should expand attributes rather than just copy in order to correctly
            # expand complex attributes.
            AttrCollection.remove(self, revisionattr.FormatRevision)
            rev_pr.expand_to(self)

        AttrCollection.remove(self, revisionattr.FormatRevision)

    @overload
    def clear(self, excludeKeys: list[int], /) -> None: ...
    @overload
    def clear(self) -> None: ...
    def clear(self, excludeKeys: list[int] = ..., /) -> None:
        if excludeKeys is ... or excludeKeys is None or len(excludeKeys) == 0:
            # Clear entire collection.
            AttrCollection.clear(self)
        else:
            # Clear exclude given keys.
            i = 0
            while i < self.count:
                if self.get_key(i) not in excludeKeys:
                    self.remove_at(i)
                else:
                    i += 1

    @property
    def delete_revision(self) -> EditRevision:
        return AttrCollection.get_direct_attr(self, revisionattr.DeleteRevision)

    @delete_revision.setter
    def delete_revision(self, value: EditRevision) -> None:
        AttrCollection.set_attr(self, revisionattr.DeleteRevision, value)

    @overload
    def fetch_attr(self, key: int, revisionsView: RevisionsView, /) -> object: ...
    @overload
    def fetch_attr(self, key: int, /) -> object: ...
    def fetch_attr(self, key: int, revisionsView: RevisionsView = ..., /) -> object:
        if revisionsView is ...:
            return AttrCollection.fetch_attr(self, key)
        if revisionsView == RevisionsView.Final:
            return self.get_attr(key, WordAttrCollection.ValueVersion.Final, True)
        value = self[key]
        return value if value is not None else self.get_defaults()[key]

    @property
    def format_revision(self) -> FormatRevision:
        return AttrCollection.get_direct_attr(self, revisionattr.FormatRevision)

    @format_revision.setter
    def format_revision(self, value: FormatRevision) -> None:
        AttrCollection.set_attr(self, revisionattr.FormatRevision, value)

    def get_attr(self, key: int, valueVersion: WordAttrCollection.ValueVersion, globalDefaults: bool) -> object:
        value = self.get_direct_attr_value_version(key, valueVersion)

        if not globalDefaults:
            return value

        return value if value is not None else self.get_defaults()[key]

    @overload
    def get_direct_attr(self, key: int, revisionsView: RevisionsView, /) -> object: ...
    @overload
    def get_direct_attr(self, key: int, /) -> object: ...
    def get_direct_attr(self, key: int, revisionsView: RevisionsView = ..., /) -> object:
        if revisionsView is ...:
            return AttrCollection.get_direct_attr(self, key)
        if revisionsView == RevisionsView.Final:
            return self.get_attr(key, WordAttrCollection.ValueVersion.Final, False)
        return self[key]

    def get_direct_attr_value_version(self, key: int, valueVersion: WordAttrCollection.ValueVersion) -> object:
        # WORDSNET-28929 Empty format revision might be Istd revision.
        if valueVersion == WordAttrCollection.ValueVersion.AfterChanges and self.format_revision is not None:
            return self.format_revision.rev_pr[key]

        if valueVersion == WordAttrCollection.ValueVersion.Final and self.has_format_revision:
            rev_pr = self.format_revision.rev_pr

            # This might be calculated differently for complex attributes. Let's postpone for a while.
            value = rev_pr[key]
            if value is not None:
                return value

            # Format revision can contain Istd attribute.
            # In this case we need to "reset" original formatting i.e we should get formatting from revision only so return null immediately.
            if rev_pr.contains(paraattr.Istd) or rev_pr.contains(fontattr.Istd):
                return None

        return self[key]

    def get_or_create_complex_attr(self, key: int) -> object:
        direct_value = self[key]

        if direct_value is not None:
            return direct_value

        default_value = self.get_defaults()[key]

        cloned_value = default_value.deep_clone_complex_attr()
        AttrCollection.set_attr(self, key, cloned_value)

        return cloned_value

    @property
    def has_delete_revision(self) -> bool:
        return self.delete_revision is not None

    @property
    def has_empty_format_revision(self) -> bool:
        return self.format_revision is not None and not self.has_format_revision

    @property
    def has_format_revision(self) -> bool:
        return self.format_revision is not None and self.format_revision.rev_pr.count > 0

    @property
    def has_insert_revision(self) -> bool:
        return self.insert_revision is not None

    @property
    def has_move_from_revision(self) -> bool:
        return self.move_from_revision is not None

    @property
    def has_move_to_revision(self) -> bool:
        return self.move_to_revision is not None

    @property
    def has_revisions(self) -> bool:
        return (self.has_format_revision or self.has_insert_revision or self.has_delete_revision
                or self.has_move_from_revision or self.has_move_to_revision)

    @property
    def insert_revision(self) -> EditRevision:
        return AttrCollection.get_direct_attr(self, revisionattr.InsertRevision)

    @insert_revision.setter
    def insert_revision(self, value: EditRevision) -> None:
        AttrCollection.set_attr(self, revisionattr.InsertRevision, value)

    @property
    def move_from_revision(self) -> MoveRevision:
        return AttrCollection.get_direct_attr(self, revisionattr.MoveFromRevision)

    @move_from_revision.setter
    def move_from_revision(self, value: MoveRevision) -> None:
        AttrCollection.set_attr(self, revisionattr.MoveFromRevision, value)

    @property
    def move_to_revision(self) -> MoveRevision:
        return AttrCollection.get_direct_attr(self, revisionattr.MoveToRevision)

    @move_to_revision.setter
    def move_to_revision(self, value: MoveRevision) -> None:
        AttrCollection.set_attr(self, revisionattr.MoveToRevision, value)

    def reject_format_revision(self) -> None:
        AttrCollection.remove(self, revisionattr.FormatRevision)

    @overload
    def remove(self, key: int, revisionsView: RevisionsView, /) -> None: ...
    @overload
    def remove(self, key: int, /) -> None: ...
    def remove(self, key: int, revisionsView: RevisionsView = ..., /) -> None:
        if revisionsView is ...:
            AttrCollection.remove(self, key)
        elif self.format_revision is not None and revisionsView == RevisionsView.Final:
            self.format_revision.rev_pr.remove(key)
        else:
            AttrCollection.remove(self, key)

    @overload
    def set_attr(self, key: int, value: object, revisionsView: RevisionsView, /) -> None: ...
    @overload
    def set_attr(self, key: int, value: object, /) -> None: ...
    @overload
    def set_attr(self, key: int, value: object, isNonDefault: bool, /) -> None: ...
    def set_attr(self, key: int, value: object, revisionsView: RevisionsView | bool = ..., /) -> None:
        if revisionsView is ...:
            AttrCollection.set_attr(self, key, value)
        elif isinstance(revisionsView, bool):
            AttrCollection.set_attr(self, key, value, revisionsView)
        elif self.format_revision is not None and revisionsView == RevisionsView.Final:
            self.format_revision.rev_pr.set_attr(key, value)
        else:
            AttrCollection.set_attr(self, key, value)

    @property
    def sys_direct_attrs(self) -> WordAttrCollection:
        # Sometimes table is not formatted by TableFormattingExpander (pre-Word2002 documents,
        # invalid table style etc). In order to simplify writer this collection can be returned as both
        # resolved and direct attrs if direct attrs was not saved.
        if self.contains(self.SysDirectAttrsBackup):
            return self[self.SysDirectAttrsBackup].pr
        return self

    @sys_direct_attrs.setter
    def sys_direct_attrs(self, value: WordAttrCollection) -> None:
        AttrCollection.set_attr(self, self.SysDirectAttrsBackup, AttrCollectionBackup(value))

    @staticmethod
    def to_value_version(view: RevisionsView) -> WordAttrCollection.ValueVersion:
        if view == RevisionsView.Final:
            return WordAttrCollection.ValueVersion.Final
        return WordAttrCollection.ValueVersion.Original