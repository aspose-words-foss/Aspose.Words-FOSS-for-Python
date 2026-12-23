from __future__ import annotations
from typing import overload

from aspose.words_foss.model.document.document import Document
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nrx import docxenum
    from aspose.words_foss.rw.docx.reader import docxwebextensionreader
    from aspose.words_foss.model.document import warningstrings
    from aspose.foundation.opcpackaging.opcpackagepart import OpcPackagePart
    from aspose.words_foss.rw.docx.reader.docxdocumentreader import DocxDocumentReader
    from aspose.words_foss.rw.docx.reader.docxxmlreader import DocxXmlReader
    from aspose.words_foss.model.webextensions.taskpane import TaskPane
    from aspose.words_foss.model.webextensions.webextension import WebExtension
else:
    docxenum = _lazy_import(globals(), 'docxenum', 'aspose.words_foss.model.nrx', 'docxenum')
    docxwebextensionreader = _lazy_import(globals(), 'docxwebextensionreader', 'aspose.words_foss.rw.docx.reader', 'docxwebextensionreader')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    TaskPane = _lazy_import(globals(), 'TaskPane', 'aspose.words_foss.model.webextensions.taskpane', 'TaskPane')


class DocxTaskPaneAddinsReader:
    def __init__(self, reader: DocxDocumentReader) -> None:
        self.__document: Document = reader.document
        self.__reader: DocxDocumentReader = reader

    @overload
    @staticmethod
    def read(reader: DocxDocumentReader, /) -> None: ...

    @overload
    @staticmethod
    def read(self) -> None: ...

    @staticmethod
    def read(reader: DocxDocumentReader = ..., /) -> None:
        if isinstance(reader, DocxTaskPaneAddinsReader):
            task_pane_reader = reader
        else:
            task_pane_reader = DocxTaskPaneAddinsReader(reader)
        task_pane_reader.__read_task_panes()

    def __read_task_panes(self) -> None:
        task_panes_reader = self.__reader.switch_to_part_reader_by_rel_type(
            None, self.__reader.rel_types.web_extension_task_panes)
        if task_panes_reader is None:
            return

        task_panes = self.__document.web_extension_task_panes

        while task_panes_reader.read_child("taskpanes"):  # wetp:taskpanes
            if task_panes_reader.local_name == "taskpane":  # wetp:taskpane
                task_pane = self.read_task_pane(task_panes_reader)
                if task_pane is not None:
                    task_panes.add(task_pane)
            else:
                task_panes_reader.ignore_element()

        self.__reader.restore_part_reader()

    def read_task_pane(self, xmlReader: DocxXmlReader) -> TaskPane:
        task_pane = TaskPane()

        while xmlReader.move_to_next_attribute():
            local_name = xmlReader.local_name
            if local_name == "row":
                # Actually it is "unsignedInt" attribute according to spec.
                task_pane.row = xmlReader.value_as_int
            elif local_name == "width":
                task_pane.width = xmlReader.value_as_double
            elif local_name == "locked":
                task_pane.is_locked = xmlReader.value_as_bool
            elif local_name == "visibility":
                task_pane.is_visible = xmlReader.value_as_bool
            elif local_name == "dockstate":
                task_pane.dock_state = docxenum.docx_to_task_pane_dock_state(
                    xmlReader.value.lower())
            # Otherwise do nothing.

        while xmlReader.read_child("taskpane"):  # wetp:taskpane
            if xmlReader.local_name == "webextensionref":
                rel_id = xmlReader.read_attribute("id", "")
                self.read_web_extension_reference(rel_id, xmlReader.part, task_pane.web_extension)
            else:
                # For example "extLst", which may be ignored according to spec.
                xmlReader.ignore_element()

        return task_pane

    def read_web_extension_reference(self, relId: str, part: OpcPackagePart, extension: WebExtension) -> None:
        relationship = part.rels.get_by_id(relId)
        if relationship.is_external:
            self.__reader.warn_unexpected(warningstrings.TaskPaneAddinHasUnexpectedReferenceType)
            return

        docxwebextensionreader.read_web_extension(relId, self.__reader, extension)