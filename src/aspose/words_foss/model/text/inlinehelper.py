from __future__ import annotations
from aspose.words_foss.model.text.inlinehelper_partial_part_1 import expand_run_pr
from aspose.words_foss.model.text.inlinehelper_partial_part_2 import fetch_inherited_attr, get_expanded_run_pr

from typing import overload

from aspose.words_foss.model.drawing.core.dml.fills.dmlsolidfill import DmlSolidFill
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.borders.shading import Shading
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text.inlinehelper_partial_part_1 import get_attr_from_paragraph_style
    from aspose.words_foss.model.text.inlinehelper_partial_part_2 import get_document_default_attr
    from aspose.words_foss.model.text.inlinehelper_partial_part_2 import resolve_toggle_attribute
    from aspose.words_foss.model.formatting import cellattr
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.styles import styleindex
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.formatting.attrboolex import AttrBoolEx
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from dotnet.exceptions import NotSupportedException
    from aspose.words_foss.model.text.iinline import IInline
    from aspose.words_foss.model.formatting.iparaattrsource import IParaAttrSource
    from aspose.words_foss.model.formatting.irunattrsource import IRunAttrSource
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.formatting.runprexpandflags import RunPrExpandFlags
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
    from aspose.words_foss.model.styles.style import Style
    from aspose.words_foss.model.styles.tablestyle import TableStyle
else:
    cellattr = _lazy_import(globals(), 'cellattr', 'aspose.words_foss.model.formatting', 'cellattr')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    AttrBoolEx = _lazy_import(globals(), 'AttrBoolEx', 'aspose.words_foss.model.formatting.attrboolex', 'AttrBoolEx')
    NotSupportedException = _lazy_import(globals(), 'NotSupportedException', 'dotnet.exceptions', 'NotSupportedException')
    IInline = _lazy_import(globals(), 'IInline', 'aspose.words_foss.model.text.iinline', 'IInline')
    IParaAttrSource = _lazy_import(globals(), 'IParaAttrSource', 'aspose.words_foss.model.formatting.iparaattrsource', 'IParaAttrSource')
    RevisionsView = _lazy_import(globals(), 'RevisionsView', 'aspose.words_foss.model.document.revisionsview', 'RevisionsView')
    RunPrExpandFlags = _lazy_import(globals(), 'RunPrExpandFlags', 'aspose.words_foss.model.formatting.runprexpandflags', 'RunPrExpandFlags')
    ShapeMarkupLanguage = _lazy_import(globals(), 'ShapeMarkupLanguage', 'aspose.words_foss.model.drawing.shapemarkuplanguage', 'ShapeMarkupLanguage')
    TableStyle = _lazy_import(globals(), 'TableStyle', 'aspose.words_foss.model.styles.tablestyle', 'TableStyle')


def exclude_solid_text_fill_inheritance(dstRunPr: RunPr, directRunPr: RunPr) -> None:
    if (dstRunPr.contains_key(fontattr.EffectFill)
            and directRunPr.contains_key(fontattr.Color)
            and not directRunPr.contains_key(fontattr.EffectFill)):
        solid_text_fill = dstRunPr[fontattr.EffectFill]
        if isinstance(solid_text_fill, DmlSolidFill):
            dstRunPr.remove(fontattr.EffectFill)


@overload
def fetch_attr(src: IRunAttrSource, key: int, revisionsView: RevisionsView, /) -> object: ...
@overload
def fetch_attr(src: IRunAttrSource, key: int, /) -> object: ...
def fetch_attr(src: IRunAttrSource, key: int, revisionsView: RevisionsView = ..., /) -> object:
    if revisionsView is ...:
        revisionsView = RevisionsView.Original
    # This happens if we try to get value from the node which is not IRunAttrSource.
    if src is None:
        return None

    value = src.get_direct_run_attr(key, revisionsView)

    # The value is not specified directly, obtain it from the parent.
    if value is None:
        return src.fetch_inherited_run_attr(key)

    # The value is specified directly, but might need to be resolved using parent values.
    if isinstance(value, AttrBoolEx):
        return value.resolve_fetch_inherited_run_attr(src, key)

    # The value is specified and does not need any special handling.
    return value


def get_attr_from_table_style(inline: IInline, key: int) -> object:
    parent_table = inline.parent_paragraph_i_inline.parent_table

    value = None
    if inline.document_i_inline.styles.get_by_istd(parent_table.istd, False) is not None:
        table_style = parent_table.style
        if not isinstance(table_style, TableStyle):
            table_style = None
        cell = inline.parent_paragraph_i_inline.parent_cell

        if table_style is not None and cell is not None:
            value = table_style.get_run_attr(key, cell)

    return value


def get_bool(src: IRunAttrSource, key: int) -> bool:
    return fetch_attr(src, key).to_bool()


@overload
def get_character_style(inlineNode: IInline, /) -> Style: ...
@overload
def get_character_style(inline: IInline, flags: RunPrExpandFlags, fetchDefault: bool, /) -> Style: ...
@overload
def get_character_style(doc: DocumentBase, runPr: RunPr, flags: RunPrExpandFlags, fetchDefault: bool, /) -> Style: ...
def get_character_style(inlineNode: IInline | DocumentBase, flags: RunPrExpandFlags | RunPr = ..., fetchDefault: bool | RunPrExpandFlags = ..., fetchDefault_4: bool = ..., /) -> Style:
    if fetchDefault_4 is not ...:
        # (doc, runPr, flags, fetchDefault)
        doc = inlineNode
        run_pr = flags
        expand_flags = fetchDefault
        fetch_default = fetchDefault_4
    else:
        # (inline) or (inline, flags, fetchDefault)
        doc = inlineNode.document_i_inline
        run_pr = inlineNode.run_pr_i_inline
        if fetchDefault is ...:
            expand_flags = RunPrExpandFlags.Normal
            fetch_default = True
        else:
            expand_flags = flags
            fetch_default = fetchDefault

    char_style = None
    if fetch_default:
        istd = int(run_pr.fetch_attr(fontattr.Istd, expand_flags))
        char_style = doc.styles.fetch_by_istd(istd, styleindex.DefaultParagraphFont)
    else:
        istd_val = run_pr.get_direct_attr(fontattr.Istd, expand_flags)
        if istd_val is not None:
            char_style = doc.styles.get_by_istd(int(istd_val), False)

    return char_style


def get_font_color_from_shape_style(inline: IInline) -> DrColor:
    from aspose.words_foss.model.drawing.core.dml.dmlshape import DmlShape

    shape = inline.parent_paragraph_i_inline.first_non_markup_parent_node
    dml_shape = shape.dml_node
    if not isinstance(dml_shape, DmlShape):
        dml_shape = None
    if dml_shape is None or dml_shape.style is None or dml_shape.style.font_reference.is_empty:
        return None

    doc = inline.document_i_inline
    return dml_shape.style.font_reference.color.create_dr_color(doc.get_theme_internal(), None)


def get_para_style(para: Paragraph, flags: RunPrExpandFlags) -> Style:
    if para is None:
        return None

    # In order to get revised run properties we must use revised paragraph style for it.
    # WORDSNET-24396 Handle also AfterChanges flag to get proper style while calculating positive difference.
    revisions_view = (
        RevisionsView.Final
        if ((flags & RunPrExpandFlags.Revised) != 0) or ((flags & RunPrExpandFlags.AfterChanges) != 0)
        else RevisionsView.Original
    )

    return para.get_paragraph_style(revisions_view)


def get_table_or_default_font_size(para: Paragraph, key: int) -> object:
    doc = para.document

    table = para.parent_table
    if table is None:
        return None

    para_style = para.paragraph_style

    value = None
    table_style = doc.styles.get_by_istd(table.istd, False)
    if not isinstance(table_style, TableStyle):
        return None

    # if Normal font size should be ignored,
    # try to get it from table style then from document defaults and finally from paragraph style.
    if is_ignore_normal_font_size(doc, table_style) and (para_style.run_pr.contains(key) and para_style.run_pr[key] == 24):
        value = table_style.get_direct_run_attr(key)

        if value is None:
            value = table_style.get_inherited_font_attr(key, False)

        if value is None:
            value = doc.styles.default_run_pr[key]

        if is_size_key(key) and value is not None and value == 20:
            value = None

    return value


def get_table_style(para: Paragraph) -> Style:
    if para is None:
        return None

    # WORDSNET-11447 IsInCell is true, but ParentTable is null when row or cell is cloned.
    if para.is_in_cell and para.parent_table is not None:
        return para.parent_table.style
    return None


def has_character_category_hint(src: IRunAttrSource) -> bool:
    return src.get_direct_run_attr(fontattr.CharacterCategoryHint) is not None


def is_delete_revision(inline: IInline) -> bool:
    return inline.run_pr_i_inline.has_delete_revision


def is_format_revision(inline: IInline) -> bool:
    return inline.run_pr_i_inline.has_format_revision


def is_ignore_normal_font_size(doc: DocumentBase, tableStyle: TableStyle) -> bool:
    if tableStyle is None:
        return False

    if tableStyle.istd == styleindex.TableNormal:
        return False

    # Accordingly to the spec for 'overrideTableStyleFontSizeAndJustification' option
    # if the default paragraph style specifies a font size of 11pt or 12pt, then that setting
    # will not override the font size specified by the table style for paragraphs in tables.
    override_table_style = doc.doc_pr.CompatibilityOptions.custom_compatibility_settings["overrideTableStyleFontSizeAndJustification"]
    # By default this setting is false.
    return override_table_style is None or override_table_style.value == "0"


def is_in_shape(inline: IInline) -> bool:
    parent_para = inline.parent_paragraph_i_inline
    return parent_para is not None and parent_para.is_in_shape


def is_in_table(inline: IInline) -> bool:
    parent_para = inline.parent_paragraph_i_inline
    return parent_para is not None and parent_para.parent_table is not None


def is_insert_revision(inline: IInline) -> bool:
    return inline.run_pr_i_inline.has_insert_revision


def is_move_from_revision(inline: IInline) -> bool:
    return inline.run_pr_i_inline.has_move_from_revision


def is_move_to_revision(inline: IInline) -> bool:
    return inline.run_pr_i_inline.has_move_to_revision


def is_size_key(key: int) -> bool:
    return key == fontattr.Size or key == fontattr.SizeBi


def top_visible_shading(src: IRunAttrSource) -> Shading:
    # 1. Check shading for the run text.
    shading = fetch_attr(src, fontattr.Shading)
    if shading.is_visible:
        return shading

    # This can be either inline or style.
    if isinstance(src, IParaAttrSource):
        # For style we should process it's IParaAttrSource.
        para_attrs = src
        shading = para_attrs.fetch_para_attr(paraattr.Shading)
        if shading.is_visible:
            return shading
    elif isinstance(src, IInline):
        # For inline continue with parent paragraph.
        parent_para = src.parent_paragraph_i_inline

        # 2. If text has no shading, then try to get it from the parent paragraph.
        if parent_para is not None:
            shading = parent_para.fetch_para_attr(paraattr.Shading)
            if shading.is_visible:
                return shading

            # WORDSNET-27432 Try to get shading from the parent Shape, if any.
            from aspose.words_foss.model.drawing.shape import Shape

            parent_shape = parent_para.first_non_markup_parent_node
            if isinstance(parent_shape, Shape) and parent_shape.markup_language == ShapeMarkupLanguage.Dml:
                raise NotSupportedException("FOSS")

            # 3. If parent paragraph has no shading, then try to get it from the parent cell, if any.
            if parent_para.is_in_cell:
                shading = parent_para.parent_cell.fetch_cell_attr(cellattr.Shading)
                if shading.is_visible:
                    return shading

            # 4. At last if document has page background then try to get shading from it.
            if parent_para.document.background_shape is not None:
                raise NotSupportedException("FOSS")

    return None