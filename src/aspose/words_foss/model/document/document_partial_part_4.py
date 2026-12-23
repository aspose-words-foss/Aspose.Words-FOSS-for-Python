from __future__ import annotations
from typing import overload

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
    from aspose.words_foss.model.document.cleanupoptions import CleanupOptions
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.buildingblocks.glossarydocument import GlossaryDocument
    from aspose.words_foss.model.document.protectiontype import ProtectionType
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.model.document.suspendedrevisiontypes import SuspendedRevisionTypes
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    CleanupOptions = _lazy_import(globals(), 'CleanupOptions', 'aspose.words_foss.model.document.cleanupoptions', 'CleanupOptions')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    SuspendedRevisionTypes = _lazy_import(globals(), 'SuspendedRevisionTypes', 'aspose.words_foss.model.document.suspendedrevisiontypes', 'SuspendedRevisionTypes')


class Document_partial_part_4:
    @overload
    def cleanup(self) -> None: ...
    @overload
    def cleanup(self, options: CleanupOptions, /) -> None: ...
    def cleanup(self, options: CleanupOptions = ..., /) -> None:
        from aspose.words_foss.model.validation.documentcleaner import DocumentCleaner

        if options is ...:
            options = CleanupOptions()
        DocumentCleaner.execute(self, options)
        if self.glossary_document is not None:
            DocumentCleaner.execute(self.glossary_document, options)

    @property
    def default_tab_stop(self) -> float:
        return convertutilcore.twip_to_point(self.doc_pr.DefaultTabStop)

    @default_tab_stop.setter
    def default_tab_stop(self, value: float) -> None:
        # According to 2.15.1.24 (defaultTabStop) of the specification, the default tab stop should be a positive
        # whole number. But it looks like MS Word also supports and uses zero as default tab stop.
        if value < 0:
            raise ArgumentOutOfRangeException("value")

        self.doc_pr.DefaultTabStop = convertutilcore.point_to_twip(value)

    def fetch_inherited_section_attr(self, key: int) -> object:
        from aspose.words_foss.model.sections.sectpr import SectPr

        return SectPr.fetch_default_attr(key)

    @overload
    def fetch_section_attr(self, key: int, /) -> object: ...
    @overload
    def fetch_section_attr(self, key: int, revisionsView: RevisionsView, /) -> object: ...
    def fetch_section_attr(self, key: int, revisionsView: RevisionsView = ..., /) -> object:
        if revisionsView is ...:
            value = self.get_direct_section_attr(key)
        else:
            value = self.get_direct_section_attr(key, revisionsView)
        return value if value is not None else self.fetch_inherited_section_attr(key)

    @overload
    def get_direct_section_attr(self, key: int, /) -> object: ...
    @overload
    def get_direct_section_attr(self, key: int, revisionsView: RevisionsView, /) -> object: ...
    def get_direct_section_attr(self, key: int, revisionsView: RevisionsView = ..., /) -> object:
        if revisionsView is ...:
            return self.doc_pr.FootnotePr.get_direct_section_attr(key)
        return self.doc_pr.FootnotePr.get_direct_section_attr(key, revisionsView)

    @property
    def glossary_document(self) -> GlossaryDocument:
        return self._Document__glossary

    @glossary_document.setter
    def glossary_document(self, value: GlossaryDocument) -> None:
        self._Document__glossary = value
        self._Document__glossary.main_document = self

    @property
    def is_move_revisions_tracked(self) -> bool:
        return self.is_track_revisions_enabled and (self._Document__move_revision_tracking_lock_count == 0)

    @property
    def is_track_revisions_enabled(self) -> bool:
        return (self._Document__revision_tracking_lock_count == 0) and self._Document__track_revisions_enabled

    @overload
    def protect(self, type: ProtectionType, /) -> None: ...
    @overload
    def protect(self, type: ProtectionType, password: str, /) -> None: ...
    def protect(self, type: ProtectionType, password: str = ..., /) -> None:
        if password is ...:
            self.doc_pr.DocumentProtection.protect_old(type)
        else:
            self.doc_pr.DocumentProtection.protect(type, password)
        self.remove_section_unlock(type)
        self.auto_update_track_revisions()

    def resume_track_revisions(self, revisionTypes: SuspendedRevisionTypes) -> None:
        if revisionTypes == SuspendedRevisionTypes.All:
            self._Document__revision_tracking_lock_count -= 1
        elif revisionTypes == SuspendedRevisionTypes.Move:
            self._Document__move_revision_tracking_lock_count -= 1
        else:
            raise InvalidOperationException()

    @property
    def revisions_view(self) -> RevisionsView:
        return self._Document__revisions_view

    @revisions_view.setter
    def revisions_view(self, value: RevisionsView) -> None:
        self._Document__revisions_view = value

    def suspend_track_revisions(self, revisionTypes: SuspendedRevisionTypes) -> None:
        if revisionTypes == SuspendedRevisionTypes.All:
            self._Document__revision_tracking_lock_count += 1
        elif revisionTypes == SuspendedRevisionTypes.Move:
            self._Document__move_revision_tracking_lock_count += 1
        else:
            raise InvalidOperationException()

    @overload
    def unprotect(self) -> None: ...
    @overload
    def unprotect(self, password: str, /) -> bool: ...
    def unprotect(self, password: str = ..., /) -> None | bool:
        if password is ...:
            self.doc_pr.DocumentProtection.unprotect()
            self.auto_update_track_revisions()
            return None
        is_password_valid = self.doc_pr.DocumentProtection.validate_password(password)
        if is_password_valid:
            self.unprotect()
        return is_password_valid


from inspect import getattr_static as _static

Document_partial_part_4.cleanup = _api.keywords(_static(Document_partial_part_4, 'cleanup'), False, [[], ['options']])
Document_partial_part_4.protect = _api.keywords(_static(Document_partial_part_4, 'protect'), False, [['type'], ['type', 'password']])
Document_partial_part_4.unprotect = _api.keywords(_static(Document_partial_part_4, 'unprotect'), False, [[], ['password']])
