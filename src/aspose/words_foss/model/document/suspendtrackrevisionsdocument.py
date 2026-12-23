from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document.suspendedrevisiontypes import SuspendedRevisionTypes
else:
    SuspendedRevisionTypes = _lazy_import(globals(), 'SuspendedRevisionTypes', 'aspose.words_foss.model.document.suspendedrevisiontypes', 'SuspendedRevisionTypes')


class SuspendTrackRevisionsDocument:
    @overload
    def __init__(self, document: "DocumentBase", /) -> None: ...
    @overload
    def __init__(self, document: "DocumentBase", revisionTypes: SuspendedRevisionTypes, /) -> None: ...
    def __init__(self, document: "DocumentBase", revisionTypes: SuspendedRevisionTypes = ..., /) -> None:
        if revisionTypes is ...:
            revisionTypes = SuspendedRevisionTypes.All
        self.__document: "DocumentBase" = document
        self.__document.suspend_track_revisions(revisionTypes)
        self.__revision_types: SuspendedRevisionTypes = revisionTypes

    def close(self) -> None:
        self.dispose()

    def dispose(self) -> None:
        self.__document.resume_track_revisions(self.__revision_types)

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.dispose()
