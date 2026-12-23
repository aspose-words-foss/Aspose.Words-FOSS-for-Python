from __future__ import annotations
from aspose.words_foss.model.fields.format.resultformat.ifieldresultformatapplier import IFieldResultFormatApplier
from aspose.words_foss.model.fields.format.resultformat.ifieldresultformatprovider import IFieldResultFormatProvider
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.run import Run
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.fields.format.resultformat.charformat.charformatapplier import CharFormatApplier
    from aspose.words_foss.model.fields.format.resultformat.charformat.defaultformatapplier import DefaultFormatApplier
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.format.generalformat import GeneralFormat
    from aspose.words_foss.model.text.inline import Inline
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    CharFormatApplier = _lazy_import(globals(), 'CharFormatApplier', 'aspose.words_foss.model.fields.format.resultformat.charformat.charformatapplier', 'CharFormatApplier')
    DefaultFormatApplier = _lazy_import(globals(), 'DefaultFormatApplier', 'aspose.words_foss.model.fields.format.resultformat.charformat.defaultformatapplier', 'DefaultFormatApplier')
    GeneralFormat = _lazy_import(globals(), 'GeneralFormat', 'aspose.words_foss.model.fields.format.generalformat', 'GeneralFormat')


class CharFormatProvider(IFieldResultFormatProvider):

    def __init__(self, field: Field) -> None:
        self.__field: Field = field

    def get_format_applier(self) -> IFieldResultFormatApplier:
        source_node = self.get_source_node()

        if source_node is None:
            return CharFormatProvider.DoNothingFieldResultFormatApplier.Instance

        # WORDSNET-13464 The CHARFORMAT formatting is similar to default formatting, but is not equal to.
        if self.__field.format.general_formats.has_format(GeneralFormat.CharFormat):
            return CharFormatApplier(source_node)
        return DefaultFormatApplier(source_node)

    def get_source_node(self) -> Inline:
        allow_hidden = self.__field.start.is_hidden_or_deleted
        for node in self.__field.get_field_code_range():
            if node.node_type == NodeType.Run:
                run: Run = node

                if run.is_hidden_or_deleted and not allow_hidden:
                    continue

                # Leading spacing is not taken into account.
                if not stringutil.contains_only_spaces(run.text):
                    return run

        # I have never seen fields without field code but should it happen, let's take formatting from the separator.
        return self.__field.separator

    class DoNothingFieldResultFormatApplier(IFieldResultFormatApplier):
        Instance: IFieldResultFormatApplier

        def __init__(self) -> None:
            pass

        def apply_format(self, result: NodeRange) -> None:
            # Do nothing.
            pass

    DoNothingFieldResultFormatApplier.Instance = DoNothingFieldResultFormatApplier()