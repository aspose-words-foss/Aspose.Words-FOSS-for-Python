from __future__ import annotations
from aspose.words_foss.model.formatting.attrcollectionextension import clone
from aspose.words_foss.model.formatting.fontattr import RsidR, RsidRPr
from aspose.words_foss.model.formatting.paraattr import RsidP
from aspose.words_foss.model.formatting.revisionattr import DeleteRevision, InsertRevision, MoveFromRevision, MoveToRevision, NumberRevision
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.model.revisions.formatrevision import FormatRevision
    from aspose.words_foss.rw.nrx.reader.nrxannotation import NrxAnnotation
    from aspose.words_foss.rw.nrx.reader.nrxrunprreaderbase import NrxRunPrReaderBase
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.text.runpr import RunPr
else:
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    FormatRevision = _lazy_import(globals(), 'FormatRevision', 'aspose.words_foss.model.revisions.formatrevision', 'FormatRevision')
    NumberStyle = _lazy_import(globals(), 'NumberStyle', 'aspose.words_foss.model.numbering.numberstyle', 'NumberStyle')


class NrxAnnotationReader:
    def __init__(self, runPrReader: NrxRunPrReaderBase, paraPrReader: 'NrxParaPrReaderBase') -> None:
        self.__run_pr_reader: NrxRunPrReaderBase = runPrReader
        self.__para_pr_reader: 'NrxParaPrReaderBase' = paraPrReader

    @staticmethod
    def read_original(numberRevision: 'ParagraphNumberRevision', original: str) -> None:
        # Position in w:original string, counted in UTF-16 units as C# counts it.
        text = StringBuilder(original)
        pos = 0

        # Index into NumberRevision array properties (NumberLocations, NumberStyles, NumberValues).
        index = 0

        num_format_builder = StringBuilder()

        while pos < text.length:
            # I have seen w:original to be "-" sometimes. I don't know how to parse such cases,
            # so I simply skip them for now.
            if text[pos] != '%':
                break

            pos += 1

            num_format_builder.append(chr((ord(text[pos]) - ord('1')) & 0xFFFF))
            # WORDSNET-5583 By storing number location after appending we solve the problem.
            numberRevision.number_locations[index] = num_format_builder.length & 0xFF

            pos += 2  # Skip ':'.
            numberRevision.number_values[index] = ord(text[pos]) - ord('0')
            pos += 2  # Skip ':'.
            numberRevision.number_styles[index] = NumberStyle(ord(text[pos]) - ord('0'))
            pos += 2  # Skip ':'.

            if pos < text.length and text[pos] != '%':
                num_format_builder.append(text[pos])
                pos += 1

            index += 1

        numberRevision.number_format = num_format_builder.to_string()

    def read_para_pr(self, reader: 'NrxDocumentReaderBase', paraPr: ParaPr, paragraphBreakRunPr: RunPr, annotation: NrxAnnotation) -> None:
        # This is now AfterChanges.
        rev_pr = clone(paraPr)

        # Read the BeforeChanges into the original runPr because we do not return a new collection.
        paraPr.clear()
        self.__para_pr_reader.read(reader, paraPr, paragraphBreakRunPr)

        rev_pr.move_to(paraPr, NumberRevision)
        rev_pr.move_to(paraPr, RsidP)

        paraPr.format_revision = FormatRevision(rev_pr, annotation.author, annotation.date)

    def read_run_pr(self, reader: 'NrxDocumentReaderBase', runPr: RunPr, annotation: NrxAnnotation) -> None:
        # This is now AfterChanges.
        rev_pr = clone(runPr)

        # Read the BeforeChanges into the original runPr because we do not return a new collection.
        runPr.clear()
        self.__run_pr_reader.read(reader, runPr)

        # WORDSNET-23778 Ignore a nested insertion revision.
        runPr.remove(InsertRevision)

        rev_pr.move_to(runPr, InsertRevision)
        rev_pr.move_to(runPr, DeleteRevision)
        rev_pr.move_to(runPr, MoveFromRevision)
        rev_pr.move_to(runPr, MoveToRevision)
        rev_pr.move_to(runPr, RsidR)
        rev_pr.move_to(runPr, RsidRPr)

        runPr.format_revision = FormatRevision(rev_pr, annotation.author, annotation.date)