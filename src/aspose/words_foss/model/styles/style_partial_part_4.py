from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.words_foss import _conversion_cache
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.base.pair import Pair
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    Pair = _lazy_import(globals(), 'Pair', 'aspose.foundation.base.pair', 'Pair')
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.iwarningcallback import IWarningCallback
    from aspose.words_foss.model.lists.list import List
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.formatting.paraprexpandflags import ParaPrExpandFlags
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.styles.style import Style


class Style_partial_part_4:
    @staticmethod
    def are_equal(styleA: Style, styleB: Style, alreadyCompared: HashSetGeneric[Pair]) -> bool:
        if argumentutil.one_is_null(styleA, styleB):
            return False

        if argumentutil.both_are_null(styleA, styleB):
            return True

        return styleA.equals(styleB, alreadyCompared)

    def builtin_reserved_equals(self, style: Style) -> bool:
        from aspose.words_foss.model.styles import styleindex

        if ((self.built_in and style.built_in) and
                ((styleindex.is_istd_reserved(self.istd)
                  or styleindex.is_istd_reserved(style.istd))
                 and (self.istd != style.istd))):
            return False

        return True

    @overload
    def equals(self, style: Style, /) -> bool: ...
    @overload
    def equals(self, style: Style, alreadyCompared: HashSetGeneric[Pair], /) -> bool: ...
    def equals(self, style: Style, alreadyCompared: HashSetGeneric[Pair] = ..., /) -> bool:
        from aspose.words_foss.model.styles.style import Style

        if alreadyCompared is ...:
            alreadyCompared = HashSetGeneric()

        if style is None:
            return False

        # Same instance.
        if self is style:
            return True

        if alreadyCompared.contains(Pair(self, style)):
            return True

        if not self.equals_core(style, alreadyCompared):
            return False

        # Verifying base styles.
        if not Style.are_equal(self.get_base_style(), style.get_base_style(), alreadyCompared):
            return False

        # Verifying linked styles.
        if not Style.are_equal(self.get_linked_style(), style.get_linked_style(), alreadyCompared):
            return False

        # Verifying next styles.
        if not Style.are_equal(self.get_next_style(), style.get_next_style(), alreadyCompared):
            return False

        return True

    def equals_core(self, style: Style, alreadyCompared: HashSetGeneric[Pair]) -> bool:
        from aspose.words_foss.model.styles import styleindex

        if style is None:
            return False

        alreadyCompared.add(Pair(self, style))

        # We always treat non-modifiable styles as equal if their style identifiers are equal.
        # For example, see TestStyleImport.TestJira11294_1().
        if styleindex.is_non_modifiable(style) and (self.style_identifier == style.style_identifier):
            return True

        # Compare built-in reserved styles.
        if not self.builtin_reserved_equals(style):
            return False

        # Compare style specific properties.
        if not self.generic_equals(style):
            return False

        # Compare direct style formatting.
        if not self.direct_formatting_equals(style):
            return False

        # Compare list formatting.
        list_a = self.get_list_internal()
        list_b = style.get_list_internal()

        if argumentutil.one_is_null(list_a, list_b):
            return False

        if not argumentutil.both_are_null(list_a, list_b) and not list_a.equals_core(list_b, alreadyCompared):
            return False

        return True

    def expand_para_pr(self, dstParaPr: ParaPr, flags: ParaPrExpandFlags) -> None:
        from aspose.words_foss.model.formatting import paraattr
        from aspose.words_foss.model.formatting.paraprexpandflags import ParaPrExpandFlags

        base_style = self.get_base_style()

        if (base_style is not None) and self.is_inherit_run_and_para_formatting:
            base_style.expand_para_pr(dstParaPr, flags & ~ParaPrExpandFlags.NoDirectFormatting)
        else:
            # If we are at top of style hierarchy then expand defaults if needed.
            self.expand_para_pr_defaults(dstParaPr, flags)

        source_para_pr = self._Style__para_pr.get_source_para_pr(flags)

        if (flags & ParaPrExpandFlags.NoDirectFormatting) == 0:
            # WORDSNET-18079 List id and list level are expanded "out of band", because in some
            # cases list id can be specified in the based on style and list level in the derived style.
            #
            # 1. Get the list id and/or list level attributes that are specified by this style.
            this_style_list_id = source_para_pr.get_direct_attr(paraattr.ListId)
            this_style_list_level = source_para_pr.get_direct_attr(paraattr.ListLevel)

            # 2. and expand them into the destination collection.
            dstParaPr.set_attr_if_not_null(paraattr.ListId, this_style_list_id)
            dstParaPr.set_attr_if_not_null(paraattr.ListLevel, this_style_list_level)

            # WORDSNET-28427 Do not expand list formatting again in the derived style.
            if (this_style_list_id is not None) or (this_style_list_level is not None):
                # 3. Expand the list formatting using the already expanded list id and list level.
                self.document.lists.expand_direct_list(dstParaPr, dstParaPr)

            # Last expand formatting specified in this style.
            source_para_pr.expand_to(dstParaPr)

        source_para_pr.frame_inheritance_hack(dstParaPr)

        if (flags & ParaPrExpandFlags.RemoveClearTabStops) != 0:
            dstParaPr.remove_clear_tab_stops()

    def expand_para_pr_defaults(self, dstParaPr: ParaPr, flags: ParaPrExpandFlags) -> None:
        from aspose.words_foss.model.formatting.paraprexpandflags import ParaPrExpandFlags
        from aspose.words_foss.model.styles.style import Style

        is_global = (flags & ParaPrExpandFlags.GlobalDefaults) != 0
        is_document_wide = (flags & ParaPrExpandFlags.DocumentDefaults) != 0

        para_pr = self.styles.default_para_pr if is_document_wide else Style._Style__empty_para_pr

        para_pr.expand_to(dstParaPr, is_global)

    def fetch_inherited_para_attr(self, key: int) -> object:
        from aspose.words_foss.model.document.revisionsview import RevisionsView

        value = self.get_inherited_para_attr(key, RevisionsView.Original)
        return value if value is not None else self.styles.default_para_pr.fetch_attr(key)

    def fetch_inherited_run_attr(self, key: int) -> object:
        return self.get_inherited_font_attr(key, True)

    def fetch_para_attr(self, key: int) -> object:
        value = self._Style__para_pr[key]
        return value if value is not None else self.fetch_inherited_para_attr(key)

    def fix_up_non_existent_linked_style(self, warningCallback: IWarningCallback) -> None:
        from aspose.words_foss.model.styles import styleindex
        from aspose.words_foss.model.document import warningstrings

        if self.linked_istd != styleindex.Nil:
            if self.styles.get_by_istd(self.linked_istd, False) is None:
                # WORDSNET-4382 Style.LinkedIstd points to non existent style. This makes MS Word 2007 crash on open.
                self.warn_unexpected(warningCallback, warningstrings.StyleInvalidReference, self.name)
                self.linked_istd = styleindex.Nil

    def get_attr_from_referred_list(self, key: int) -> object:
        from aspose.words_foss.model.formatting import paraattr
        from aspose.words_foss.model.text import parapr

        # WORDSNET-11258 The following attributes cannot be defined in ListLevel, so exit
        # to prevent an infinite loop when this method is involved in recursion.
        if key == paraattr.ListId or key == paraattr.ListLevel:
            return None

        # WORDSNET-14454 Get the attribute from the list only if this style has it in a direct attribute collection.
        if (self._Style__para_pr.contains(paraattr.ListId)
                or self._Style__para_pr.contains(paraattr.ListLevel)):
            list_id = int(self.fetch_para_attr(paraattr.ListId))
            if list_id != 0:
                lst = self.document.lists.fetch_list_by_list_id_resolve_style_reference(list_id)

                level = int(self.fetch_para_attr(paraattr.ListLevel))
                list_level = lst.get_list_level_override_aware(level)

                return list_level.para_pr.get_direct_attr(key)
            elif self._Style__para_pr.is_explicitly_not_list_item:
                # WORDSNET-5623 Consider explicitly no list attribute.
                if parapr.ParaPr.is_no_list_attr(key):
                    return 0

        return None

    def get_expanded_para_pr(self, flags: ParaPrExpandFlags) -> ParaPr:
        from aspose.words_foss.model.text import parapr

        dst_para_pr = parapr.ParaPr()
        self.expand_para_pr(dst_para_pr, flags)
        return dst_para_pr

    def get_inherited_para_attr(self, key: int, view: RevisionsView) -> object:
        # Gets a paragraph attribute from one of the parent styles or global defaults.
        # Style can refer to a list. Check this first.
        value = self.get_attr_from_referred_list(key)

        if value is not None:
            return value

        base_style = self.get_base_style()
        return base_style.get_para_attr(key, view) if base_style is not None else None

    def get_list_internal(self) -> 'List':
        from aspose.words_foss.model.formatting import paraattr

        if self._Style__para_pr[paraattr.ListId] is not None:
            list_id = int(self._Style__para_pr[paraattr.ListId])

            if (list_id != 0) and (self.document is not None):
                return self.document.lists.get_list_by_list_id(list_id)

        return None

    def get_name_with_aliases(self) -> str:
        aliases = self.styles.get_aliases(self, False)
        if not stringutil.has_chars(aliases):
            return self.name
        return f"{self.name},{aliases}"

    def get_para_attr(self, key: int, view: RevisionsView) -> object:
        c = _conversion_cache.CURRENT.get()
        if c is None:
            return self._get_para_attr_port(key, view)
        ck = (id(self), key, view)
        value = c.style_para.get(ck, _conversion_cache.MISS)
        if value is _conversion_cache.MISS:
            value = c.style_para[ck] = self._get_para_attr_port(key, view)
            c.hold(self)
        return value

    def _get_para_attr_port(self, key: int, view: RevisionsView) -> object:
        value = self._Style__para_pr.get_direct_attr(key, view)
        return value if value is not None else self.get_inherited_para_attr(key, view)

    @property
    def list(self) -> 'List':
        from aspose.words_foss.model.styles import styletype

        if self._Style__type != styletype.StyleType.List:
            return None

        if self.document is None:
            return None

        return self.document.lists.fetch_list_by_list_id(self._Style__para_pr.list_id)

    def remove(self) -> None:
        self.styles.remove(self.name)

    @overload
    def remove_magic_font_size(self) -> None: ...
    @overload
    def remove_magic_font_size(runPr: RunPr, key: int, /) -> None: ...
    def remove_magic_font_size(self, runPr: RunPr = ..., key: int = ..., /) -> None:
        from aspose.words_foss.model.styles.style import Style

        if isinstance(self, Style):
            from aspose.words_foss.model.formatting import fontattr

            Style.remove_magic_font_size(self.run_pr, fontattr.Size)
            Style.remove_magic_font_size(self.run_pr, fontattr.SizeBi)
            return

        # The static overload: self is the RunPr, and runPr holds the key.
        run_pr = self
        key_value = runPr
        size_obj = run_pr.get_direct_attr(key_value)
        if (size_obj is not None) and (int(size_obj) == 3276):
            run_pr.remove(key_value)

    def remove_number_revision(self) -> None:
        from aspose.words_foss.model.formatting import revisionattr

        self.para_pr.remove(revisionattr.NumberRevision)

    def remove_run_pr_istd_that_points_to_para_style(self, warningCallback: IWarningCallback) -> None:
        from aspose.words_foss.model.formatting import fontattr
        from aspose.words_foss.model.styles import styletype
        from aspose.words_foss.model.document import warningstrings

        if (self.type_ == styletype.StyleType.Paragraph) and (self.run_pr.istd == self.istd):
            self.warn_unexpected(warningCallback, warningstrings.InvalidParagraphStyleIstd, self.name)
            self.run_pr.remove(fontattr.Istd)

    def to_string(self) -> str:
        return self.name

    def validate(self, warningCallback: IWarningCallback) -> None:
        self.remove_run_pr_istd_that_points_to_para_style(warningCallback)
        self.fix_up_non_existent_linked_style(warningCallback)
        self.remove_number_revision()
        self.remove_magic_font_size()
        self.check_reserved_style_index(warningCallback)
        self.validate_table_normal()

        # WORDSNET-9944 If OutlineLevel was not read for style IDs from Heading1 through Heading9,
        # then sets it to a corresponding value between 1 and 9, as MS Word behaves.
        self.fix_up_outline_level()
        self.validate_outline_level(warningCallback)

    def validate_outline_level(self, warningCallback: IWarningCallback) -> None:
        from aspose.words_foss.model.text import outlinelevel
        from aspose.words_foss.model.formatting import paraattr
        from aspose.words_foss.model.document import warningstrings

        # WORDSNET-10141 According to MSW behavior, all incorrect values of OutlineLevel just removed from document.
        outline_level = self.para_pr.outline_level
        if ((outline_level < outlinelevel.OutlineLevel.Level1)
                or (outlinelevel.OutlineLevel.BodyText < outline_level)):
            self.para_pr.remove(paraattr.OutlineLevel)
            self.warn_unexpected(warningCallback, warningstrings.InvalidStyleOutlineLevel, self.name)

    @staticmethod
    def warn_unexpected(warningCallback: IWarningCallback, description: str, *args: object) -> None:
        from aspose.words_foss.model.warnings import warningutil

        warningutil.warn_unexpected(warningCallback, description, *args)


from inspect import getattr_static as _static

Style_partial_part_4.equals = _api.keywords(_static(Style_partial_part_4, 'equals'), False, [['style'], ['style', 'alreadyCompared']])
