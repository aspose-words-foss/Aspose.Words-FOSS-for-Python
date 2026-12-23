from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
    from aspose.words_foss.model.formatting.runprexpandflags import RunPrExpandFlags
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    NumberStyle = _lazy_import(globals(), 'NumberStyle', 'aspose.words_foss.model.numbering.numberstyle', 'NumberStyle')
    RunPrExpandFlags = _lazy_import(globals(), 'RunPrExpandFlags', 'aspose.words_foss.model.formatting.runprexpandflags', 'RunPrExpandFlags')

if TYPE_CHECKING:
    from aspose.words_foss.model.lists.listlevel import ListLevel
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.model.text.runpr import RunPr


class ListLabel_partial_part_1:

    def clear_run_attrs(self) -> None:
        list_level = self._ListLabel__list_format.list_level
        if list_level is not None:
            list_level.run_pr.clear()
        else:
            self.throw_cannot_change_exception()

    def fetch_inherited_run_attr(self, key: int) -> object:
        para = self._ListLabel__para

        # 1. Paragraph break direct properties.
        if key != fontattr.Underline and key != fontattr.StrikeThrough and key != fontattr.DoubleStrikeThrough:
            exclude_para_break_props = False
            if key == fontattr.Bold or key == fontattr.Italic:
                list_level = self._ListLabel__list_format.list_level
                exclude_para_break_props = list_level is not None and list_level.number_style == NumberStyle.Bullet

            if not exclude_para_break_props:
                value = para.paragraph_break_run_pr[key]
                if value is not None:
                    return self.process_list_label_attribute_bool_ex_aware(value, key)

        # 2. Paragraph style font.
        paragraph_style = para.paragraph_style
        if paragraph_style.font is not None:
            # WORDSNET-15348 The underline attribute is never applied from the paragraph to the list label.
            if key != fontattr.Underline:
                return paragraph_style.font.fetch_attr(key)

        # 3. Base style font.
        base_style = para.document.styles[paragraph_style.base_style_name]
        if base_style is not None and base_style.font is not None:
            return base_style.font.fetch_attr(key)

        # 4. Normal style.
        return para.document.styles[StyleIdentifier.Normal].font.fetch_attr(key)

    @overload
    def get_direct_run_attr(self, key: int, /) -> object: ...
    @overload
    def get_direct_run_attr(self, key: int, revisionsView: RevisionsView, /) -> object: ...
    def get_direct_run_attr(self, key: int, revisionsView: RevisionsView = ..., /) -> object:
        list_level = self._ListLabel__list_format.list_level
        return list_level.run_pr[key] if list_level is not None else None

    def get_expanded_run_pr(self, expandListLevelFormatting: bool, flags: RunPrExpandFlags) -> RunPr:
        para = self._ListLabel__para

        result = para.get_expanded_paragraph_break_run_pr(flags)

        # Underline, Hidden and Shading are not propagated to the list label.
        result.remove(fontattr.Underline)
        result.remove(fontattr.Hidden)
        result.remove(fontattr.Shading)

        # Not for list label separators.
        if not expandListLevelFormatting:
            result.remove(fontattr.StrikeThrough)
            result.remove(fontattr.DoubleStrikeThrough)

        is_revised = (flags & RunPrExpandFlags.Revised) != 0

        list_level = para.get_list_level(is_revised)

        if list_level is not None:
            # Bulleted lists do not propagate italic and bold.
            if list_level.number_style == NumberStyle.Bullet:
                result.remove(fontattr.Italic)
                result.remove(fontattr.Bold)

            if list_level.run_pr.contains(fontattr.Istd):
                # WORDSNET-14864 Word takes font size from Normal style if Istd present in level properties.
                style_normal = para.document.styles.get_by_sti(StyleIdentifier.Normal, False)
                if style_normal is not None:
                    style_normal.run_pr.mirror_to(result, fontattr.Size)

            # Apply direct formatting from the list label.
            if expandListLevelFormatting:
                list_level.run_pr.expand_to(result)

        return result

    @property
    def list_level(self) -> ListLevel:
        return self._ListLabel__list_format.list_level

    @property
    def list_level_final(self) -> ListLevel:
        return self._ListLabel__list_format.list_level_final

    def process_list_label_attribute_bool_ex_aware(self, value: object, key: int) -> object:
        from aspose.words_foss.model.formatting.attrboolex import AttrBoolEx

        # The value is specified directly, but might need to be resolved using parent values.
        if isinstance(value, AttrBoolEx):
            return value.resolve_fetch_attr(self._ListLabel__para.paragraph_style.font, key)

        return value

    def remove_run_attr(self, key: int) -> None:
        list_level = self._ListLabel__list_format.list_level
        if list_level is not None:
            list_level.run_pr.remove(key)
        else:
            self.throw_cannot_change_exception()

    def set_run_attr(self, key: int, value: object) -> None:
        list_level = self._ListLabel__list_format.list_level
        if list_level is not None:
            list_level.run_pr.set_attr(key, value)
        else:
            self.throw_cannot_change_exception()

    @staticmethod
    def throw_cannot_change_exception() -> None:
        raise InvalidOperationException(
            "Cannot change direct attributes on a list label. Paragraph doesn't belong to a list."
        )