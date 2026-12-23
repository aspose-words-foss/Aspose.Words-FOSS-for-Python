from __future__ import annotations
from aspose.words_foss.model.footnotes.footnote import Footnote
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections import dictionaryextension
    from aspose.foundation.common import formatterpal
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.model.loading.documentrecoverymode import DocumentRecoveryMode
    from aspose.words_foss.model.footnotes.footnoteseparator import FootnoteSeparator
    from aspose.words_foss.model.footnotes.footnoteseparatortype import FootnoteSeparatorType
    from aspose.words_foss.model.footnotes.footnotetype import FootnoteType
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
    from aspose.words_foss.model.nrx import docxenum
    from aspose.words_foss.rw.docx.reader import docxreaderfactory
    from aspose.words_foss.model.document import warningstrings
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    DocumentRecoveryMode = _lazy_import(globals(), 'DocumentRecoveryMode', 'aspose.words_foss.model.loading.documentrecoverymode', 'DocumentRecoveryMode')
    FootnoteSeparator = _lazy_import(globals(), 'FootnoteSeparator', 'aspose.words_foss.model.footnotes.footnoteseparator', 'FootnoteSeparator')
    FootnoteSeparatorType = _lazy_import(globals(), 'FootnoteSeparatorType', 'aspose.words_foss.model.footnotes.footnoteseparatortype', 'FootnoteSeparatorType')
    FootnoteType = _lazy_import(globals(), 'FootnoteType', 'aspose.words_foss.model.footnotes.footnotetype', 'FootnoteType')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')
    docxenum = _lazy_import(globals(), 'docxenum', 'aspose.words_foss.model.nrx', 'docxenum')
    docxreaderfactory = _lazy_import(globals(), 'docxreaderfactory', 'aspose.words_foss.rw.docx.reader', 'docxreaderfactory')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')


class DocxFootnotesReader:
    def __init__(self, reader: DocxDocumentReaderBase) -> None:
        self.__reader: DocxDocumentReaderBase = reader
        self.__endnote_by_id_table: dict[int, list[Footnote]] = {}
        self.__footnote_by_id_table: dict[int, list[Footnote]] = {}
        self.read(FootnoteType.Footnote)
        self.read(FootnoteType.Endnote)

    def get_footnote_by_id(self, footnoteType: FootnoteType, id: int) -> Footnote:
        if footnoteType == FootnoteType.Endnote:
            footnote_list = dictionaryextension.get_value_or_null(self.__endnote_by_id_table, id)
        elif footnoteType == FootnoteType.Footnote:
            footnote_list = dictionaryextension.get_value_or_null(self.__footnote_by_id_table, id)
        else:
            raise InvalidOperationException("Unknown footnote type.")

        if footnote_list is None:
            return None

        last_footnote = None
        for footnote in footnote_list:
            last_footnote = footnote

            if footnote.parent_node is None:
                return footnote

        self.__reader.warn(
            WarningType.DataLoss,
            WarningSource.Docx,
            warningstrings.FootnoteWithSeveralReferences.format(id))

        if self.__reader.load_options.recovery_mode == DocumentRecoveryMode.TryRecover:
            # Returns footnotes with empty content. This is MS Word behavior.
            return last_footnote.clone(False) if last_footnote is not None else None

        raise InvalidOperationException(
            warningstrings.FootnoteWithSeveralReferences.format(id))

    def read(self, footnoteType: FootnoteType) -> None:
        # Select appropriate values to read either footnotes or endnotes.
        if footnoteType == FootnoteType.Footnote:
            rel_type = self.__reader.rel_types.footnotes
            element_name = "footnote"
            dictionary = self.__footnote_by_id_table
            is_endnote = False
        elif footnoteType == FootnoteType.Endnote:
            rel_type = self.__reader.rel_types.endnotes
            element_name = "endnote"
            dictionary = self.__endnote_by_id_table
            is_endnote = True
        else:
            raise InvalidOperationException("Unknown footnote type.")

        xml_reader = self.__reader.switch_to_part_reader_by_rel_type(rel_type)
        if xml_reader is None:
            return

        xml_reader.move_to_element()
        tag_name = xml_reader.local_name
        while xml_reader.read_child(tag_name):
            if xml_reader.local_name == element_name:
                # Read attributes.
                is_normal_separator_type = True
                separator_type = FootnoteSeparatorType.FootnoteSeparator
                id_str = None
                while xml_reader.move_to_next_attribute():
                    attribute_name = xml_reader.local_name
                    if attribute_name == "type":
                        separator_type = docxenum.docx_to_footnote_separator_type(
                            xml_reader.value, is_endnote)
                        is_normal_separator_type = (xml_reader.value == "normal")
                    elif attribute_name == "id":
                        id_str = xml_reader.value
                    else:
                        xml_reader.warn(
                            WarningType.UnexpectedContent,
                            WarningSource.Docx,
                            warningstrings.UnexpectedTagOrAttribute.format(attribute_name))

                # Ignore footnotes without an id.
                if id_str is None or not stringutil.has_chars(id_str):
                    continue

                if is_normal_separator_type:
                    # Read the footnote and add to the hashtable for later insertion into the model.
                    footnote = Footnote(self.__reader.document, footnoteType)
                    docxreaderfactory.story_reader().read(self.__reader, footnote)

                    # MS Word correctly processes documents that have several footnotes with same ID. Do the same.
                    id = formatterpal.xml_to_int(id_str)
                    if id in dictionary:
                        dictionary[id].append(footnote)
                    else:
                        footnote_list = [footnote]
                        dictionary[id] = footnote_list
                else:
                    # Read a footnote separator.
                    separator = FootnoteSeparator(self.__reader.document, separator_type)
                    docxreaderfactory.story_reader().read(self.__reader, separator)
                    # It is not ideal, but we don't follow the relationship from the source
                    # and add separator to the document straight away,
                    self.__reader.document.footnote_separators.add(separator)
            else:
                xml_reader.ignore_element()

        self.__reader.restore_part_reader()