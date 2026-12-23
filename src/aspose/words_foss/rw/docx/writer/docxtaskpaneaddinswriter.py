from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.nrx.docxcontenttype import WebExtensionTaskPanes
from aspose.words_foss.model.nrx.docxnamespace import DocxNamespace
from aspose.words_foss.model.nrx.docxnamespaces import DocxNamespaces
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nrx.docxenum import task_pane_dock_state_to_docx
    from aspose.words_foss.rw.docx.writer.docxwebextensionwriter import DocxWebExtensionWriter
else:
    task_pane_dock_state_to_docx = _lazy_import(globals(), 'task_pane_dock_state_to_docx', 'aspose.words_foss.model.nrx.docxenum', 'task_pane_dock_state_to_docx')
    DocxWebExtensionWriter = _lazy_import(globals(), 'DocxWebExtensionWriter', 'aspose.words_foss.rw.docx.writer.docxwebextensionwriter', 'DocxWebExtensionWriter')

if TYPE_CHECKING:
    from aspose.words_foss.rw.nrx.writer.docxbuilder import DocxBuilder
    from aspose.words_foss.rw.docx.writer.docxdocumentwriter import DocxDocumentWriter
    from aspose.words_foss.model.webextensions.taskpane import TaskPane
    from aspose.words_foss.model.webextensions.collections.taskpanecollection import TaskPaneCollection


def write(writer: DocxDocumentWriter) -> None:
    task_panes = writer.document.web_extension_task_panes
    if task_panes.count == 0:
        return

    write_task_panes(writer, task_panes)


def write_task_pane(builder: DocxBuilder, taskPane: TaskPane, relToWebExtension: str) -> None:
    taks_pane_element = "wetp:taskpane"
    builder.start_element(taks_pane_element)

    builder.write_attribute("dockstate", task_pane_dock_state_to_docx(taskPane.dock_state))
    builder.write_attribute_if_true("locked", taskPane.is_locked)
    builder.write_attribute("visibility", taskPane.is_visible)
    builder.write_attribute("width", taskPane.width)
    builder.write_attribute("row", taskPane.row)

    is_strict = builder.ooxml_compliance == OoxmlComplianceCore.IsoStrict
    builder.write_element_with_attributes(
        "wetp:webextensionref",
        "xmlns:r", DocxNamespaces.get_namespace(DocxNamespace.Relationships, is_strict),
        "r:id", relToWebExtension)

    builder.end_element(taks_pane_element)


def write_task_panes(writer: DocxDocumentWriter, taskPanes: TaskPaneCollection) -> None:
    # Prepare appropriate package part.
    builder, rel_id = writer.create_child_part_and_builder(
        None, "/word/webextensions/taskpanes.xml",
        WebExtensionTaskPanes, writer.rel_types.web_extension_task_panes)
    writer.push_builder(builder)

    # Write task panes.
    builder.start_document("wetp:taskpanes")
    builder.write_attribute_string(
        "xmlns:wetp",
        "http://schemas.microsoft.com/office/webextensions/taskpanes/2010/11")

    for task_pane in taskPanes:
        rel_id = DocxWebExtensionWriter.write(writer, builder.part, task_pane.web_extension)
        write_task_pane(builder, task_pane, rel_id)

    builder.end_document()
    writer.pop_builder()