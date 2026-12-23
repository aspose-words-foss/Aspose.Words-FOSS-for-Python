from __future__ import annotations
from aspose.words_foss.model.text.run import Run
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.fields import fieldtype
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.fields.nodes.fieldseparator import FieldSeparator
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.text.runpr import RunPr
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    fieldtype = _lazy_import(globals(), 'fieldtype', 'aspose.words_foss.model.fields', 'fieldtype')
    FieldEnd = _lazy_import(globals(), 'FieldEnd', 'aspose.words_foss.model.fields.nodes.fieldend', 'FieldEnd')
    FieldSeparator = _lazy_import(globals(), 'FieldSeparator', 'aspose.words_foss.model.fields.nodes.fieldseparator', 'FieldSeparator')
    FieldStart = _lazy_import(globals(), 'FieldStart', 'aspose.words_foss.model.fields.nodes.fieldstart', 'FieldStart')


def create_field_by_type(doc: DocumentBase, runPr: RunPr, fieldType: FieldType, data: str) -> list[Node]:
    return [
        FieldStart(doc, attrcollectionextension.clone(runPr), fieldType),
        Run(doc, data, attrcollectionextension.clone(runPr)),
        FieldSeparator(doc, attrcollectionextension.clone(runPr), fieldType, None),
        Run(doc, "XXX", attrcollectionextension.clone(runPr)),
        FieldEnd(doc, attrcollectionextension.clone(runPr), fieldType, True),
    ]


def create_page_field(doc: DocumentBase, runPr: RunPr) -> list[Node]:
    return create_field_by_type(doc, runPr, fieldtype.FieldType.FieldPage, "PAGE")