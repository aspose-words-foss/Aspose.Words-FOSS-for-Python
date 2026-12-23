from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.formatting import revisionattr
    from aspose.words_foss.model.formatting import sectattr
    from aspose.words_foss.rw.nrx.reader.nrxannotationreader import NrxAnnotationReader
    from aspose.words_foss.rw.nrx.reader.nrxannotation import NrxAnnotation
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.revisions.editrevision import EditRevision
    from aspose.words_foss.model.revisions.editrevisiontype import EditRevisionType
    from aspose.words_foss.model.revisions.formatrevision import FormatRevision
    from aspose.words_foss.model.revisions.moverevision.moverevision import MoveRevision
    from aspose.words_foss.model.revisions.moverevisiontype import MoveRevisionType
    from aspose.words_foss.model.revisions.moverevision.movefromrangeend import MoveFromRangeEnd
    from aspose.words_foss.model.revisions.moverevision.movetorangeend import MoveToRangeEnd
    from aspose.words_foss.model.revisions.moverevision.movefromrangestart import MoveFromRangeStart
    from aspose.words_foss.model.revisions.moverevision.movetorangestart import MoveToRangeStart
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.sections.sectpr import SectPr
    from aspose.words_foss.model.tables.tablepr import TablePr
    from aspose.words_foss.model.tables.cellpr import CellPr
    from aspose.words_foss.model.formatting.wordattrcollection import WordAttrCollection
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    revisionattr = _lazy_import(globals(), 'revisionattr', 'aspose.words_foss.model.formatting', 'revisionattr')
    sectattr = _lazy_import(globals(), 'sectattr', 'aspose.words_foss.model.formatting', 'sectattr')
    NrxAnnotationReader = _lazy_import(globals(), 'NrxAnnotationReader', 'aspose.words_foss.rw.nrx.reader.nrxannotationreader', 'NrxAnnotationReader')
    NrxAnnotation = _lazy_import(globals(), 'NrxAnnotation', 'aspose.words_foss.rw.nrx.reader.nrxannotation', 'NrxAnnotation')
    EditRevision = _lazy_import(globals(), 'EditRevision', 'aspose.words_foss.model.revisions.editrevision', 'EditRevision')
    EditRevisionType = _lazy_import(globals(), 'EditRevisionType', 'aspose.words_foss.model.revisions.editrevisiontype', 'EditRevisionType')
    FormatRevision = _lazy_import(globals(), 'FormatRevision', 'aspose.words_foss.model.revisions.formatrevision', 'FormatRevision')
    MoveRevision = _lazy_import(globals(), 'MoveRevision', 'aspose.words_foss.model.revisions.moverevision.moverevision', 'MoveRevision')
    MoveRevisionType = _lazy_import(globals(), 'MoveRevisionType', 'aspose.words_foss.model.revisions.moverevisiontype', 'MoveRevisionType')
    MoveFromRangeEnd = _lazy_import(globals(), 'MoveFromRangeEnd', 'aspose.words_foss.model.revisions.moverevision.movefromrangeend', 'MoveFromRangeEnd')
    MoveToRangeEnd = _lazy_import(globals(), 'MoveToRangeEnd', 'aspose.words_foss.model.revisions.moverevision.movetorangeend', 'MoveToRangeEnd')
    MoveFromRangeStart = _lazy_import(globals(), 'MoveFromRangeStart', 'aspose.words_foss.model.revisions.moverevision.movefromrangestart', 'MoveFromRangeStart')
    MoveToRangeStart = _lazy_import(globals(), 'MoveToRangeStart', 'aspose.words_foss.model.revisions.moverevision.movetorangestart', 'MoveToRangeStart')


class DocxAnnotationReader:
    def __init__(self, nrxAnnotationReader: NrxAnnotationReader, inlineReader: 'DocxInlineReader', sectPrReader: 'DocxSectPrReader') -> None:
        self.__nrx_annotation_reader: NrxAnnotationReader = nrxAnnotationReader
        self.__inline_reader: 'DocxInlineReader' = inlineReader
        self.__sect_pr_reader: 'DocxSectPrReader' = sectPrReader

    @staticmethod
    def clear_custom_xml_revision(reader: NrxDocumentReaderBase) -> None:
        reader.current_custom_xml_revision = None

    @staticmethod
    def read_cell_pr_revision(reader: NrxDocumentReaderBase, cellPr: CellPr) -> None:
        from aspose.words_foss.rw.docx.reader import docxreaderfactory

        xml_reader = reader.xml_reader
        annotation = NrxAnnotation(xml_reader)
        while xml_reader.read_child("tcPrChange"):
            if xml_reader.local_name == "tcPr":
                # See comments inside ReadParaPrRevision method.
                rev_pr = attrcollectionextension.clone(cellPr)
                cellPr.clear()
                docxreaderfactory.cell_pr_reader().read(reader, cellPr)
                rev_pr.collapse(cellPr)
                cellPr.format_revision = FormatRevision(rev_pr, annotation.author, annotation.date)
            else:
                xml_reader.ignore_element()

    @staticmethod
    def read_custom_xml_edit_revision(reader: NrxDocumentReaderBase) -> None:
        xml_reader = reader.xml_reader

        revision_name = xml_reader.local_name
        revision_type = EditRevisionType.Deletion if revision_name == "customXmlDelRangeStart" else EditRevisionType.Insertion

        revision = NrxAnnotation(xml_reader)

        # Set current customXml revision in reader to indicate that subsequent SDTs will have revisions.
        reader.current_custom_xml_revision = EditRevision(revision_type, revision.author, revision.date)

    @staticmethod
    def read_custom_xml_move_revision(reader: NrxDocumentReaderBase) -> None:
        xml_reader = reader.xml_reader
        revision_name = xml_reader.local_name
        revision_type = MoveRevisionType.MoveFrom if revision_name == "customXmlMoveFromRangeStart" else MoveRevisionType.MoveTo

        revision = NrxAnnotation(xml_reader)

        # Set current customXml revision in reader to indicate that subsequent SDTs will have revisions.
        reader.current_custom_xml_revision = MoveRevision(revision_type, revision.author, revision.date)

    @staticmethod
    def read_edit_revision(reader: NrxDocumentReaderBase, attrCollection: WordAttrCollection, revisionType: EditRevisionType) -> None:
        xml_reader = reader.xml_reader
        revision = NrxAnnotation(xml_reader)

        if revisionType == EditRevisionType.Deletion:
            attrCollection.delete_revision = EditRevision(revisionType, revision.author, revision.date)
        elif revisionType == EditRevisionType.Insertion:
            attrCollection.insert_revision = EditRevision(revisionType, revision.author, revision.date)
        else:
            # Do nothing.
            pass

    def read_inline_deletion(self, reader: NrxDocumentReaderBase) -> None:
        # This is just common code that reads the attributes.
        annotation = NrxAnnotation(reader.xml_reader)

        # We create a deletion revision object and store it in the main reader.
        # Then we read the content of the revision and the main reader
        # applies the current deletion revision object to all created nodes.
        #
        # It is interesting to note that according to the DOCX spec, deletion and insertion
        # revisions can be recursive. I have not seen such and they will not work with this code.
        # I just presume they never occur.
        deletion = EditRevision(EditRevisionType.Deletion, annotation.author, annotation.date)
        reader.StoryRevisionStack.push(deletion)

        # Content of the deletion revision seems to be mostly inline elements,
        # although according to the DOCX spec it can contain various Math elements.
        # For the time being, just recurse.
        self.__inline_reader.read_children(reader)

        # Remove the revision object from the main reader so it is no longer applied to new nodes.
        reader.StoryRevisionStack.pop(deletion)

    def read_inline_insertion(self, reader: NrxDocumentReaderBase) -> None:
        annotation = NrxAnnotation(reader.xml_reader)
        insertion = EditRevision(EditRevisionType.Insertion, annotation.author, annotation.date)
        reader.StoryRevisionStack.push(insertion)
        self.__inline_reader.read_children(reader)
        reader.StoryRevisionStack.pop(insertion)

    def read_inline_move(self, reader: NrxDocumentReaderBase, isMoveTo: bool) -> None:
        annotation = NrxAnnotation(reader.xml_reader)
        rev_type = MoveRevisionType.MoveTo if isMoveTo else MoveRevisionType.MoveFrom
        revision = MoveRevision(rev_type, annotation.author, annotation.date)

        reader.StoryRevisionStack.push(revision, False)
        self.__inline_reader.read_children(reader)
        reader.StoryRevisionStack.pop(revision)

    def read_math_run_pr_revision(self, reader: NrxDocumentReaderBase, runPr: RunPr, isDeleteMathPrRevision: bool) -> None:
        tag_name = "del" if isDeleteMathPrRevision else "ins"
        xml_reader = reader.xml_reader
        if isDeleteMathPrRevision:
            annotation = DocxAnnotationReader.read_run_pr_deletion(xml_reader, runPr)
        else:
            annotation = DocxAnnotationReader.read_run_pr_insertion(xml_reader, runPr)

        # RK I don't fully understand this. Why formatting revision tag name is "del" or "ins" here?
        self.read_revision_core(reader, xml_reader, tag_name, runPr, annotation)

        # DD: That is what MS Word seems to do. See AW Office Math Implementation notes for details.
        runPr.reject_format_revision()

    @staticmethod
    def read_move_range_end(reader: NrxDocumentReaderBase, isMoveFrom: bool) -> None:
        xml_reader = reader.xml_reader

        annotation = NrxAnnotation(xml_reader)
        if not annotation.has_id:
            return

        if isMoveFrom:
            move_range_end = MoveFromRangeEnd(reader.document, annotation.id, annotation.displaced_by)
        else:
            move_range_end = MoveToRangeEnd(reader.document, annotation.id, annotation.displaced_by)

        revision_type = MoveRevisionType.MoveFrom if isMoveFrom else MoveRevisionType.MoveTo
        move_revision = MoveRevision(revision_type, annotation.author, annotation.date)

        revision = reader.StoryRevisionStack.pop(move_revision)
        if revision is not None:
            reader.add_cross_structure_annotation(move_range_end)

    @staticmethod
    def read_move_range_start(reader: NrxDocumentReaderBase, isMoveFrom: bool) -> None:
        xml_reader = reader.xml_reader

        annotation = NrxAnnotation(xml_reader)
        if not annotation.has_id:
            return

        if isMoveFrom:
            move_range_start = MoveFromRangeStart(reader.document, annotation.id, annotation.author, annotation.name, annotation.date, annotation.displaced_by)
        else:
            move_range_start = MoveToRangeStart(reader.document, annotation.id, annotation.author, annotation.name, annotation.date, annotation.displaced_by)

        if annotation.col_first >= 0 and annotation.col_last >= 0:
            move_range_start.first_column = annotation.col_first
            move_range_start.last_column = annotation.col_last

        reader.add_cross_structure_annotation(move_range_start)

        revision = MoveRevision(MoveRevisionType.MoveFrom if isMoveFrom else MoveRevisionType.MoveTo, annotation.author, annotation.date)
        reader.StoryRevisionStack.push(revision, True)

    @staticmethod
    def read_numbering_change(reader: NrxXmlReader, paraPr: ParaPr) -> None:
        from aspose.words_foss.model.revisions.paragraphnumberrevision import ParagraphNumberRevision

        annotation = NrxAnnotation(reader)

        number_revision = ParagraphNumberRevision()
        number_revision.author = annotation.author
        number_revision.date_time = annotation.date
        # RK Yes, this code is in WmlAnnnotationReader.
        NrxAnnotationReader.read_original(number_revision, annotation.original)
        number_revision.was_numbered = True
        paraPr.number_revision = number_revision

    @staticmethod
    def read_numbering_insertion(reader: NrxXmlReader, paraPr: ParaPr) -> None:
        from aspose.words_foss.model.revisions.paragraphnumberrevision import ParagraphNumberRevision

        annotation = NrxAnnotation(reader)

        number_revision = ParagraphNumberRevision()
        number_revision.author = annotation.author
        number_revision.date_time = annotation.date
        number_revision.is_insertion = True

        paraPr.number_revision = number_revision

    def read_para_pr_revision(self, reader: NrxDocumentReaderBase, paraPr: ParaPr, paragraphBreakRunPr: RunPr) -> None:
        xml_reader = reader.xml_reader
        annotation = NrxAnnotation(xml_reader)
        while xml_reader.read_child("pPrChange"):
            if xml_reader.local_name == "pPr":
                self.__nrx_annotation_reader.read_para_pr(reader, paraPr, paragraphBreakRunPr, annotation)
            else:
                xml_reader.ignore_element()

    def read_revision_core(self, reader: NrxDocumentReaderBase, xmlReader: NrxXmlReader, tagName: str, runPr: RunPr, annotation: NrxAnnotation) -> None:
        from aspose.words_foss.rw.docx.reader import docxreaderfactory

        while xmlReader.read_child(tagName):
            local_name = xmlReader.local_name
            if local_name == "rPr":
                self.__nrx_annotation_reader.read_run_pr(reader, runPr, annotation)
            # WORDSNET-10596 <m:t> element inside <w:del> occurred.
            elif local_name == "t":
                docxreaderfactory.run_reader().read_text(reader, runPr)
            else:
                xmlReader.ignore_element()

    @staticmethod
    def read_row_pr_format_revision(reader: NrxDocumentReaderBase, tablePr: TablePr) -> None:
        DocxAnnotationReader.read_table_pr_format_revision(reader, tablePr, reader.xml_reader.local_name)

    @staticmethod
    def read_run_pr_deletion(reader: NrxXmlReader, runPr: RunPr) -> NrxAnnotation:
        annotation = NrxAnnotation(reader)
        runPr.delete_revision = EditRevision(EditRevisionType.Deletion, annotation.author, annotation.date)
        return annotation

    @staticmethod
    def read_run_pr_insertion(reader: NrxXmlReader, runPr: RunPr) -> NrxAnnotation:
        annotation = NrxAnnotation(reader)
        runPr.insert_revision = EditRevision(EditRevisionType.Insertion, annotation.author, annotation.date)
        return annotation

    @staticmethod
    def read_run_pr_move_from(reader: NrxXmlReader, runPr: RunPr) -> NrxAnnotation:
        annotation = NrxAnnotation(reader)
        runPr.move_from_revision = MoveRevision(MoveRevisionType.MoveFrom, annotation.author, annotation.date)
        return annotation

    @staticmethod
    def read_run_pr_move_to(reader: NrxXmlReader, runPr: RunPr) -> NrxAnnotation:
        annotation = NrxAnnotation(reader)
        runPr.move_to_revision = MoveRevision(MoveRevisionType.MoveTo, annotation.author, annotation.date)
        return annotation

    def read_run_pr_revision(self, reader: NrxDocumentReaderBase, runPr: RunPr) -> None:
        xml_reader = reader.xml_reader
        annotation = NrxAnnotation(xml_reader)
        self.read_revision_core(reader, xml_reader, "rPrChange", runPr, annotation)

    def read_sect_pr_revision(self, reader: NrxDocumentReaderBase, sectPr: SectPr) -> None:
        xml_reader = reader.xml_reader
        annotation = NrxAnnotation(xml_reader)
        while xml_reader.read_child("sectPrChange"):
            if xml_reader.local_name == "sectPr":
                # See comments inside ReadParaPrRevision method.
                #
                # But note, it looks we should not be excluding rsid attributes from collapse here.
                # Probably because rsid section is specified directly on "sectPr", but
                # rsid for paragraph is specified on "p", not on "pPr.
                rev_pr = attrcollectionextension.clone(sectPr)
                sectPr.clear()

                # WORDSNET-25040 Try to copy Word behavior and handle certain revised attributes.
                rev_pr.copy_to(sectPr, sectattr.Orientation)
                rev_pr.copy_to(sectPr, sectattr.PageWidth)
                rev_pr.copy_to(sectPr, sectattr.PageHeight)
                rev_pr.copy_to(sectPr, sectattr.SectionStart)

                rev_pr.copy_to(sectPr, sectattr.ColumnsSpacing)

                self.__sect_pr_reader.read(reader, sectPr)
                rev_pr.collapse(sectPr)
                sectPr.format_revision = FormatRevision(rev_pr, annotation.author, annotation.date)
            else:
                xml_reader.ignore_element()

    @overload
    @staticmethod
    def read_table_pr_format_revision(reader: NrxDocumentReaderBase, tablePr: TablePr, /) -> None: ...

    @overload
    @staticmethod
    def read_table_pr_format_revision(reader: NrxDocumentReaderBase, tablePr: TablePr, parentTag: str, /) -> None: ...

    @staticmethod
    def read_table_pr_format_revision(reader: NrxDocumentReaderBase, tablePr: TablePr, parentTag: str = ..., /) -> None:
        if parentTag is ...:
            parentTag = reader.xml_reader.local_name
        xml_reader = reader.xml_reader
        annotation = NrxAnnotation(xml_reader)

        while xml_reader.read_child(parentTag):
            local_name = xml_reader.local_name
            if local_name == "tblPr" or local_name == "tblPrEx":
                DocxAnnotationReader.read_table_pr_format_revision_core(reader, tablePr, annotation, True)
            elif local_name == "trPr":
                DocxAnnotationReader.read_table_pr_format_revision_core(reader, tablePr, annotation, False)
            else:
                xml_reader.ignore_element()

    @staticmethod
    def read_table_pr_format_revision_core(reader: NrxDocumentReaderBase, tablePr: TablePr, annotation: NrxAnnotation, isTblPr: bool) -> None:
        from aspose.words_foss.rw.docx.reader import docxtableprreader
        from aspose.words_foss.rw.docx.reader import docxrowprreader

        rev_pr = attrcollectionextension.clone(tablePr)

        # WORDSNET-6086 andrnosk: RevPr can already have format revisions from Table, we need to preserve them.
        # That is why we need to accept current revisions and add new revisions to this collection using Collapse method (see below).
        if rev_pr.has_format_revision:
            rev_pr.accept_format_revision()

        # Keep all attributes except revision.
        tablePr.remove(revisionattr.FormatRevision)

        # Read 'w:tblPr', 'w:tblPrEx' or 'w:trPr' element from the specified reader.
        if isTblPr:
            # Dmatv: per WORDSNET-17857, I've changed the logic that decrements FrameLeft/FrameTop.
            # No excessive decrement will happen after reading twice into the same tablePr.
            docxtableprreader.read_tbl_pr(reader, tablePr)
        else:
            docxrowprreader.read(reader, tablePr)

        rev_pr.collapse(tablePr)
        tablePr.format_revision = FormatRevision(rev_pr, annotation.author, annotation.date)