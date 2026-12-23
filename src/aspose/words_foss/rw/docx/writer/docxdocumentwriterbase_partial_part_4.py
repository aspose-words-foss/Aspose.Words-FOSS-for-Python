from __future__ import annotations

from typing import overload

from aspose.words_foss.model.text.comment import Comment
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.run import Run
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.rw.vml import vmlutil
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.fields.nodes.fieldseparator import FieldSeparator
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.text.specialchar import SpecialChar
    from aspose.words_foss.model.document.warninginfo import WarningInfo
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    vmlutil = _lazy_import(globals(), 'vmlutil', 'aspose.words_foss.rw.vml', 'vmlutil')
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    FieldEnd = _lazy_import(globals(), 'FieldEnd', 'aspose.words_foss.model.fields.nodes.fieldend', 'FieldEnd')
    FieldSeparator = _lazy_import(globals(), 'FieldSeparator', 'aspose.words_foss.model.fields.nodes.fieldseparator', 'FieldSeparator')
    FieldStart = _lazy_import(globals(), 'FieldStart', 'aspose.words_foss.model.fields.nodes.fieldstart', 'FieldStart')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    WarningInfo = _lazy_import(globals(), 'WarningInfo', 'aspose.words_foss.model.document.warninginfo', 'WarningInfo')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')


class DocxDocumentWriterBase_partial_part_4:
    @staticmethod
    def can_be_written(comment: Comment) -> bool:
        # WORDSNET-13825 Although comment as direct child of cell is supported in RTF, it cannot be written to docx.
        if comment.parent_node.node_type == NodeType.Cell:
            return False

        return True

    @property
    def current_paragraph_list_label_font_name(self) -> str:
        return None

    @property
    def current_paragraph_list_label_string(self) -> str:
        return None

    def get_diagram_member_name(self, key: int) -> str:
        if self._DocxDocumentWriterBase__diagram_references is None:
            self._DocxDocumentWriterBase__diagram_references = IntToObjDictionary()

            for shape in self.document.get_child_nodes(NodeType.Shape, True):
                name = shape.name
                if name.startswith("_s"):
                    # WORDSNET-7710 The problem occurred because there are two shapes with the same name.
                    # Fixed by checking if name of the shape is already added to DiagramReferences.
                    self._DocxDocumentWriterBase__diagram_references.add(
                        vmlutil.calculate_diagram_hash(name), name)

        return self._DocxDocumentWriterBase__diagram_references[key]

    @property
    def image_href_attribute_name(self) -> str:
        return "r:href"

    @property
    def image_src_attribute_name(self) -> str:
        return "r:id"

    @overload
    def warn(self, warningType: WarningType, description: str, /) -> None: ...
    @overload
    def warn(self, warningType: WarningType, source: WarningSource, description: str, /) -> None: ...
    def warn(self, warningType: WarningType, description: str | WarningSource, description_3: str = ..., /) -> None:
        if description_3 is ...:
            self.warn(warningType, WarningSource.WordML, description)
            return

        source = description
        description = description_3
        if self._DocxDocumentWriterBase__warning_callback is not None:
            self._DocxDocumentWriterBase__warning_callback.warning(
                WarningInfo(warningType, source, description))

    def write_date_short_char_as_field(self, specialChar: SpecialChar) -> None:

        run_pr = specialChar.run_pr

        # 1. Field start.
        fld_type = FieldType.FieldDate
        self.visit_field_start(
            FieldStart(self.document, attrcollectionextension.clone(run_pr), fld_type))

        # 2. Field code.
        date_pattern = formatterpal.get_short_date_pattern_current()
        self._DocxDocumentWriterBase__run_writer.write_inline(
            Run(self.document, 'date \\@ "' + date_pattern + '"',
                attrcollectionextension.clone(run_pr)))

        # 3. Field separator.
        self.visit_field_separator(
            FieldSeparator(self.document,
                           attrcollectionextension.clone(specialChar.run_pr),
                           fld_type))

        # Skip writing of the field result, because looks like Word update it while opening the document.

        # 4. Field end.
        self.visit_field_end(
            FieldEnd(self.document, attrcollectionextension.clone(run_pr), fld_type, True))

    def write_sections(self, sectionsContainer: CompositeNode) -> None:
        node = sectionsContainer.first_child
        while node is not None:
            self.current_section = node
            # RK I'd like to refactor so I can delete this member.
            self._DocxDocumentWriterBase__last_paragraph_of_current_section = \
                self.current_section.body.last_paragraph

            # This writes the main story of the section.
            self.current_section.body.accept(self)

            node = node.next_sibling