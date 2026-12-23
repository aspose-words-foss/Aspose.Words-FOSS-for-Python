from __future__ import annotations
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.rw.nrx.reader.nrxhyperlinkreaderbase import NrxHyperlinkReaderBase
from aspose.words_foss.model.text.run import Run
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.base import uriutil
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.fields.fieldcode.fieldcodehyperlink import FieldCodeHyperlink
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.fields.nodes.fieldseparator import FieldSeparator
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    uriutil = _lazy_import(globals(), 'uriutil', 'aspose.foundation.base', 'uriutil')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    FieldCodeHyperlink = _lazy_import(globals(), 'FieldCodeHyperlink', 'aspose.words_foss.model.fields.fieldcode.fieldcodehyperlink', 'FieldCodeHyperlink')
    FieldEnd = _lazy_import(globals(), 'FieldEnd', 'aspose.words_foss.model.fields.nodes.fieldend', 'FieldEnd')
    FieldSeparator = _lazy_import(globals(), 'FieldSeparator', 'aspose.words_foss.model.fields.nodes.fieldseparator', 'FieldSeparator')
    FieldStart = _lazy_import(globals(), 'FieldStart', 'aspose.words_foss.model.fields.nodes.fieldstart', 'FieldStart')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    ShapeBase = _lazy_import(globals(), 'ShapeBase', 'aspose.words_foss.model.drawing.shapebase', 'ShapeBase')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class DocxHyperlinkReader(NrxHyperlinkReaderBase):
    def read(self, reader: NrxDocumentReaderBase) -> None:
        # Firstly, read hyperlink attributes.
        bookmark = ""
        dest = ""
        target_frame = ""
        tooltip = ""
        doc_location = ""
        history = False

        xml_reader = reader.xml_reader

        while xml_reader.move_to_next_attribute():
            name = xml_reader.local_name
            if name == "anchor":
                # Specifies the name of a bookmark.
                bookmark = xml_reader.value
            elif name == "docLocation":
                doc_location = xml_reader.value
            elif name == "history":
                history = xml_reader.value_as_bool
            elif name == "id":
                # Specifies the ID of the relationship whose target shall be used as the target.
                dest = reader.get_relationship_target(xml_reader.value)
            elif name == "tgtFrame":
                target_frame = xml_reader.value
            elif name == "tooltip":
                tooltip = xml_reader.value
            else:
                # We don't know this attribute. Skip it.
                xml_reader.warn(WarningType.MinorFormattingLoss, WarningSource.Docx, xml_reader.local_name)

        # Remember the last insertion point so we can insert the HYPERLINK field here if needed.
        last_node_before_hyperlink = reader.cur_container.last_child

        # In DOCX we have a hyperlink element, but in the model we either have a
        # HYPERLINK field or shape properties. To figure out what to do, we need
        # to read the contents of the hyperlink element first.
        self.read_children(reader)

        last_child = reader.cur_container.last_child
        # WORDSNET-25908 Check that shape is only child.
        if isinstance(last_child, ShapeBase) and last_child.previous_sibling is last_node_before_hyperlink:
            shape = last_child
            # The hyperlinked node is a shape, the hyperlink is stored as attributes of the shape.
            shape.set_shape_attr_internal(shapeattr.HyperlinkAddress, uriutil.append_sub_address(dest, bookmark))

            if stringutil.has_chars(target_frame):
                shape.set_shape_attr_internal(shapeattr.HyperlinkTarget, target_frame)

            if stringutil.has_chars(tooltip):
                shape.set_shape_attr_internal(shapeattr.ScreenTip, tooltip)
        else:
            # The hyperlinked nodes are runs etc. The hyperlink must be turned into a field.
            field_start = FieldStart(reader.document, RunPr(), FieldType.FieldHyperlink)
            reader.insert_child_after(reader.cur_container, field_start, last_node_before_hyperlink)

            field_code = FieldCodeHyperlink(
                dest,
                bookmark,
                tooltip,
                target_frame,
                doc_location,
                not history,
            )
            field_code.normalize_address_and_sub_address()
            field_code_run = Run(reader.document, field_code.to_field_code_string())

            reader.insert_child_after(reader.cur_container, field_code_run, field_start)

            field_separator = FieldSeparator(reader.document, RunPr(), FieldType.FieldHyperlink)
            reader.insert_child_after(reader.cur_container, field_separator, field_code_run)

            field_end = FieldEnd(reader.document, RunPr(), FieldType.FieldHyperlink, True)
            reader.add_child(field_end)

            # WORDSNET-16965 Mimic MSW, fieldCode run receives runPr.
            if last_child is not None and last_child.node_type == NodeType.Run:
                run_pr = last_child.run_pr

                # WORDSNET-28099 Only Hidden attribute is copied to field code.
                run_pr.expand_to_inclusive(field_code_run.run_pr, fontattr.Hidden)

                run_pr.expand_to_inclusive(field_start.run_pr, fontattr.Hidden)
                run_pr.expand_to_inclusive(field_separator.run_pr, fontattr.Hidden)
                run_pr.expand_to_inclusive(field_end.run_pr, fontattr.Hidden)