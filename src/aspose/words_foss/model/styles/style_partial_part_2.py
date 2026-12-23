from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.styles.conditionalstyletype import ConditionalStyleType
from aspose.words_foss.model.styles.styletype import StyleType
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.styles import styleindex
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.document.warninginfo import WarningInfo
else:
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    WarningInfo = _lazy_import(globals(), 'WarningInfo', 'aspose.words_foss.model.document.warninginfo', 'WarningInfo')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.iwarningcallback import IWarningCallback
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.model.styles.style import Style
    from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType


class Style_partial_part_2:
    def add_alias(self, alias: str) -> None:
        self._Style__styles.add_alias(self, alias)

    @property
    def aliases(self) -> list[str]:
        return self.get_aliases_internal()

    @property
    def automatically_update(self) -> bool:
        return self._Style__automatically_update

    @automatically_update.setter
    def automatically_update(self, value: bool) -> None:
        self._Style__automatically_update = value

    @property
    def based_on_istd(self) -> int:
        if self.istd == styleindex.DefaultParagraphFont:
            return styleindex.Nil
        return self._Style__based_on_istd

    @based_on_istd.setter
    def based_on_istd(self, value: int) -> None:
        self._Style__based_on_istd = value
        self.fix_up_shallow_circular_references()

    def copy_generics(self, srcStyle: Style) -> None:
        self.is_quick_style = srcStyle.is_quick_style
        self.automatically_update = srcStyle.automatically_update
        self.locked = srcStyle.locked
        self.unhide_when_used = srcStyle.unhide_when_used
        self.personal_compose = srcStyle.personal_compose
        self.personal_reply = srcStyle.personal_reply
        self.personal = srcStyle.personal
        self.lids_set = srcStyle.lids_set

    @overload
    @staticmethod
    def create(styleType: StyleType, /) -> Style: ...
    @overload
    @staticmethod
    def create(styleType: StyleType, istd: int, sti: StyleIdentifier, name: str, /) -> Style: ...
    @staticmethod
    def create(styleType: StyleType, istd: int = ..., sti: StyleIdentifier = ..., name: str = ..., /) -> Style:
        from aspose.words_foss.model.styles.style import Style
        from aspose.words_foss.model.styles.tablestyle import TableStyle

        if styleType == StyleType.Character or styleType == StyleType.Paragraph or styleType == StyleType.List:
            style = Style(styleType)
        elif styleType == StyleType.Table:
            style = TableStyle()
        else:
            raise InvalidOperationException("Unknown style type.")
        if istd is ...:
            return style
        style._Style__istd = istd
        style._Style__sti = sti
        style._Style__name = name
        style._Style__next_istd = istd
        return style

    def direct_formatting_equals(self, style: Style) -> bool:
        from aspose.words_foss.model.styles.style import Style

        ignorable = Style.ComparisonIgnorableKeys
        style_type = self.type_
        if style_type == StyleType.Character:
            return self.run_pr.equals(style.run_pr, ignorable)
        if style_type == StyleType.Paragraph:
            return self.run_pr.equals(style.run_pr, ignorable) and self.para_pr.equals(style.para_pr, ignorable)
        if style_type == StyleType.Table:
            table_style_a = self
            table_style_b = style
            conditional_styles_a = table_style_a.conditional_styles
            conditional_styles_b = table_style_b.conditional_styles
            for type_ in ConditionalStyleType:
                if not conditional_styles_a.contains_conditional_style(type_) and not conditional_styles_b.contains_conditional_style(type_):
                    continue
                if not conditional_styles_a[type_].equals(conditional_styles_b[type_]):
                    return False
            return (
                table_style_a.run_pr.equals(table_style_b.run_pr, ignorable)
                and table_style_a.para_pr.equals(table_style_b.para_pr, ignorable)
                and table_style_a.cell_pr.equals(table_style_b.cell_pr, ignorable)
                and table_style_a.row_pr.equals(table_style_b.row_pr, ignorable)
                and table_style_a.table_pr.equals(table_style_b.table_pr, ignorable)
            )
        if style_type == StyleType.List:
            # Lists are compared in special way separately in EqualsCore().
            return True
        raise InvalidOperationException(f"Unexpected style type '{style_type.name}'.")

    def fix_up_based_on_circular_references(self) -> None:
        if not self.verify_suitable_as_base_style(self.get_base_style(), False):
            self._Style__based_on_istd = styleindex.Nil

    def fix_up_based_on_missing(self) -> None:
        from aspose.words_foss.model.styles.stylecollection import StyleCollection

        allow_auto_create = self._Style__based_on_istd < StyleCollection.MaxFixedIstd
        if (
            self._Style__based_on_istd != styleindex.Nil
            and self._Style__styles.get_by_istd(self._Style__based_on_istd, allow_auto_create) is None
        ):
            self._Style__based_on_istd = styleindex.Nil

    def fix_up_shallow_circular_references(self) -> None:
        if self._Style__based_on_istd == self._Style__istd:
            self._Style__based_on_istd = styleindex.Nil
        if self._Style__linked_istd == self._Style__istd:
            self._Style__linked_istd = styleindex.Nil

    def generic_equals(self, style: Style) -> bool:
        # Ignore Istd, Rsid, UIPriority, Hidden, SemiHidden, IsHidden, Name and NextParagraphName, Identifier.
        return (
            self.type_ == style.type_
            and self.is_heading == style.is_heading
            and self.is_quick_style == style.is_quick_style
            and self.automatically_update == style.automatically_update
            and self.locked == style.locked
            and self.unhide_when_used == style.unhide_when_used
            and self.personal_compose == style.personal_compose
            and self.personal_reply == style.personal_reply
            and self.personal == style.personal
            and self.lids_set == style.lids_set
            and self.is_top_level_para_style == style.is_top_level_para_style
            and self.has_revisions == style.has_revisions
        )

    def get_aliases_internal(self) -> list[str]:
        aliases = self.styles.get_aliases(self, False)
        return [part for part in aliases.split(",") if part != ""]

    def get_base_style(self) -> Style:
        from aspose.words_foss.model.styles.stylecollection import StyleCollection

        self.fix_up_shallow_circular_references()

        # WORDSNET-23283 DefaultParagraphFont style cannot be based on another style.
        if self.istd == styleindex.DefaultParagraphFont:
            return None

        if self._Style__based_on_istd == styleindex.Nil:
            return None

        # WORDSNET-27108 Check that BaseStyle exists in the style collection.
        if self._Style__based_on_istd > StyleCollection.MaxFixedIstd:
            if self._Style__styles.get_by_istd(self._Style__based_on_istd, False) is None:
                return None

        return self._Style__styles.fetch_by_istd(self._Style__based_on_istd, styleindex.Nil)

    @overload
    def get_direct_para_attr(self, key: int, /) -> object: ...
    @overload
    def get_direct_para_attr(self, key: int, revisionsView: RevisionsView, /) -> object: ...
    def get_direct_para_attr(self, key: int, revisionsView: RevisionsView = ..., /) -> object:
        if revisionsView is ...:
            return self._Style__para_pr.get_direct_attr(key)
        return self._Style__para_pr.get_direct_attr(key, revisionsView)

    @overload
    def get_direct_run_attr(self, key: int, /) -> object: ...
    @overload
    def get_direct_run_attr(self, key: int, revisionsView: RevisionsView, /) -> object: ...
    def get_direct_run_attr(self, key: int, revisionsView: RevisionsView = ..., /) -> object:
        if revisionsView is ...:
            return self._Style__run_pr.get_direct_attr(key)
        return self._Style__run_pr.get_direct_attr(key, revisionsView)

    def get_linked_style(self) -> Style:
        self.fix_up_shallow_circular_references()
        if self._Style__linked_istd != styleindex.Nil:
            return self._Style__styles.fetch_by_istd(self._Style__linked_istd, styleindex.Nil)
        return None

    def get_next_style(self) -> Style:
        # RESILIENCY WORDSNET-5736 The problem occurred because mNextIstd refers to non-existing style.
        # In this case we tried to get the default style, but since we used StyleIndex.Nil as default we got nothing.
        # Fixed by using the current style istd as default style.
        if self._Style__next_istd != styleindex.Nil:
            return self._Style__styles.fetch_by_istd(self._Style__next_istd, self._Style__istd)
        return None

    @property
    def has_empty_format_revision(self) -> bool:
        return self.run_pr.has_empty_format_revision or self.para_pr.has_empty_format_revision

    def has_formatting(self) -> bool:
        if self._Style__para_pr.count > 0:
            return True
        if self._Style__run_pr.count > 0:
            return True
        return False

    @property
    def has_revisions(self) -> bool:
        return self.run_pr.has_format_revision or self.para_pr.has_format_revision

    @property
    def is_inherit_run_and_para_formatting(self) -> bool:
        from aspose.words_foss.model.styles.tablestyle import TableStyle

        table_style = self if isinstance(self, TableStyle) else None

        # This logic is applied for table styles only.
        if table_style is None:
            return True

        # If any of paragraph or text formatting specified for whole table.
        if table_style.para_pr.count > 0 or table_style.run_pr.count > 0:
            return True

        for conditional_style in table_style.conditional_styles.defined_styles:
            # Or any of paragraph or text formatting specified for conditional formatting.
            if conditional_style.para_pr.count > 0 or conditional_style.run_pr.count > 0:
                return True

        # Otherwise for unknown reason base table styles formatting is not inherited.
        return False

    @property
    def is_quick_style(self) -> bool:
        return self._Style__is_quick_style

    @is_quick_style.setter
    def is_quick_style(self, value: bool) -> None:
        self._Style__is_quick_style = value

    @property
    def is_top_level_para_style(self) -> bool:
        return self.type_ == StyleType.Paragraph and self.based_on_istd == styleindex.Nil

    @property
    def istd(self) -> int:
        return self._Style__istd

    @property
    def lids_set(self) -> bool:
        return self._Style__lids_set

    @lids_set.setter
    def lids_set(self, value: bool) -> None:
        self._Style__lids_set = value

    @property
    def linked_istd(self) -> int:
        return self._Style__linked_istd

    @linked_istd.setter
    def linked_istd(self, value: int) -> None:
        self._Style__linked_istd = value
        self.fix_up_shallow_circular_references()

    @property
    def locked(self) -> bool:
        return self._Style__locked

    @locked.setter
    def locked(self, value: bool) -> None:
        self._Style__locked = value

    @property
    def next_istd(self) -> int:
        return self._Style__next_istd

    @next_istd.setter
    def next_istd(self, value: int) -> None:
        self._Style__next_istd = value

    @property
    def personal(self) -> bool:
        return self._Style__personal

    @personal.setter
    def personal(self, value: bool) -> None:
        self._Style__personal = value

    @property
    def personal_compose(self) -> bool:
        return self._Style__personal_compose

    @personal_compose.setter
    def personal_compose(self, value: bool) -> None:
        self._Style__personal_compose = value

    @property
    def personal_reply(self) -> bool:
        return self._Style__personal_reply

    @personal_reply.setter
    def personal_reply(self, value: bool) -> None:
        self._Style__personal_reply = value

    @overload
    def set_istd(self, istd: int, /) -> None: ...
    @overload
    def set_istd(self, istd: int, updateStyleCollection: bool, /) -> None: ...
    def set_istd(self, istd: int, updateStyleCollection: bool = ..., /) -> None:
        if updateStyleCollection is not ... and updateStyleCollection:
            self._Style__styles.update_istd_map(self, self.istd, istd)

        self._Style__istd = istd
        self.fix_up_shallow_circular_references()

        # The style identifier is also stored in the paragraph or character properties appropriately.
        style_type = self._Style__type
        if style_type == StyleType.Paragraph or style_type == StyleType.List:
            self._Style__para_pr.istd = istd
        elif style_type == StyleType.Character:
            self._Style__run_pr.istd = istd

    @overload
    def set_name_core(self, value: str, updateStyleCollection: bool, /) -> None: ...
    @overload
    def set_name_core(self, value: str, /) -> None: ...
    def set_name_core(self, value: str, updateStyleCollection: bool = ..., /) -> None:
        if updateStyleCollection is not ... and updateStyleCollection:
            self._Style__styles.update_name_map(self, self._Style__name, value)
        self._Style__name = value

    @overload
    def set_style_identifier(self, sti: StyleIdentifier, /) -> None: ...
    @overload
    def set_style_identifier(self, sti: StyleIdentifier, updateStyleCollection: bool, /) -> None: ...
    def set_style_identifier(self, sti: StyleIdentifier, updateStyleCollection: bool = ..., /) -> None:
        if updateStyleCollection is not ... and updateStyleCollection:
            self._Style__styles.update_sti_map(self, self.style_identifier, sti)
        self._Style__sti = sti

    @property
    def type_(self) -> StyleType:
        return self._Style__type

    @property
    def unhide_when_used(self) -> bool:
        return self._Style__unhide_when_used

    @unhide_when_used.setter
    def unhide_when_used(self, value: bool) -> None:
        self._Style__unhide_when_used = value

    def update_linked_style_links(self, linkedStyle: Style) -> None:
        if self.linked_istd != styleindex.Nil:
            current_linked_style = self._Style__styles.fetch_by_istd(self.linked_istd, self._Style__istd)
            current_linked_style.linked_istd = styleindex.Nil

        if linkedStyle is None:
            return

        if linkedStyle.linked_istd != styleindex.Nil:
            current_linked_style = self._Style__styles.fetch_by_istd(linkedStyle.linked_istd, self._Style__istd)
            current_linked_style.linked_istd = styleindex.Nil

        linkedStyle.linked_istd = self._Style__istd

    def verify_suitable_as_base_style(self, proposedBaseStyle: Style, isThrow: bool) -> bool:
        while proposedBaseStyle is not None:
            # Verify that we are basing on the style of the same type.
            if proposedBaseStyle._Style__type != self._Style__type:
                if isThrow:
                    raise InvalidOperationException("Cannot base a style on a style of different type.")
                return False

            # Verify that setting the new base style will not create a circular dependency.
            if proposedBaseStyle._Style__istd == self._Style__istd:
                if isThrow:
                    raise InvalidOperationException("This operation will create a circular reference between styles.")
                return False

            proposedBaseStyle = proposedBaseStyle.get_base_style()
        return True

    @staticmethod
    def warn(warningCallback: IWarningCallback, warningType: WarningType, warningSource: WarningSource, description: str) -> None:
        if warningCallback is not None:
            warningCallback.warning(WarningInfo(warningType, warningSource, description))