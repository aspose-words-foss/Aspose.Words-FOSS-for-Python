from __future__ import annotations

from typing import overload

from aspose.words_foss.model.lists.list import List
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.drawing.shape import Shape
from aspose.words_foss.model.styles.styletype import StyleType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.nodes import nodeutil
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.styles import styleindex
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.words_foss.model.text.complexfontname import ComplexFontName
    from aspose.words_foss.model.fonts.fontinfocollection import FontInfoCollection
    from aspose.words_foss.model.buildingblocks.glossarydocument import GlossaryDocument
    from aspose.words_foss.model.text.iinline import IInline
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.formatting.paraprexpandflags import ParaPrExpandFlags
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.formatting.runprexpandflags import RunPrExpandFlags
    from aspose.words_foss.model.sections.storytype import StoryType
    from aspose.words_foss.model.styles.style import Style
    from aspose.words_foss.model.themes.theme import Theme
    from aspose.words_foss.model.formatting.wordattrcollection import WordAttrCollection
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')
    ComplexFontName = _lazy_import(globals(), 'ComplexFontName', 'aspose.words_foss.model.text.complexfontname', 'ComplexFontName')
    GlossaryDocument = _lazy_import(globals(), 'GlossaryDocument', 'aspose.words_foss.model.buildingblocks.glossarydocument', 'GlossaryDocument')
    IInline = _lazy_import(globals(), 'IInline', 'aspose.words_foss.model.text.iinline', 'IInline')
    ParaPrExpandFlags = _lazy_import(globals(), 'ParaPrExpandFlags', 'aspose.words_foss.model.formatting.paraprexpandflags', 'ParaPrExpandFlags')
    RevisionsView = _lazy_import(globals(), 'RevisionsView', 'aspose.words_foss.model.document.revisionsview', 'RevisionsView')
    RunPrExpandFlags = _lazy_import(globals(), 'RunPrExpandFlags', 'aspose.words_foss.model.formatting.runprexpandflags', 'RunPrExpandFlags')
    StoryType = _lazy_import(globals(), 'StoryType', 'aspose.words_foss.model.sections.storytype', 'StoryType')
    Style = _lazy_import(globals(), 'Style', 'aspose.words_foss.model.styles.style', 'Style')
    Theme = _lazy_import(globals(), 'Theme', 'aspose.words_foss.model.themes.theme', 'Theme')


class NodeImporter_partial_part_1:
    @staticmethod
    def add_style(hashSet: HashSetGeneric[int], attrs: WordAttrCollection, istdKey: int) -> None:
        hashSet.add(int(attrs.fetch_attr(istdKey, RevisionsView.Original)))
        hashSet.add(int(attrs.fetch_attr(istdKey, RevisionsView.Final)))

    def are_lists_equal(self, srcList: List, dstList: List) -> bool:
        if argumentutil.one_is_null(srcList, dstList):
            return False

        if argumentutil.both_are_null(srcList, dstList):
            return True

        context = self._NodeImporter__context

        # WORDSNET-19275 Compare list formatting only for list with the same ids.
        if srcList.list_id != dstList.list_id and not context.import_format_options.keep_source_numbering:
            return True

        # First check, if a list definition can be reused.
        dst_list_def = context.dst_lists.get_list_def_by_list_def_id(srcList.list_def.list_def_id)
        if dst_list_def is not None and context.can_reuse_list_def_id(dst_list_def.list_def_id):
            return True

        return srcList.equals(dstList)

    @overload
    def can_apply_formatting_difference(self, inline: IInline, /) -> bool: ...
    @overload
    def can_apply_formatting_difference(self, para: Paragraph, /) -> bool: ...
    def can_apply_formatting_difference(self, inline: IInline | Paragraph, /) -> bool:
        if isinstance(inline, IInline):
            return self.can_apply_formatting_difference(inline.parent_paragraph_i_inline)

        para = inline
        if para is None:
            return False

        # According to Word behavior, the attributes cannot be applied when:
        # Paragraph is inside glossary,
        if isinstance(para.document, GlossaryDocument):
            return False

        context = self._NodeImporter__context
        parent_story = para.parent_story

        # Paragraph is not inside Body (only when importing entire document),
        # WORDSNET-19796 OR when importing entire sections as well.
        is_document_level_import = (
            context.topmost_node.node_type == NodeType.Document
            or context.topmost_node.node_type == NodeType.Section
        )

        # WORDSNET-20376 Word behavior is different for header/footers and body.
        # Behavior is not to apply formatting difference for headers and footers
        # the IgnoreHeaderFooter option has been added to control that.
        # True is default, this mimics Word behavior and do not apply difference.
        # In other words, when entire document or section imported, copy source formatting depending on import option.
        is_header_footer = parent_story is not None and parent_story.story_type != StoryType.MainText

        if is_document_level_import and is_header_footer and context.import_format_options.ignore_header_footer:
            return False

        parent_node = para.parent_node

        # When importing nodes from the nodes of the following types along with these nodes itself,
        # we should not apply formatting difference.
        if parent_node is not None and nodeutil.is_ancestor_or_self(parent_node, context.topmost_node):
            # Paragraph is inside Footnote,
            if parent_node.node_type == NodeType.Footnote:
                return False

            # Paragraph is inside Comment,
            if parent_node.node_type == NodeType.Comment:
                return False

            # Paragraph is inside Shape.
            # WORDSNET-18202 Ignore text boxes on option.
            if para.is_in_shape and self.is_ignore_para_in_text_box(para):
                return False

        return True

    def can_preserve_source_styles(self, node: Node) -> bool:
        context = self._NodeImporter__context
        src_styles = context.src_styles
        dst_styles = context.dst_styles

        # Save original defaults and clone them to prepare for comparison.
        src_default_run_pr_saved = src_styles.default_run_pr
        src_styles.default_run_pr = attrcollectionextension.clone(src_styles.default_run_pr)
        dst_default_run_pr_saved = dst_styles.default_run_pr
        dst_styles.default_run_pr = attrcollectionextension.clone(dst_styles.default_run_pr)

        src_theme = context.src_doc.get_theme_internal()
        dst_theme = context.dst_doc.get_theme_internal()

        # WORDSNET-23703 Resolve themes in defaults before comparison.
        Theme.apply(src_theme, src_styles.default_run_pr)
        Theme.apply(dst_theme, dst_styles.default_run_pr)

        # WORDSNET-25032 Bring font names to Ascii strings before comparison.
        self.replace_with_ascii_font_names(src_styles.default_run_pr, context.src_doc.font_infos)
        self.replace_with_ascii_font_names(dst_styles.default_run_pr, context.dst_doc.font_infos)

        try:
            src_used_styles = self.get_used_styles(node)
            for src_istd in src_used_styles:
                src_style = src_styles.get_by_istd(src_istd, False)
                if src_style is None or styleindex.is_non_modifiable(src_style):
                    continue

                dst_style = dst_styles.find_locale_independent_match(src_style)
                if dst_style is not None:
                    # If documents defaults are equal, then Word just checks attributes equality of all used styles.
                    # Otherwise, it also tries to check if paragraph style overrides defaults
                    # by checking its expanded attributes.
                    run_pr_expand_flags = RunPrExpandFlags.GlobalDefaults
                    para_pr_expand_flags = ParaPrExpandFlags.GlobalDefaults
                    # WORDSNET-27457 This case shows, that defaults should be considered even
                    # when they are equal, at least for paragraph styles.
                    if src_style.type_ == StyleType.Paragraph:
                        run_pr_expand_flags |= RunPrExpandFlags.DocumentDefaults
                        para_pr_expand_flags |= ParaPrExpandFlags.DocumentDefaults

                    src_expanded_run_pr = src_style.get_expanded_run_pr(run_pr_expand_flags)
                    dst_expanded_run_pr = dst_style.get_expanded_run_pr(run_pr_expand_flags)

                    # WORDSNET-23703 Apply themes before comparison.
                    Theme.apply(src_theme, src_expanded_run_pr)
                    Theme.apply(dst_theme, dst_expanded_run_pr)
                    if not src_expanded_run_pr.equals(dst_expanded_run_pr, Style.ComparisonIgnorableKeys):
                        return False

                    if src_style.type_ != StyleType.Character:
                        src_expanded_para_pr = src_style.get_expanded_para_pr(para_pr_expand_flags)
                        dst_expanded_para_pr = dst_style.get_expanded_para_pr(para_pr_expand_flags)
                        if not src_expanded_para_pr.equals(dst_expanded_para_pr, Style.ComparisonIgnorableKeys):
                            return False

                        # WORDSNET-19316 Check also lists formatting of the styles.
                        src_list = src_style.get_list_internal()
                        dst_list = dst_style.get_list_internal()

                        if not self.are_lists_equal(src_list, dst_list):
                            return False
                else:
                    # Word does not preserve original styles if some of used built-in linked styles
                    # did not exist in destination collection originally.
                    if src_style.built_in and src_style.linked_istd != styleindex.Nil:
                        return False
        finally:
            # Restore original defaults.
            src_styles.default_run_pr = src_default_run_pr_saved
            dst_styles.default_run_pr = dst_default_run_pr_saved

        return True

    @staticmethod
    def collect_used_styles(node: Node, usedStyleIds: HashSetGeneric[int]) -> None:
        if node.is_composite:
            for child_node in node:
                NodeImporter_partial_part_1.collect_used_styles(child_node, usedStyleIds)

        inline_node = node if isinstance(node, IInline) else None
        if inline_node is not None:
            NodeImporter_partial_part_1.add_style(usedStyleIds, inline_node.run_pr_i_inline, fontattr.Istd)
        elif node.node_type == NodeType.Paragraph:
            NodeImporter_partial_part_1.add_style(usedStyleIds, node.para_pr, paraattr.Istd)

    def create_missed_built_in_style(self, builtinStyle: Style) -> None:
        if not builtinStyle.built_in:
            return

        dst_styles = self._NodeImporter__context.dst_styles
        existing_style = dst_styles.find_locale_independent_match(builtinStyle)
        if existing_style is not None:
            return

        built_in_style = dst_styles.built_in_styles.get_by_sti(builtinStyle.style_identifier, False)
        dst_styles.add_copy(built_in_style)

    def create_missing_built_in_paragraph_styles(self, paragraph: Paragraph) -> None:
        # Paragraph style from the original revision.
        style = paragraph.get_paragraph_style(RevisionsView.Original)
        self.create_missed_built_in_style(style)

        # Paragraph style from the final revision.
        style = paragraph.get_paragraph_style(RevisionsView.Final)
        self.create_missed_built_in_style(style)

    @staticmethod
    def get_prev_non_empty_para(curPara: Paragraph) -> Paragraph:
        from aspose.words_foss.model.importing.nodeimporter import NodeImporter

        node = curPara.previous_sibling
        while node is not None:
            if node.node_type == NodeType.Paragraph:
                para = node
                if not NodeImporter.is_contains_only_empty_runs_or_cross_annotation(para):
                    return para

            node = node.previous_sibling

        return None

    @staticmethod
    def get_used_styles(node: Node) -> HashSetGeneric[int]:
        used_style_ids = HashSetGeneric()
        NodeImporter_partial_part_1.collect_used_styles(node, used_style_ids)

        # When importing inline node without parent paragraph,
        # we always need also Normal style.
        if isinstance(node, IInline):
            used_style_ids.add(styleindex.Normal)

        return used_style_ids

    def is_ignore_para_in_text_box(self, para: Paragraph) -> bool:
        if self._NodeImporter__context.import_format_options.ignore_text_boxes:
            return True

        shape = para.first_non_markup_parent_node
        if not isinstance(shape, Shape):
            return True

        return not shape.has_textbox

    def is_within_importing_building_block(self, sourceNode: Node) -> bool:
        if not isinstance(sourceNode.document, GlossaryDocument):
            return False

        building_block = sourceNode.get_ancestor(NodeType.BuildingBlock)
        if building_block is None:
            return False

        context = self._NodeImporter__context
        return (
            not context.topmost_node.is_ancestor_node(building_block)
            and (context.topmost_node is not building_block or self._NodeImporter__is_topmost_node_included)
        )

    @staticmethod
    def replace_with_ascii_font_name(runPr: RunPr, key: int, fontInfos: FontInfoCollection) -> None:
        value = runPr[key]
        font_name = value if isinstance(value, ComplexFontName) else None
        if font_name is None or font_name.is_theme_font or stringutil.contains_only_ascii(font_name.name):
            return

        for font_info in fontInfos:
            # WORDSNET-25387 Check font alternative name is not empty.
            if (
                font_name.name == font_info.name
                and len(font_info.alt_name) != 0
                and stringutil.contains_only_ascii(font_info.alt_name)
            ):
                runPr[key] = ComplexFontName.from_name(font_info.alt_name)
                break

    @staticmethod
    def replace_with_ascii_font_names(runPr: RunPr, fontInfos: FontInfoCollection) -> None:
        NodeImporter_partial_part_1.replace_with_ascii_font_name(runPr, fontattr.NameAscii, fontInfos)
        NodeImporter_partial_part_1.replace_with_ascii_font_name(runPr, fontattr.NameFarEast, fontInfos)
        NodeImporter_partial_part_1.replace_with_ascii_font_name(runPr, fontattr.NameBi, fontInfos)
        NodeImporter_partial_part_1.replace_with_ascii_font_name(runPr, fontattr.NameOther, fontInfos)