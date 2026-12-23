from __future__ import annotations
import copy
from typing import TYPE_CHECKING

from aspose.words_foss.model.text.outlinelevel import OutlineLevel
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from aspose.words_foss.model.styles.styletype import StyleType
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.formatting import tableattr
    from aspose.words_foss.model.tables import tablepr
    from aspose.words_foss.model.text.frameformat import FrameFormat
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    tableattr = _lazy_import(globals(), 'tableattr', 'aspose.words_foss.model.formatting', 'tableattr')
    tablepr = _lazy_import(globals(), 'tablepr', 'aspose.words_foss.model.tables', 'tablepr')
    FrameFormat = _lazy_import(globals(), 'FrameFormat', 'aspose.words_foss.model.text.frameformat', 'FrameFormat')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.styles.style import Style


class Style_partial_part_1:
    def clear_caches(self) -> None:
        self._Style__font_cache = None
        self._Style__paragraph_format_cache = None
        self._Style__frame_format_cache = None
        self._Style__list_format_cache = None

    def clone(self) -> 'Style':
        lhs = copy.copy(self)
        lhs._Style__para_pr = attrcollectionextension.clone(self._Style__para_pr)
        lhs._Style__run_pr = attrcollectionextension.clone(self._Style__run_pr)
        lhs._Style__styles = None
        lhs.clear_caches()
        lhs._Style__cloned_from_sti = self._Style__sti
        return lhs

    @property
    def document(self) -> 'DocumentBase':
        if self._Style__styles is None:
            return None
        return self._Style__styles.document

    def fix_up_outline_level(self) -> None:
        if not self.is_heading:
            return
        current_outline_lvl = int(self.style_identifier) - int(StyleIdentifier.Heading1)
        value = self._Style__para_pr[paraattr.OutlineLevel]
        if value is None or int(value) != current_outline_lvl:
            self._Style__para_pr.outline_level = OutlineLevel(current_outline_lvl)

    @property
    def font(self) -> 'Font':
        from aspose.words_foss.model.text.font import Font

        if self._Style__type == StyleType.List:
            return None
        if self._Style__font_cache is None:
            self._Style__font_cache = Font(self, self._Style__styles.document)
        return self._Style__font_cache

    @property
    def frame_format(self) -> FrameFormat:
        if self._Style__type == StyleType.Character or self._Style__type == StyleType.List:
            return None
        if self._Style__frame_format_cache is None:
            self._Style__frame_format_cache = FrameFormat(self)
        return self._Style__frame_format_cache

    @property
    def is_heading(self) -> bool:
        return (self.style_identifier >= StyleIdentifier.Heading1) and (
            self.style_identifier <= StyleIdentifier.Heading9
        )

    @property
    def list_format(self) -> 'ListFormat':
        from aspose.words_foss.model.text.listformat import ListFormat

        if self._Style__type != StyleType.Paragraph:
            return None
        if self.document is None:
            return None
        if self._Style__list_format_cache is None:
            self._Style__list_format_cache = ListFormat(self, self, self.document.lists)
        return self._Style__list_format_cache

    @property
    def para_pr(self) -> 'ParaPr':
        return self._Style__para_pr

    @para_pr.setter
    def para_pr(self, value: 'ParaPr') -> None:
        self._Style__para_pr = value

    @property
    def paragraph_format(self) -> 'ParagraphFormat':
        from aspose.words_foss.model.text.paragraphformat import ParagraphFormat

        if self._Style__type == StyleType.Character or self._Style__type == StyleType.List:
            return None
        if self._Style__paragraph_format_cache is None:
            self._Style__paragraph_format_cache = ParagraphFormat(self, self.styles)
        return self._Style__paragraph_format_cache

    @property
    def run_pr(self) -> 'RunPr':
        return self._Style__run_pr

    @run_pr.setter
    def run_pr(self, value: 'RunPr') -> None:
        self._Style__run_pr = value

    def set_para_attr(self, key: int, value: object) -> None:
        self._Style__para_pr.set_attr(key, value)

    def set_run_attr(self, key: int, value: object) -> None:
        self._Style__run_pr.set_attr(key, value)

    def set_styles(self, styles: 'StyleCollection') -> None:
        self._Style__styles = styles

    @property
    def styles(self) -> 'StyleCollection':
        return self._Style__styles

    def validate_table_normal(self) -> None:
        if self.style_identifier == StyleIdentifier.TableNormal:
            self._Style__run_pr.clear()
            self._Style__para_pr.clear()

            # WORDSNET-23617 Force TableNormal to have defaults.
            table_normal = self
            table_pr = table_normal.table_pr

            # WORDSNET-27641 Remove borders and conditional formatting from TableNormal style.
            for key in tablepr.TablePr.PossibleBorderKeys.values:
                table_pr.remove(key)

            table_normal.conditional_styles.clear()

            table_pr.set_attr(tableattr.LeftPadding, 108)
            table_pr.set_attr(tableattr.RightPadding, 108)
            table_pr.set_attr(tableattr.TopPadding, 0)
            table_pr.set_attr(tableattr.BottomPadding, 0)
            table_pr.set_attr(tableattr.LeftIndent, 0)