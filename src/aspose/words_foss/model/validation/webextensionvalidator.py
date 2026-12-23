from __future__ import annotations
from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.document.warningstrings import TaskPaneAddinsWillBeSkippedOnSaving
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.warnings import warningutil
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.document.iwarningcallback import IWarningCallback
    from aspose.words_foss.model.document.saveinfo import SaveInfo
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    warningutil = _lazy_import(globals(), 'warningutil', 'aspose.words_foss.model.warnings', 'warningutil')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


def visit_document_start(doc: DocumentBase, saveInfo: SaveInfo, warningCallback: IWarningCallback) -> None:
    document = doc if isinstance(doc, Document) else None
    if document is None or document.web_extension_task_panes.count == 0:
        return

    # Task pane add-ins will be missed in the output for non-OOXML format. Note about it.
    if not saveInfo.is_ooxml_format:
        warn(warningCallback, WarningType.DataLossCategory, TaskPaneAddinsWillBeSkippedOnSaving)


def warn(warnCallback: IWarningCallback, type: WarningType, desc: str) -> None:
    warningutil.warn(warnCallback, type, WarningSource.Validator, desc)