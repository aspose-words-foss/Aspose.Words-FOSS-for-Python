from __future__ import annotations
from aspose.words_foss.model.fields.format.resultformat.ifieldresultformatprovider import IFieldResultFormatProvider
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields import fieldutil
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.fieldseparatorpresence import FieldSeparatorPresence
    from aspose.words_foss.model.fields.format.resultformat.ifieldresultformatapplier import IFieldResultFormatApplier
    from aspose.words_foss.model.fields.format.resultformat.mergeformat.imageresultfieldmergeformatapplier import ImageResultFieldMergeFormatApplier
    from aspose.words_foss.model.text.inline import Inline
    from aspose.words_foss.model.fields.format.resultformat.mergeformat.mergeformatapplier import MergeFormatApplier
else:
    fieldutil = _lazy_import(globals(), 'fieldutil', 'aspose.words_foss.model.fields', 'fieldutil')
    FieldSeparatorPresence = _lazy_import(globals(), 'FieldSeparatorPresence', 'aspose.words_foss.model.fields.fieldseparatorpresence', 'FieldSeparatorPresence')
    ImageResultFieldMergeFormatApplier = _lazy_import(globals(), 'ImageResultFieldMergeFormatApplier', 'aspose.words_foss.model.fields.format.resultformat.mergeformat.imageresultfieldmergeformatapplier', 'ImageResultFieldMergeFormatApplier')
    Inline = _lazy_import(globals(), 'Inline', 'aspose.words_foss.model.text.inline', 'Inline')
    MergeFormatApplier = _lazy_import(globals(), 'MergeFormatApplier', 'aspose.words_foss.model.fields.format.resultformat.mergeformat.mergeformatapplier', 'MergeFormatApplier')


class MergeFormatProvider(IFieldResultFormatProvider):
    def __init__(self, field: Field) -> None:
        self.__field: Field = field

    def get_format_applier(self) -> IFieldResultFormatApplier:
        if fieldutil.get_separator_presence(self.__field.type_) != FieldSeparatorPresence.Never:
            self.__field.ensure_separator(True)

            # WORDSNET-11595 The INCLUDEPICTURE field applies MERGEFORMAT switch in own way.
            if fieldutil.is_image_field_result(self.__field.type_):
                return ImageResultFieldMergeFormatApplier(self.__field.old_result_nodes)

            return MergeFormatApplier(
                self.__field.old_result_nodes,
                self.__field.old_result_start_paragraph,
                self.__field.old_result_end_paragraph,
            )
        else:
            return None

    def get_source_node(self) -> Inline:
        for node in self.__field.get_field_result_range():
            if node.node_type == NodeType.Run:
                # WORDSNET-4384 Skip merge field opening bracket as it might be in different
                # formatting from what the user wants (especially when using embedded fonts).
                # WORDSNET-4384 Cancelled, as this is the way MS Word does it.
                return node

        # Maybe we should traverse it from the very start of the paragraph?
        # E.g. we could consider only runs. This could handle only some weird cases where two
        # fields go adjascent and field end of the first field has improper formatting.
        prev_inline = self.__field.start.previous_sibling
        if isinstance(prev_inline, Inline):
            return prev_inline

        # The field has no result or no runs, there is no previous node. Lets return properties of the field end.
        return self.__field.end