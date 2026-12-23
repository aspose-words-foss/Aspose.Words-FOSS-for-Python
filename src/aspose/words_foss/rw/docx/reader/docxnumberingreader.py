from __future__ import annotations
from aspose.words_foss.rw.docx.reader.docxnumberingreader_partial_part_1 import DocxNumberingReader_partial_part_1
from typing import TYPE_CHECKING

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.drawing.shape import Shape
from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_numbering
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.nrx.reader.inrxvmlreader import INrxVmlReader
    from aspose.words_foss.model.lists.listlevel import ListLevel
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
    from aspose.words_foss.model.nrx import docxenum
    from aspose.words_foss.rw.docx import docxnumberingenum
    from aspose.words_foss.model.nrx import nrxxmlutil
    from aspose.words_foss.model.styles import styleindex
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    NumberStyle = _lazy_import(globals(), 'NumberStyle', 'aspose.words_foss.model.numbering.numberstyle', 'NumberStyle')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')
    docxenum = _lazy_import(globals(), 'docxenum', 'aspose.words_foss.model.nrx', 'docxenum')
    docxnumberingenum = _lazy_import(globals(), 'docxnumberingenum', 'aspose.words_foss.rw.docx', 'docxnumberingenum')
    nrxxmlutil = _lazy_import(globals(), 'nrxxmlutil', 'aspose.words_foss.model.nrx', 'nrxxmlutil')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')

if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.rw.docx.reader.docxparaprreader import DocxParaPrReader
    from aspose.words_foss.rw.docx.reader.docxrunprreader import DocxRunPrReader


class DocxNumberingReader(DocxNumberingReader_partial_part_1):
    def __init__(self, paraPrReader: "DocxParaPrReader", runPrReader: "DocxRunPrReader", vmlReader: INrxVmlReader) -> None:
        self.__para_pr_reader: "DocxParaPrReader" = paraPrReader
        self.__run_pr_reader: "DocxRunPrReader" = runPrReader
        self.__vml_reader: INrxVmlReader = vmlReader
        self.__is_level_start_read: bool = False

    def read_alternate_content(self, level: ListLevel, reader: "DocxDocumentReaderBase") -> None:
        xml_reader = reader.xml_reader
        choice_was_read = False

        while xml_reader.read_child("AlternateContent"):
            # Choice and Fallback, are used to provide alternates for specified content.
            name = xml_reader.local_name
            if name == "Choice":
                choice_was_read = self.read_choice(level, reader)
            elif name == "Fallback":
                if not choice_was_read:
                    self.read_level_children(level, reader)
                else:
                    xml_reader.ignore_element_no_warn()
            else:
                xml_reader.ignore_element(WarningType.UnexpectedContent, WarningSource.Docx, xml_reader.local_name)

    def read_choice(self, level: ListLevel, reader: "DocxDocumentReaderBase") -> bool:
        from aspose.words_foss.rw.nrx.reader.nrxrunreaderbase import NrxRunReaderBase

        choice_matched = False
        xml_reader = reader.xml_reader

        while xml_reader.move_to_next_attribute():
            name = xml_reader.local_name
            if name == "Requires":
                # The Requires attribute specifies a set of space-delimited namespaces that must be
                # understood in order to select that choice.
                prefix = xml_reader.value
                choice_matched = stringutil.has_chars(prefix) and NrxRunReaderBase.is_allowed_choice_requirement(
                    xml_reader.lookup_namespace(prefix))
            else:
                xml_reader.warn(WarningType.UnexpectedContent, WarningSource.Docx, xml_reader.local_name)
        xml_reader.move_to_element()

        if choice_matched:
            self.read_level_children(level, reader)
        else:
            xml_reader.ignore_element()

        return choice_matched

    def read_level_children(self, level: ListLevel, reader: "DocxDocumentReaderBase") -> None:
        if _fast_paths.ENABLED:
            if _fast_numbering.read_level_children(self, level, reader) is not _fast_paths.DECLINED:
                return
        self._read_level_children_port(level, reader)

    def _read_level_children_port(self, level: ListLevel, reader: "DocxDocumentReaderBase") -> None:
        xml_reader = reader.xml_reader
        compliance_info = reader.compliance_info
        tag_name = xml_reader.local_name

        self.__is_level_start_read = False
        while xml_reader.read_child(tag_name):
            name = xml_reader.local_name
            if name == "start":
                level.set_start_at_safe(xml_reader.read_int_val())
                self.__is_level_start_read = True
            elif name == "numFmt":
                level.number_style = docxenum.docx_to_number_style(xml_reader.read_val())
                if level.number_style == NumberStyle.Custom:
                    level.custom_number_style = xml_reader.read_attribute("format", "")
            elif name == "lvlRestart":
                # The value is 1-based in WordML but 0 based in the model.
                level.set_restart_after_level_safe(xml_reader.read_int_val() - 1)
            elif name == "pStyle":
                level.para_style_istd = reader.resolve_style_id_to_istd(xml_reader.read_val(), styleindex.Nil)
            elif name == "isLgl":
                level.is_legal = xml_reader.read_bool_val()
            elif name == "suff":
                level.trailing_character = docxnumberingenum.docx_to_list_trailing_character(
                    xml_reader.read_val())
            elif name == "lvlText":
                while xml_reader.move_to_next_attribute():
                    attr_name = xml_reader.local_name
                    if attr_name == "val":
                        level.set_number_format_safe(nrxxmlutil.xml_to_list_level(xml_reader.value))
                    elif attr_name == "null":
                        if xml_reader.value_as_bool:
                            level.set_number_format_safe("")
                    else:
                        # Do nothing.
                        pass
            elif name == "lvlPicBulletId":
                level.picture_bullet_id = xml_reader.read_int_val()

                # Translate picture bullet ids to zero base.
                translation = reader.picture_bullet_translation
                bullet_id = level.picture_bullet_id
                translated_id = translation.index(bullet_id) if bullet_id in translation else -1
                if translated_id >= 0:
                    level.picture_bullet_id = translated_id
            elif name == "legacy":
                while xml_reader.move_to_next_attribute():
                    attr_name = xml_reader.local_name
                    if attr_name == "legacy":
                        level.legacy = xml_reader.value_as_bool
                    elif attr_name == "legacySpace":
                        level.legacy_space = xml_reader.get_value_as_twips(compliance_info)
                    elif attr_name == "legacyIndent":
                        level.legacy_indent = xml_reader.get_value_as_twips(compliance_info)
                    else:
                        pass
            elif name == "lvlJc":
                level.alignment = docxnumberingenum.docx_to_list_level_alignment(
                    xml_reader.read_val(), compliance_info)
            elif name == "pPr":
                self.__para_pr_reader.read(reader, level.para_pr, level.run_pr)
            elif name == "rPr":
                self.__run_pr_reader.read(reader, level.run_pr)
            elif name == "AlternateContent":
                self.read_alternate_content(level, reader)
            else:
                xml_reader.ignore_element()

    def read_shapes(self, reader: "DocxDocumentReaderBase") -> list[ShapeBase]:
        xml_reader = reader.xml_reader
        tag_name = xml_reader.local_name
        shapes: list[ShapeBase] = []

        while xml_reader.read_child(tag_name):
            name = xml_reader.local_name
            if name == "pict":
                if self.__vml_reader is None:
                    xml_reader.ignore_element()
                else:
                    shapes.extend(self.__vml_reader.read(reader))
            elif name == "AlternateContent":
                from aspose.words_foss.rw.docx.reader import docxreaderfactory

                tmp_container = Paragraph(reader.document)
                reader.add_and_push_container(tmp_container)

                docxreaderfactory.run_reader().read_alternate_content(reader, RunPr())

                reader.pop_container(NodeType.Paragraph)
                for node in tmp_container.get_child_nodes(NodeType.Any, False):
                    shape = node if isinstance(node, Shape) else None
                    if shape is not None:
                        node.remove()
                        shapes.append(shape)
                tmp_container.remove()
            elif name == "drawing":
                shape = reader.read_drawing(RunPr())
                # shape is inserting into document during reading
                reader.document.remove_child(shape)
                shapes.append(shape)
            else:
                xml_reader.ignore_element()

        return shapes