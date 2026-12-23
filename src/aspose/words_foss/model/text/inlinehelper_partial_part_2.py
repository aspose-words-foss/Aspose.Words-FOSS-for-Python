from __future__ import annotations
from aspose.words_foss.model.styles.styletype import StyleType
from aspose.words_foss import _conversion_cache
from aspose.foundation import _fast_paths
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.formatting.attrboolex import AttrBoolEx
    from aspose.words_foss.model.text.iinline import IInline
    from aspose.words_foss.model.text.inlinehelper_partial_part_1 import expand_run_pr
    from aspose.words_foss.model.text.inlinehelper_partial_part_1 import get_attr_from_paragraph_style
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.formatting.runprexpandflags import RunPrExpandFlags
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    AttrBoolEx = _lazy_import(globals(), 'AttrBoolEx', 'aspose.words_foss.model.formatting.attrboolex', 'AttrBoolEx')
    expand_run_pr = _lazy_import(globals(), 'expand_run_pr', 'aspose.words_foss.model.text.inlinehelper_partial_part_1', 'expand_run_pr')
    get_attr_from_paragraph_style = _lazy_import(globals(), 'get_attr_from_paragraph_style', 'aspose.words_foss.model.text.inlinehelper_partial_part_1', 'get_attr_from_paragraph_style')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    RunPrExpandFlags = _lazy_import(globals(), 'RunPrExpandFlags', 'aspose.words_foss.model.formatting.runprexpandflags', 'RunPrExpandFlags')


def fetch_inherited_attr(inline: IInline, fontAttr: int) -> object:
    c = _conversion_cache.CURRENT.get()
    if c is None:
        return _fetch_inherited_attr_port(inline, fontAttr)

    ctx = c.inline_ctx.get(id(inline))
    if _fast_paths.ENABLED and ctx is not None:
        value = ctx[-1].get(fontAttr, _conversion_cache.MISS)
        if value is not _conversion_cache.MISS:
            return value

    from aspose.words_foss.model.text import inlinehelper

    if ctx is None:
        # WORDSNET-19994 Do not consider a character style whose type isn't equal to 'StyleType.Character'.
        char_style = inlinehelper.get_character_style(inline, RunPrExpandFlags.Normal, False)
        if char_style is not None and char_style.type_ != StyleType.Character:
            char_style = None
        para = inline.parent_paragraph_i_inline
        para_style = para.paragraph_style if para is not None else None
        doc = inline.document_i_inline
        table_style = cell = None
        if inlinehelper.is_in_table(inline):
            # inlinehelper.get_attr_from_table_style
            parent_table = para.parent_table
            if doc.styles.get_by_istd(parent_table.istd, False) is not None:
                from aspose.words_foss.model.styles.tablestyle import TableStyle

                ts = parent_table.style
                cell = para.parent_cell
                if isinstance(ts, TableStyle) and cell is not None:
                    table_style = ts
        from aspose.words_foss.model.styles import styleidentifier

        is_normal = para_style is not None and para_style.style_identifier == styleidentifier.StyleIdentifier.Normal
        default_run_pr = doc.styles.default_run_pr
        # Everything the chain's value depends on (get_table_or_default_font_size, TableStyle.get_attr).
        size_table = None
        if is_normal and para.parent_table is not None:
            size_table = doc.styles.get_by_istd(para.parent_table.istd, False)
        cell_sig = None
        if table_style is not None:
            cell_sig = c.cell_sig.get((id(table_style), id(cell)))
            if cell_sig is None:
                from aspose.words_foss.model.styles.tablestyle import TableStyle

                chain, s = [], table_style
                while isinstance(s, TableStyle):
                    chain.append((id(s), tuple(id(cs) for cs in c.applicable(s, cell))))
                    s = s.get_base_style()
                cell_sig = c.cell_sig[(id(table_style), id(cell))] = (tuple(chain), cell.is_first_cell,
                                                                       cell.is_last_cell)
                c.hold(table_style, cell)
        group = (id(char_style), id(para_style), is_normal, id(size_table), cell_sig, id(default_run_pr))
        values = c.inherited.setdefault(group, {})  # the values of one formatting context, shared by its inlines
        ctx = c.inline_ctx[id(inline)] = (char_style, para, para_style, is_normal, table_style, cell,
                                          default_run_pr, values)
        c.hold(inline, size_table)
        if _fast_paths.ENABLED:
            value = values.get(fontAttr, _conversion_cache.MISS)
            if value is not _conversion_cache.MISS:
                return value

    value = _chain_value(inline, fontAttr, ctx)
    # why: the shape step below depends on the inline, not on its formatting context
    cacheable = value is not None or fontAttr != fontattr.Color

    # WORDSNET-25882 Get the value from shape style.
    if value is None and fontAttr == fontattr.Color and inlinehelper.is_in_shape(inline):
        value = inlinehelper.get_font_color_from_shape_style(inline)

    # Return the value taken from global application defaults if it's null.
    value = value if value is not None else RunPr.get_default_attr(fontAttr)
    if cacheable and _fast_paths.ENABLED:
        ctx[-1][fontAttr] = value
    return value


def _chain_value(inline: IInline, fontAttr: int, ctx: tuple) -> object:
    from aspose.words_foss.model.text import inlinehelper

    char_style, para, para_style, is_normal, table_style, cell, default_run_pr, _values = ctx

    # This method is called when a direct value for this attribute is not specified.
    # Try to find the value specified in the character style.
    value = char_style.get_font_attr(fontAttr, False) if char_style is not None else None
    if value is not None:
        if isinstance(value, AttrBoolEx):
            # WORDSNET-27952 Toggle attributes not resolved correctly when defined in Character style and Paragraph style.
            value = resolve_toggle_attribute(inline, fontAttr, value)
    else:
        # Next, get the value from the paragraph style (get_attr_from_paragraph_style).
        if para_style is not None:
            if is_normal and inlinehelper.is_size_key(fontAttr):
                value = inlinehelper.get_table_or_default_font_size(para, fontAttr)
            if value is None:
                value = para_style.get_font_attr(fontAttr, False)
        # WORDSNET-11068 After all get value from table style.
        if value is None and table_style is not None:
            value = table_style.get_run_attr(fontAttr, cell)

    # Get the value from document defaults defined in styles collection.
    if value is None:
        value = default_run_pr.get_direct_attr(fontAttr)
    return value

def _fetch_inherited_attr_port(inline: IInline, fontAttr: int) -> object:
    from aspose.words_foss.model.text import inlinehelper

    # This method is called when a direct value for this attribute is not specified.

    # Try to find the value specified in the character style.
    char_style = inlinehelper.get_character_style(inline, RunPrExpandFlags.Normal, False)

    # WORDSNET-19994 Do not consider a character style whose type isn't equal to 'StyleType.Character'.
    value = None
    if char_style is not None and char_style.type_ == StyleType.Character:
        value = char_style.get_font_attr(fontAttr, False)

    if value is not None:
        if isinstance(value, AttrBoolEx):
            # WORDSNET-27952 Toggle attributes not resolved correctly when defined in Character style and Paragraph style.
            # DM This is a *partial* fix to resolve between toggle attributes in Character style and Paragraph style
            # according to ECMA-376 17.7.3. Table styles are ignored.
            value = resolve_toggle_attribute(inline, fontAttr, value)
    else:
        # Next, get the value from the paragraph style.
        value = get_attr_from_paragraph_style(inline, fontAttr)

        # WORDSNET-11068 After all get value from table style.
        if value is None and inlinehelper.is_in_table(inline):
            value = inlinehelper.get_attr_from_table_style(inline, fontAttr)

    # Get the value from document defaults defined in styles collection.
    if value is None:
        value = inline.document_i_inline.styles.default_run_pr.get_direct_attr(fontAttr)

    # WORDSNET-25882 Get the value from shape style.
    if value is None and fontAttr == fontattr.Color and inlinehelper.is_in_shape(inline):
        value = inlinehelper.get_font_color_from_shape_style(inline)

    # Return the value taken from global application defaults if it's null.
    return value if value is not None else RunPr.get_default_attr(fontAttr)


def get_document_default_attr(inline: IInline, fontAttr: int) -> object:
    # First, get from document defaults defined in styles collection.
    attr_value = inline.document_i_inline.styles.default_run_pr.get_direct_attr(fontAttr)

    if attr_value is None:
        # Get from the global application defaults.
        attr_value = RunPr.get_default_attr(fontAttr)

    return attr_value


def get_expanded_run_pr(node: IInline, flags: RunPrExpandFlags) -> RunPr:
    dst_run_pr = RunPr()
    expand_run_pr(node, dst_run_pr, flags)
    return dst_run_pr


def resolve_toggle_attribute(inline: IInline, fontAttr: int, charStyleAttr: AttrBoolEx) -> AttrBoolEx:

    resolved_attr = charStyleAttr
    para_style_attr = get_attr_from_paragraph_style(inline, fontAttr)

    # ECMA-376 17.7.3: If the value of the toggle property appears at multiple levels of the style hierarchy...
    # This means attribute is defined both in char style and in paragraph style.
    # Note: We do not support attributes from table styles.
    if para_style_attr is not None and charStyleAttr is not None:
        default_attr = get_document_default_attr(inline, fontAttr)
        if default_attr is AttrBoolEx.True_:
            # ECMA-376 17.7.3: ...If the value specified by the document defaults is true, the effective value is true...
            resolved_attr = default_attr
        else:
            # ECMA-376 17.7.3: ...Otherwise, the values are combined by a Boolean XOR...
            # Note: We do not support attributes from table styles, so XOR char and para styles only.
            resolved_attr = AttrBoolEx.False_ if charStyleAttr is para_style_attr else AttrBoolEx.True_

    return resolved_attr