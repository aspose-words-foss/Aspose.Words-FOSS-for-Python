from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.selectors.cssselector import CssSelector
    from aspose.words_foss.rw.html.css.rules.cssstylerule import CssStyleRule
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssverticalalign import CssVerticalAlign
    from aspose.words_foss.model.revisions.editrevision import EditRevision
    from aspose.words_foss.rw.html.css.documentstyleresolver.backgroundresolver.elementbackgroundinfo import ElementBackgroundInfo


class CssStyleTracker_partial_part_1:
    @property
    def background(self) -> ElementBackgroundInfo:
        return self._CssStyleTracker__background_resolver.current_element_background

    @property
    def current_element_selectors(self) -> list[CssSelector]:
        return self._CssStyleTracker__css_resolver.get_selectors()

    @property
    def document_style_rules(self) -> list[CssStyleRule]:
        return self._CssStyleTracker__style_rules

    @property
    def element_deletion_revision(self) -> EditRevision:
        return self._CssStyleTracker__attribute_resolver.deletion_revision

    @property
    def element_insertion_revision(self) -> EditRevision:
        return self._CssStyleTracker__attribute_resolver.insertion_revision

    @property
    def locale_id(self) -> int:
        return self._CssStyleTracker__attribute_resolver.locale_id

    @property
    def locale_id_bi(self) -> int:
        return self._CssStyleTracker__attribute_resolver.locale_id_bi

    @property
    def locale_id_far_east(self) -> int:
        return self._CssStyleTracker__attribute_resolver.locale_id_far_east

    @property
    def sub_sup_script(self) -> CssVerticalAlign:
        return self._CssStyleTracker__sup_sub_script_resolver.current_element_info