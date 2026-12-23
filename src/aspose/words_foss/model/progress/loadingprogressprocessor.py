from __future__ import annotations

import typing
from typing import overload

from dotnet.exceptions import Exception
from aspose.words_foss.model.loading.loadoptions import LoadOptions
from aspose.words_foss.model.progress.progressprocessorbase import ProgressProcessorBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.progress import progressutils
    from aspose.words_foss.model.progress.cancellationexception import CancellationException
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.progress.documentloadingargs import DocumentLoadingArgs
    from aspose.words_foss.model.progress.loadingprogresscalculator import LoadingProgressCalculator
    from aspose.words_foss.model.progress.loadingstagetype import LoadingStageType
else:
    progressutils = _lazy_import(globals(), 'progressutils', 'aspose.words_foss.model.progress', 'progressutils')
    CancellationException = _lazy_import(globals(), 'CancellationException', 'aspose.words_foss.model.progress.cancellationexception', 'CancellationException')
    DocumentLoadingArgs = _lazy_import(globals(), 'DocumentLoadingArgs', 'aspose.words_foss.model.progress.documentloadingargs', 'DocumentLoadingArgs')
    LoadingProgressCalculator = _lazy_import(globals(), 'LoadingProgressCalculator', 'aspose.words_foss.model.progress.loadingprogresscalculator', 'LoadingProgressCalculator')
    LoadingStageType = _lazy_import(globals(), 'LoadingStageType', 'aspose.words_foss.model.progress.loadingstagetype', 'LoadingStageType')


class LoadingProgressProcessor(ProgressProcessorBase):
    def __init__(self, docBase: DocumentBase, loadOptions: LoadOptions) -> None:
        super().__init__(docBase, loadOptions.progress_callback, int(LoadingStageType.Reading))

    @overload
    def execute(self, stream: typing.IO[bytes], /) -> None: ...
    @overload
    def execute(self, stream: typing.IO[bytes], complete: bool, /) -> None: ...
    def execute(self, stream: typing.IO[bytes], complete: bool = ..., /) -> None:
        if complete is ...:
            complete = False
        if not self.is_progress_supported() or not self.has_callback or stream is None:
            return

        calc = LoadingProgressCalculator()
        stage_data = self.get_actual_stage_data(stream, calc, complete)

        # Create arguments and notify a client.
        self.execute_callback(DocumentLoadingArgs(stage_data, calc) if stage_data is not None else None)

    @overload
    def execute_callback(self, args: DocumentLoadingArgs, /) -> None: ...
    @overload
    def execute_callback(self, args: ArgsType, /) -> None: ...
    def execute_callback(self, args: DocumentLoadingArgs | ArgsType, /) -> None:
        if args is None:
            return

        try:
            self._callback.notify(args)
        except Exception as ex:
            # Exception treated as processing cancellation.
            raise CancellationException(ex)

    def is_progress_supported(self) -> bool:
        return super().is_progress_supported() and progressutils.is_loading_progress_supported(
            self._doc.original_load_format
        )