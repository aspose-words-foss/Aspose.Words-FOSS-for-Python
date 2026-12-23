from __future__ import annotations
from aspose.words_foss.model.importing.formattingdifferencecalculator_partial_part_1 import FormattingDifferenceCalculator_partial_part_1
from aspose.words_foss.model.importing.formattingdifferencecalculator_partial_part_2 import FormattingDifferenceCalculator_partial_part_2
from typing import cast

from aspose.words_foss.model.formatting import paraattr
from aspose.words_foss.model.fields.nodes.fieldchar import FieldChar
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from aspose.words_foss.model.styles.styletype import StyleType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.styles import styleindex
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.importing.importcontext import ImportContext
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.formatting.paraprexpandflags import ParaPrExpandFlags
    from aspose.words_foss.model.formatting.runprexpandflags import RunPrExpandFlags
    from aspose.words_foss.model.styles.style import Style
else:
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    ParaPrExpandFlags = _lazy_import(globals(), 'ParaPrExpandFlags', 'aspose.words_foss.model.formatting.paraprexpandflags', 'ParaPrExpandFlags')
    RunPrExpandFlags = _lazy_import(globals(), 'RunPrExpandFlags', 'aspose.words_foss.model.formatting.runprexpandflags', 'RunPrExpandFlags')
    Style = _lazy_import(globals(), 'Style', 'aspose.words_foss.model.styles.style', 'Style')


class FormattingDifferenceCalculator(FormattingDifferenceCalculator_partial_part_1, FormattingDifferenceCalculator_partial_part_2):
    __non_collapsible_para_keys: list[int] = [paraattr.RsidP, paraattr.Sys_Alignment97, paraattr.Sys_LeftIndent97, paraattr.Sys_RightIndent97, paraattr.Sys_FirstLineIndent97]
    __revision_attrs: list[int] = [12, 14, 13, 15, 10010]

    def __init__(self, context: ImportContext) -> None:
        self.__fields_count: dict[FieldType, int] = {}
        self.__exp_normal: Style = Style.create(StyleType.Paragraph)
        self.__exp_normal_with_defaults: Style = Style.create(StyleType.Paragraph)
        self.__context: ImportContext = context

        # Prepare frequently used fully expanded attributes.
        style_normal = context.dst_styles.get_by_sti(StyleIdentifier.Normal, False)
        if style_normal is not None:
            run_pr_expand_flags = RunPrExpandFlags.Revised
            # WORDSNET-25741 As we do not collapse attributes in Merger mode,
            # we don't need to expand global defaults.
            if not self.__context.import_format_options.is_merger:
                run_pr_expand_flags |= RunPrExpandFlags.GlobalDefaults

            para_pr_expand_flags = ParaPrExpandFlags.Revised

            self.__exp_normal.run_pr = style_normal.get_expanded_run_pr(run_pr_expand_flags)
            self.__exp_normal.para_pr = style_normal.get_expanded_para_pr(para_pr_expand_flags)

            self.__exp_normal_with_defaults.run_pr = style_normal.get_expanded_run_pr(
                run_pr_expand_flags | RunPrExpandFlags.DocumentDefaults)
            self.__exp_normal_with_defaults.para_pr = style_normal.get_expanded_para_pr(
                para_pr_expand_flags | ParaPrExpandFlags.DocumentDefaults)
        else:
            # Get expanded global defaults.
            self.__exp_normal.run_pr.expand_to(self.__exp_normal.run_pr, True)
            # Paragraph properties in any case used with document defaults. So, there is not a reason to expand
            # paragraph properties for the case which does not consider document defaults.

            # Get expanded global + document defaults. Note, the source document style defaults should be used.
            # WORDSNET-26869 As we do not collapse attributes in Merger mode, we don't need to expand global defaults.
            context.src_styles.default_run_pr.expand_to(
                self.__exp_normal_with_defaults.run_pr, not self.__context.import_format_options.is_merger)

            # WORDSNET-23865 Do not expand global defaults to avoid appearing text frame attributes in the direct formatting.
            context.src_styles.default_para_pr.expand_to(self.__exp_normal_with_defaults.para_pr, False)

            # The Normal style does not exist in a destination document, so it will be either imported from the source
            # document or it will be created from the BuiltIn styles collection. We need to determine this to get
            # correct Normal style properties for expand cache. The most correct way to do this would be to check whether
            # there is any paragraph node for importing. But when this constructor is invoked,
            # mContext.TopmostNode property may not be set yet, so it is not so easy to determine here which types
            # of nodes will be imported. As this is a very rare case, lets postpone this for a while and always
            # use Normal style from a source document.
            style_normal = context.src_styles.get_by_sti(StyleIdentifier.Normal, False)
            if style_normal is not None:
                style_normal.run_pr.expand_to(self.__exp_normal.run_pr, False)

                style_normal.run_pr.expand_to(self.__exp_normal_with_defaults.run_pr, False)
                style_normal.para_pr.expand_to(self.__exp_normal_with_defaults.para_pr, False)

        self.__normal: Style = style_normal

    def get_normal_para_pr(self, flags: ParaPrExpandFlags) -> ParaPr:
        if (flags & ParaPrExpandFlags.DocumentDefaults) != 0:
            return self.__exp_normal_with_defaults.para_pr
        return self.__exp_normal.para_pr

    def is_non_removable_merger_istd(self, istd: int) -> bool:
        if styleindex.is_heading_istd(istd):
            return True

        style = self.__context.src_styles.get_by_sti(StyleIdentifier.ListParagraph, False)
        if style is not None and style.istd == istd:
            return True

        return False

    def visit_node(self, node: Node) -> None:
        node_type = node.node_type
        if node_type == NodeType.FieldStart:
            field_type = cast(FieldChar, node).field_type
            count = self.__fields_count.get(field_type, 0)
            count += 1
            self.__fields_count[field_type] = count
        elif node_type == NodeType.FieldEnd:
            field_type = cast(FieldChar, node).field_type
            count = self.__fields_count.get(field_type, 0)
            count -= 1
            self.__fields_count[field_type] = count