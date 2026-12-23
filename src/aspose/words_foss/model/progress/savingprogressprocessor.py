from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.progress.progressprocessorbase import ProgressProcessorBase
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.progress.documentsavingargs import DocumentSavingArgs
    from aspose.words_foss.model.progress.progressutils import is_saving_progress_supported
    from aspose.words_foss.model.progress.savingprogresscalculator import SavingProgressCalculator
else:
    DocumentSavingArgs = _lazy_import(globals(), 'DocumentSavingArgs', 'aspose.words_foss.model.progress.documentsavingargs', 'DocumentSavingArgs')
    is_saving_progress_supported = _lazy_import(globals(), 'is_saving_progress_supported', 'aspose.words_foss.model.progress.progressutils', 'is_saving_progress_supported')
    SavingProgressCalculator = _lazy_import(globals(), 'SavingProgressCalculator', 'aspose.words_foss.model.progress.savingprogresscalculator', 'SavingProgressCalculator')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.document.saveformat import SaveFormat
    from aspose.words_foss.model.saving.saveoptions import SaveOptions
    from aspose.words_foss.model.progress.savingstagetype import SavingStageType


class SavingProgressProcessor(ProgressProcessorBase):
    def __init__(self, docBase: DocumentBase, saveOptions: SaveOptions, stageType: SavingStageType) -> None:
        super().__init__(docBase, saveOptions.progress_callback, int(stageType))
        self.__total_para_count: int = 0
        self.__progress_nodes_counter: int = 0
        self.__save_format: SaveFormat = saveOptions.save_format
        if self.has_callback and self.is_progress_supported():
            self.__total_para_count = self._doc.get_child_nodes(NodeType.Paragraph, True).count

    def complete(self) -> None:
        self.execute(True)

    def execute(self, complete: bool) -> None:
        if not self.is_progress_supported() or not self.has_callback:
            return

        calc = SavingProgressCalculator()
        self.__progress_nodes_counter = self.__total_para_count if complete else self.__progress_nodes_counter + 1
        stage_data = self.get_actual_stage_data(self.__progress_nodes_counter, self.__total_para_count, calc)

        # Create arguments and notify a client.
        self.execute_callback(DocumentSavingArgs(stage_data, calc) if stage_data is not None else None)

    @overload
    def execute_callback(self, args: DocumentSavingArgs, /) -> None: ...
    @overload
    def execute_callback(self, args: ArgsType, /) -> None: ...
    def execute_callback(self, args: DocumentSavingArgs | ArgsType, /) -> None:
        if args is None:
            return
        if isinstance(args, DocumentSavingArgs):
            self._callback.notify(args)
        else:
            ProgressProcessorBase.execute_callback(self, args)

    def is_progress_supported(self) -> bool:
        return ProgressProcessorBase.is_progress_supported(self) and is_saving_progress_supported(self.__save_format)

    @overload
    def step(self) -> None: ...
    @overload
    def step(self, stepCount: int, /) -> None: ...
    def step(self, stepCount: int = ..., /) -> None:
        if stepCount is ...:
            stepCount = 1
        self.__progress_nodes_counter += stepCount - 1  # It will be also incremented in Execute.
        self.execute(False)