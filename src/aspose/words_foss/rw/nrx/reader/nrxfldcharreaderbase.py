from __future__ import annotations
import base64

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.drawing.shape import Shape
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.revisions.fieldnumberrevision import FieldNumberRevision
    from aspose.words_foss.model.fields.nodes.fieldseparator import FieldSeparator
    from aspose.words_foss.model.fields.fieldseparatorpresence import FieldSeparatorPresence
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.fields.formfields.formfield import FormField
    from aspose.words_foss.model.settings.mswordversion import MsWordVersion
    from aspose.words_foss.rw.nrx.reader.nrxannotation import NrxAnnotation
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.drawing.shapetype import ShapeType
    from aspose.words_foss.model.drawing.wraptype import WrapType
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    FieldEnd = _lazy_import(globals(), 'FieldEnd', 'aspose.words_foss.model.fields.nodes.fieldend', 'FieldEnd')
    FieldNumberRevision = _lazy_import(globals(), 'FieldNumberRevision', 'aspose.words_foss.model.revisions.fieldnumberrevision', 'FieldNumberRevision')
    FieldSeparator = _lazy_import(globals(), 'FieldSeparator', 'aspose.words_foss.model.fields.nodes.fieldseparator', 'FieldSeparator')
    FieldSeparatorPresence = _lazy_import(globals(), 'FieldSeparatorPresence', 'aspose.words_foss.model.fields.fieldseparatorpresence', 'FieldSeparatorPresence')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    FormField = _lazy_import(globals(), 'FormField', 'aspose.words_foss.model.fields.formfields.formfield', 'FormField')
    MsWordVersion = _lazy_import(globals(), 'MsWordVersion', 'aspose.words_foss.model.settings.mswordversion', 'MsWordVersion')
    NrxAnnotation = _lazy_import(globals(), 'NrxAnnotation', 'aspose.words_foss.rw.nrx.reader.nrxannotation', 'NrxAnnotation')
    ShapeType = _lazy_import(globals(), 'ShapeType', 'aspose.words_foss.model.drawing.shapetype', 'ShapeType')
    WrapType = _lazy_import(globals(), 'WrapType', 'aspose.words_foss.model.drawing.wraptype', 'WrapType')


class NrxFldCharReaderBase:
    def read(self, reader: NrxDocumentReaderBase, runPr: RunPr) -> None:
        xml_reader = reader.xml_reader
        is_field_end = False

        # Read attributes.
        while xml_reader.move_to_next_attribute():
            local_name = xml_reader.local_name
            if local_name == "fldCharType":
                value = xml_reader.value
                if value == "begin":
                    NrxFldCharReaderBase.read_field_start(reader, runPr)
                elif value == "separate":
                    NrxFldCharReaderBase.read_field_separator(reader, runPr)
                elif value == "end":
                    is_field_end = True
                else:
                    # Do nothing.
                    pass
            elif local_name == "dirty":
                if len(xml_reader.field_nodes_stack) > 0:
                    field_char = xml_reader.field_nodes_stack[-1]
                    field_char.is_dirty = xml_reader.value_as_bool
            elif local_name == "fldLock":
                if len(xml_reader.field_nodes_stack) > 0:
                    field_char = xml_reader.field_nodes_stack[-1]
                    field_char.is_locked = xml_reader.value_as_bool
            else:
                # Do nothing.
                pass

        # WORDSNET-6774 We should create FieldEnd when all properties FieldEnd are read.
        field_end = NrxFldCharReaderBase.read_field_end(reader, runPr) if is_field_end else None

        # Read child elements.
        while xml_reader.read_child("fldChar"):
            local_name = xml_reader.local_name
            if local_name == "fldData":  # WordML.
                field_data = xml_reader.read_string()

                if reader.is_docx:
                    # Custom Field Data. It should be stored only.
                    # If current field character is not start, field data may be ignored
                    # (§14.9.5 of ISO 29500, Part 4).
                    field_char = xml_reader.field_nodes_stack[-1]
                    if field_char.node_type == NodeType.FieldStart:
                        field_char.field_data = list(base64.b64decode(field_data))
                else:
                    # If 'fldChar' has 'fldData' defined, then we should memorize this data and
                    # use it later, when type of this field will become known to us.
                    xml_reader.FieldData = field_data
            elif local_name == "numberingChange" or local_name == "annotation":
                if field_end is not None:
                    annotation = NrxAnnotation(xml_reader)
                    field_end.number_revision = FieldNumberRevision(
                        annotation.author,
                        annotation.date,
                        annotation.original,
                    )
            else:
                if not self.read_format_specific_attribute(local_name, reader, runPr):
                    xml_reader.ignore_element()

    @staticmethod
    def read_field_data(reader: NrxDocumentReaderBase) -> None:
        field_start = reader.cur_container.get_child(NodeType.FieldStart, 0, False)
        if field_start is not None:
            field_start.field_data = list(base64.b64decode(reader.xml_reader.read_string()))

    @staticmethod
    def read_field_end(reader: NrxDocumentReaderBase, runPr: RunPr) -> FieldEnd:
        from aspose.words_foss.model.fields.nodes.fieldbundle import FieldBundle
        from aspose.words_foss.model.fields import fieldutil

        xml_reader = reader.xml_reader

        field_end = FieldEnd(reader.document, runPr, FieldType.FieldNone, False)
        reader.add_child(field_end)

        # RK Guard against doubled field ends.
        if len(xml_reader.field_nodes_stack) == 0:
            return None

        # Build the field bundle. Field type and whether the field has a separator are set below.
        field = FieldBundle()
        field.end = field_end

        # We might have a field separator.
        if isinstance(xml_reader.field_nodes_stack[-1], FieldSeparator):
            field.separator = xml_reader.field_nodes_stack.pop()

        # WORDSNET-7690 The document contains corrupted field (without FieldStart).
        # We should ignore such fields as MS Word does.
        if len(xml_reader.field_nodes_stack) == 0:
            field.remove_field_nodes()
            return None
        field.start = xml_reader.field_nodes_stack.pop()

        # Now we can determine and set field type.
        field.determine_field_type()

        # Synthesize field separator.
        if (
            field.separator is None
            and fieldutil.get_separator_presence(field.field_type) == FieldSeparatorPresence.Always
        ):
            # At the moment the model assumes that whether the field type has or does not have
            # a separator is determined by the field type. However, in MS Word files, fields
            # that are supposed to have a separator, sometimes do not have it.
            # We synthesize a separator for such fields.
            field.separator = FieldSeparator(reader.document, runPr, field.field_type)
            reader.insert_child_before(reader.cur_container, field.separator, field.end)

        # Update the HasSeparator status of the field end. Hopefully I can get rid of this later.
        field.end.set_has_separator(field.separator is not None)
        field.update_dirty_locked()

        NrxFldCharReaderBase.transform_field(reader, field)

        return field_end

    @staticmethod
    def read_field_separator(reader: NrxDocumentReaderBase, runPr: RunPr) -> None:
        xml_reader = reader.xml_reader

        # RESILIENCY 4503 A DOCPROPERTY field contains two separators. Ignore extra separators.
        if len(xml_reader.field_nodes_stack) > 0 and isinstance(xml_reader.field_nodes_stack[-1], FieldSeparator):
            return

        field_separator = FieldSeparator(reader.document, runPr, FieldType.FieldNone)
        reader.add_child(field_separator)

        xml_reader.field_nodes_stack.append(field_separator)

    @staticmethod
    def read_field_start(reader: NrxDocumentReaderBase, runPr: RunPr) -> None:
        from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart

        field_start = FieldStart(reader.document, runPr, FieldType.FieldNone)
        reader.add_child(field_start)

        reader.xml_reader.field_nodes_stack.append(field_start)

    def read_format_specific_attribute(self, attrName: str, reader: NrxDocumentReaderBase, runPr: RunPr) -> bool:
        raise NotImplementedError

    @staticmethod
    def remove_shape_field(field: "FieldBundle") -> None:
        cur_node = field.start
        while cur_node is not field.end.next_sibling:
            next_node = cur_node.next_sibling

            node_type = cur_node.node_type
            if node_type == NodeType.Shape or node_type == NodeType.GroupShape:
                # Do nothing, since the purpose of this loop is to keep the shape node.
                pass
            else:
                cur_node.remove()

            cur_node = next_node

    @staticmethod
    def transform_field(reader: NrxDocumentReaderBase, field: "FieldBundle") -> None:
        field_type = field.start.field_type
        if field_type in (FieldType.FieldFormTextInput, FieldType.FieldFormCheckBox, FieldType.FieldFormDropDown):
            NrxFldCharReaderBase.transform_form_field(reader, field)
        elif field_type in (FieldType.FieldIncludePicture, FieldType.FieldImport):
            if not reader.load_options.preserve_include_picture_field:
                NrxFldCharReaderBase.transform_include_picture_field(reader, field)
        elif field_type == FieldType.FieldEquation:
            from aspose.words_foss.model.validation.rubyconverter import RubyConverter

            RubyConverter.transform_equation(field)
        else:
            # Do nothing.
            pass

    @staticmethod
    def transform_form_field(reader: NrxDocumentReaderBase, field: "FieldBundle") -> None:
        is_docx = reader.is_docx
        xml_reader = reader.xml_reader

        # Get current FormFieldPr (the first one from stack).
        current_form_field_pr = xml_reader.current_form_field_pr

        # If there was no FfData, just leave the field in the document without creating a form field.
        if (current_form_field_pr is None and is_docx) or (xml_reader.FieldData is None and not is_docx):
            return

        # RK We are creating a new node and need a set of run properties.
        # Lets get a clone of run properties from the field start.
        run_pr = attrcollectionextension.clone(field.start.run_pr)
        form_field_pr = current_form_field_pr

        if (
            not is_docx
            and field.field_type == FieldType.FieldFormCheckBox
            and reader.load_options.msw_version > MsWordVersion.Word2013
        ):
            form_field_pr.check_box_default = form_field_pr.check_box_default & xml_reader.FieldData.endswith("\r\n")

        form_field = FormField(reader.document, form_field_pr, run_pr)
        field_code_end = field.field_code_end
        reader.insert_child_before(field_code_end.parent_node, form_field, field_code_end)

        if current_form_field_pr is not None:
            xml_reader.pop_form_field_pr()

    @staticmethod
    def transform_include_picture_field(reader: NrxDocumentReaderBase, field: "FieldBundle") -> None:

        # The shape must be right after the field separator, but access it with care.
        node_after_separator = field.separator.next_sibling

        # WORDSNET-19296 Invalid INCLUDEPICTURE field.
        # This case is similar to FieldEnd occurred.
        node_type = (
            node_after_separator.node_type
            if node_after_separator is not None
            else NodeType.FieldEnd
        )

        shape = None
        if node_type == NodeType.Shape:
            # This is what's expected.
            shape = node_after_separator
        elif node_type == NodeType.GroupShape:

            # WORDSNET-1325 We got group shape followed by shape. Strange, but happens.
            # Actually, used in the document as an image map. Not sure if this is what MS Word does.
            shape = node_after_separator.next_sibling
        elif node_type == NodeType.FieldEnd:
            # RESILIENCY C:\GoogleProof\Doc\arabic\4030.doc
            # This document has INCLUDEPICTURE field but no shape. We have to synthesize the shape.
            shape = Shape(reader.document, ShapeType.Image)
            shape.width = 1.0
            shape.height = 1.0
            shape.wrap_type = WrapType.Inline
            reader.insert_child_after(field.separator.parent_node, shape, field.separator)
        elif node_type == NodeType.BookmarkStart:

            # RESILIENCY WORDSNET-3119 Bookmark start is inside the field result, just before the shape node.
            shape = node_after_separator.next_sibling_of_type(NodeType.Shape)
            # We also move the bookmark start out of the field to be before the field.
            bmk_start = node_after_separator
            reader.insert_child_before(field.start.parent_node, bmk_start, field.start)
        else:
            # DV An exception used to be thrown here. However, I don't think this is correct. INCLUDEPICTURE,
            # like any other field, may have any result content, including an error message. Just leave such
            # field as is without transforming.
            return


        # RESILIENCY WORDSNET-3119 All images included with an INCLUDEPICTURE field are supposed to be inline,
        # but apparently in one document is not like this, we correct it.
        # WORDSNET-11613 Don't do it for shapes behind text.
        if not shape.behind_text:
            shape.wrap_type = WrapType.Inline

        # WORDSNET-1310 When an image is included inside an INCLUDEPICTURE field, its blip name type in Escher
        # does not have the link flag set, therefore it is treated by the escher reader as non linked.
        # We have to correct it here.
        if not shape.image_data.is_link:
            from aspose.words_foss.model.fields.fieldcode.fieldcodeincludepicture import FieldCodeIncludePicture

            field_code = FieldCodeIncludePicture.parse(field)
            shape.image_data.source_full_name = field_code.source_full_name

        NrxFldCharReaderBase.remove_shape_field(field)