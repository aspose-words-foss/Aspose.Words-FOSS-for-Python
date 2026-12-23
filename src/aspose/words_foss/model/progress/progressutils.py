from __future__ import annotations
from typing import overload

from aspose.words_foss.model.document.loadformat import LoadFormat
from aspose.words_foss.model.document.saveformat import SaveFormat
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document import warningstrings
    from aspose.words_foss.model.warnings import warningutil
    from aspose.words_foss.model.progress.idocumentloadingcallback import IDocumentLoadingCallback
    from aspose.words_foss.model.progress.idocumentsavingcallback import IDocumentSavingCallback
    from aspose.words_foss.model.document.iwarningcallback import IWarningCallback
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    warningutil = _lazy_import(globals(), 'warningutil', 'aspose.words_foss.model.warnings', 'warningutil')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


def is_loading_progress_supported(lf: LoadFormat) -> bool:
    return lf in (
        LoadFormat.Docx,
        LoadFormat.Docm,
        LoadFormat.Dotm,
        LoadFormat.Dotx,
        LoadFormat.FlatOpc,
        LoadFormat.FlatOpcMacroEnabled,
        LoadFormat.FlatOpcTemplate,
        LoadFormat.FlatOpcTemplateMacroEnabled,
        LoadFormat.Markdown,
        LoadFormat.Text,
        LoadFormat.WordML,
        LoadFormat.Rtf,
        LoadFormat.Doc,
        LoadFormat.Dot,
        LoadFormat.Odt,
        LoadFormat.Ott,
        LoadFormat.Pdf,
    )


def is_saving_progress_supported(sf: SaveFormat) -> bool:
    return sf in (
        SaveFormat.Docx,
        SaveFormat.Docm,
        SaveFormat.Dotm,
        SaveFormat.Dotx,
        SaveFormat.FlatOpc,
        SaveFormat.FlatOpcMacroEnabled,
        SaveFormat.FlatOpcTemplate,
        SaveFormat.FlatOpcTemplateMacroEnabled,
        SaveFormat.Doc,
        SaveFormat.Dot,
        SaveFormat.Html,
        SaveFormat.Mhtml,
        SaveFormat.Epub,
        SaveFormat.Azw3,
        SaveFormat.Mobi,
        SaveFormat.XamlFlow,
        SaveFormat.XamlFlowPack,
    )


@overload
def warn_when_progress_unsupported(loadFormat: LoadFormat, warningCallback: IWarningCallback, loadingProgressCallback: IDocumentLoadingCallback, /) -> None: ...
@overload
def warn_when_progress_unsupported(saveFormat: SaveFormat, warningCallback: IWarningCallback, savingProgressCallback: IDocumentSavingCallback, /) -> None: ...
def warn_when_progress_unsupported(loadFormat: LoadFormat | SaveFormat, warningCallback: IWarningCallback, loadingProgressCallback: IDocumentLoadingCallback | IDocumentSavingCallback, /) -> None:
    if isinstance(loadFormat, SaveFormat):
        saveFormat = loadFormat
        if is_saving_progress_supported(saveFormat) or loadingProgressCallback is None:
            return
        # Notify a client about progress feature limitations. Once per attempt of document saving.
        warningutil.warn(
            warningCallback,
            WarningType.Hint,
            warningutil.to_save_warning_source(saveFormat),
            warningstrings.SavingProgressUnsupported.format(saveFormat.name),
        )
        return
    if is_loading_progress_supported(loadFormat) or loadingProgressCallback is None:
        return
    # Notify a client about progress feature limitations. Once per attempt of document loading.
    warningutil.warn(
        warningCallback,
        WarningType.Hint,
        warningutil.to_load_warning_source(loadFormat),
        warningstrings.LoadingProgressUnsupported.format(loadFormat.name),
    )