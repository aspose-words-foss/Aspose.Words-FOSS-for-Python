from __future__ import annotations
from aspose.foundation.base import debug
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from aspose.words_foss.model.styles.styletype import StyleType
from aspose.words_foss import _conversion_cache
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import stringutil
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.document.iwarningcallback import IWarningCallback
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningstrings import ReservedStyleIndexUsed
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    ReservedStyleIndexUsed = _lazy_import(globals(), 'ReservedStyleIndexUsed', 'aspose.words_foss.model.document.warningstrings', 'ReservedStyleIndexUsed')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class Style_partial_part_3:
    @property
    def base_style_name(self) -> str:
        base_style = self.get_base_style()
        return base_style.name if base_style is not None else ""

    @base_style_name.setter
    def base_style_name(self, value: str) -> None:
        if value is None:
            raise ArgumentNullException("value")

        # andrnosk: WORDSNET-7403 Add StyleType.Table to this condition, because BaseStyleName
        # is allowed for table styles.
        if (self._Style__type != StyleType.Character
                and self._Style__type != StyleType.Paragraph
                and self._Style__type != StyleType.Table):
            raise InvalidOperationException(
                "This property is only allowed for character, paragraph and table styles.")

        if (self._Style__sti == StyleIdentifier.Normal
                or self._Style__sti == StyleIdentifier.DefaultParagraphFont):
            raise InvalidOperationException(
                "The built-in styles Normal and Default Paragraph Font cannot be based on any style.")

        from aspose.words_foss.model.styles import styleindex

        if value == "":
            self._Style__based_on_istd = styleindex.Nil
        else:
            proposed_base_style = self._Style__styles.fetch_by_name(value)
            self.verify_suitable_as_base_style(proposed_base_style, True)
            self._Style__based_on_istd = proposed_base_style.istd

    def check_reserved_style_index(self, warningCallback: IWarningCallback) -> None:
        from aspose.words_foss.model.styles.style import Style
        from aspose.words_foss.model.styles import styleindex

        # Word fix it when resaves, for the speed reason we don't fix it immediately because whole DOM update is needed.
        # So log warnings only and update styles in DocumentValidator.
        if self.istd == styleindex.Normal and self.style_identifier != StyleIdentifier.Normal:
            Style.warn(warningCallback, WarningType.UnexpectedContent, WarningSource.Validator,
                       ReservedStyleIndexUsed.format("Normal", self.name))

        if (self.istd == styleindex.DefaultParagraphFont
                and self.style_identifier != StyleIdentifier.DefaultParagraphFont):
            Style.warn(warningCallback, WarningType.UnexpectedContent, WarningSource.Validator,
                       ReservedStyleIndexUsed.format("DefaultParagraphFont", self.name))

    def get_font_attr(self, key: int, isAllowDefault: bool) -> object:
        c = _conversion_cache.CURRENT.get()
        if c is None:
            return self._get_font_attr_port(key, isAllowDefault)
        ck = (id(self), key, isAllowDefault)
        value = c.style_font.get(ck, _conversion_cache.MISS)
        if value is _conversion_cache.MISS:
            value = c.style_font[ck] = self._get_font_attr_port(key, isAllowDefault)
            c.hold(self)
        return value

    def _get_font_attr_port(self, key: int, isAllowDefault: bool) -> object:
        from aspose.words_foss.model.formatting.attrboolex import AttrBoolEx

        # Word ignores all formatting from DefaultParagraphFont.
        if self._Style__sti != StyleIdentifier.DefaultParagraphFont:
            value = self._Style__run_pr.get_direct_attr(key)
            if value is not None:
                # The value is specified directly, but might need to be resolved using parent values.
                if isinstance(value, AttrBoolEx):
                    return value.resolve_fetch_inherited_run_attr(self, key)
                else:
                    # The value is specified and does not need any special handling.
                    return value

        # The value is not specified in this style, get it from parents.
        return self.get_inherited_font_attr(key, isAllowDefault)

    def get_inherited_font_attr(self, key: int, isAllowDefault: bool) -> object:
        base_style = self.get_base_style()
        if base_style is not None:
            # Parent style is available, get the value from it.
            return base_style.get_font_attr(key, isAllowDefault)
        else:
            # No more parent styles, look up in defaults if allowed.
            if isAllowDefault:
                return self._Style__styles.default_run_pr.fetch_attr(key)
            else:
                return None

    @property
    def linked_style_name(self) -> str:
        from aspose.words_foss.model.styles import styleindex

        result = ""
        if self.linked_istd != styleindex.Nil:
            style = self.document.styles.get_by_istd(self.linked_istd, False)
            if style is not None:
                result = style.name

        return result

    @linked_style_name.setter
    def linked_style_name(self, value: str) -> None:
        from aspose.words_foss.model.styles import styleindex

        if value is None:
            raise ArgumentNullException("value")

        if value == "":
            self.update_linked_style_links(None)
            self.linked_istd = styleindex.Nil
        else:
            proposed_linked_style = self._Style__styles.fetch_by_name(value)

            if not (
                (self._Style__type == StyleType.Paragraph
                 and proposed_linked_style.type_ == StyleType.Character)
                or (self._Style__type == StyleType.Character
                    and proposed_linked_style.type_ == StyleType.Paragraph)
            ):
                raise InvalidOperationException("Only the paragraph and the character styles can be linked.")

            if (proposed_linked_style.style_identifier == StyleIdentifier.DefaultParagraphFont
                    or self.style_identifier == StyleIdentifier.DefaultParagraphFont):
                raise InvalidOperationException("Default paragraph font cannot be linked style.")

            self.update_linked_style_links(proposed_linked_style)
            self.linked_istd = proposed_linked_style.istd

    @property
    def name(self) -> str:
        return self._Style__name

    @name.setter
    def name(self, value: str) -> None:
        from aspose.words_foss.model.styles import styleindex

        if not stringutil.has_chars(value):
            raise ArgumentException("Style name can not be empty.")

        if value == self._Style__name:
            # if renaming to same name, skip unnecessary operations.
            return


        # Check if old or new name value belongs to built-in styles.
        # Some istd are reserved for built-in styles, if the new name is reserved for built-in style,
        # or existing style was built-in, we have to tweak related
        # style properties including sti and istd.

        old_style = self._Style__styles.get_by_name(value, False)
        sti = styleindex.built_in_style_name_english(value)
        if sti != StyleIdentifier.User:
            # 1) new name = built-in. we have to make a built-in style out of original.
            styleindex.convert_to_built_in_style(self, sti, old_style, True)
        elif self.built_in:
            # 2) old name = built-in style, new name = regular.
            styleindex.convert_to_regular_style(self, old_style)
        else:
            if old_style is not None:
                # if style with such name exists, we override old style with new one.
                if self.type_ != StyleType.Character and self._Style__para_pr.list_id > 0:
                    lst = self.document.lists.fetch_list_by_list_id(self._Style__para_pr.list_id)
                    for level in lst.list_levels:
                        if level.para_style_istd == self.istd:
                            level.para_style_istd = old_style.istd

                # use istd of old style for new style, update collection maps.
                self.set_istd(old_style.istd, True)

        self.set_name_core(value, True)

    @property
    def next_paragraph_style_name(self) -> str:
        next_style = self.get_next_style()
        return next_style.name if next_style is not None else ""

    @next_paragraph_style_name.setter
    def next_paragraph_style_name(self, value: str) -> None:
        if self._Style__type != StyleType.Paragraph:
            raise InvalidOperationException("This property is allowed only for paragraph styles.")

        argumentutil.check_has_chars(value, "value")

        style = self._Style__styles.fetch_by_name(value)
        self._Style__next_istd = style.istd