from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document import warningsource
    from aspose.words_foss.model.document import warningstrings
    from aspose.words_foss.model.warnings import warningutil
else:
    warningsource = _lazy_import(globals(), 'warningsource', 'aspose.words_foss.model.document', 'warningsource')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    warningutil = _lazy_import(globals(), 'warningutil', 'aspose.words_foss.model.warnings', 'warningutil')


class Fib_partial_part_1:
    def warn_if(self, condition: bool, description: str) -> None:
        if condition:
            warningutil.warn_unexpected(
                self._Fib__warning_callback,
                warningsource.WarningSource.Doc,
                description,
            )

    def warnings(self) -> None:
        # General Fib specific warnings.
        self.warn_if(self._Fib__f_load_override, warningstrings.LoadOverride)
        self.warn_if(self._Fib__f_far_east, warningstrings.FarEastInstallationLid)
        self.warn_if(self.is_word_60, warningstrings.Word60Document)

        # RgFcLcb specific warnings.
        self.warn_if(self.RgFcLcb.has_printer_driver_data, warningstrings.PrinterDriverData)
        self.warn_if(self.RgFcLcb.has_last_selection_data, warningstrings.LastSelectionData)
        self.warn_if((self.fDot and self.RgFcLcb.has_auto_captions), warningstrings.AutoCaptions)
        self.warn_if(self.RgFcLcb.has_spell_checker_data, warningstrings.SpellChecker)
        self.warn_if(self.RgFcLcb.has_grammar_checker_data, warningstrings.GrammarChecker)
        self.warn_if(self.RgFcLcb.has_route_slip, warningstrings.RouteSlip)
        self.warn_if(self.RgFcLcb.has_save_history, warningstrings.SaveHistory)
        self.warn_if(self.RgFcLcb.has_versioning, warningstrings.DocumentVersioning)
        self.warn_if(self.RgFcLcb.has_deprecated_ocx_data, warningstrings.DeprecatedOcxData)
        self.warn_if(self.RgFcLcb.has_auto_summary_priorities, warningstrings.AutoSummaryPriorities)

        # RgLcb2000 specific warnings.
        self.warn_if(self.RgFcLcb2000.has_threading_data, warningstrings.ThreadingData)
        self.warn_if(self.RgFcLcb2000.has_hybrid_list_formats, warningstrings.HybridListsFormats)
        self.warn_if(self.RgFcLcb2000.has_envelope_data, warningstrings.MsoEnvelope)
        self.warn_if(self.RgFcLcb2000.has_language_auto_detect_data, warningstrings.LanguageAutoDetectData)
        self.warn_if(self.RgFcLcb2000.has_grammar_checker_options, warningstrings.GrammarCheckerOptions)

        # RgLcb2002 specific warnings.
        self.warn_if(self.RgFcLcb2002.has_grammar_checker_cookies, warningstrings.GrammarCheckerCookies)
        self.warn_if(self.RgFcLcb2002.has_text_framework_data, warningstrings.TextFrameworkData)
        self.warn_if(self.RgFcLcb2002.has_smart_tag_recognizer_data, warningstrings.SmartTagRecognizerData)
        self.warn_if(self.RgFcLcb2002.has_repair_bookmarks, warningstrings.RepairBookmarks)
        self.warn_if(self.RgFcLcb2002.has_consistency_checker_bookmarks, warningstrings.ConsistencyCheckerBookmarks)

        # RgLcb2003 specific warnings.
        self.warn_if(self.RgFcLcb2003.has_revisions_author_selection, warningstrings.RevisionsAuthorSelection)