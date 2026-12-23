from __future__ import annotations
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.styles.latentstyle import LatentStyle


class LatentStyles_partial_part_4:
    @property
    def default_locked_state(self) -> bool:
        return self._LatentStyles__default_locked_state

    @default_locked_state.setter
    def default_locked_state(self, value: bool) -> None:
        self._LatentStyles__default_locked_state = value

    @property
    def default_quick_format(self) -> bool:
        return self._LatentStyles__default_quick_format

    @default_quick_format.setter
    def default_quick_format(self, value: bool) -> None:
        self._LatentStyles__default_quick_format = value

    @property
    def default_semi_hidden(self) -> bool:
        return self._LatentStyles__default_semi_hidden

    @default_semi_hidden.setter
    def default_semi_hidden(self, value: bool) -> None:
        self._LatentStyles__default_semi_hidden = value

    @property
    def default_ui_priority(self) -> int:
        return self._LatentStyles__default_ui_priority

    @default_ui_priority.setter
    def default_ui_priority(self, value: int) -> None:
        self._LatentStyles__default_ui_priority = value

    @property
    def default_unhide_when_used(self) -> bool:
        return self._LatentStyles__default_unhide_when_used

    @default_unhide_when_used.setter
    def default_unhide_when_used(self, value: bool) -> None:
        self._LatentStyles__default_unhide_when_used = value

    def equals_default(self, latentStyle: LatentStyle) -> bool:
        return (
            (latentStyle.locked == self.default_locked_state)
            and (latentStyle.quick_style == self.default_quick_format)
            and (latentStyle.semi_hidden == self.default_semi_hidden)
            and (latentStyle.ui_priority == self.default_ui_priority)
            and (latentStyle.unhide_when_used == self.default_unhide_when_used)
        )

    def init_to_word_2003_default(self) -> None:
        self._LatentStyles__default_ui_priority = 0
        self._LatentStyles__default_semi_hidden = False
        self._LatentStyles__default_unhide_when_used = False

        self._LatentStyles__items.clear()

        self.add_default(StyleIdentifier.Normal, 0, False, False, True)
        self.add_default(StyleIdentifier.Heading1, 0, False, False, True)
        self.add_default(StyleIdentifier.Heading2, 0, True, True, True)
        self.add_default(StyleIdentifier.Heading3, 0, True, True, True)
        self.add_default(StyleIdentifier.Heading4, 0, True, True, True)
        self.add_default(StyleIdentifier.Heading5, 0, True, True, True)
        self.add_default(StyleIdentifier.Heading6, 0, True, True, True)
        self.add_default(StyleIdentifier.Heading7, 0, True, True, True)
        self.add_default(StyleIdentifier.Heading8, 0, True, True, True)
        self.add_default(StyleIdentifier.Heading9, 0, True, True, True)
        self.add_default(StyleIdentifier.Caption, 0, True, True, True)
        self.add_default(StyleIdentifier.Title, 0, False, False, True)
        self.add_default(StyleIdentifier.Subtitle, 0, False, False, True)
        self.add_default(StyleIdentifier.Strong, 0, False, False, True)
        self.add_default(StyleIdentifier.Emphasis, 0, False, False, True)

        self.add_common_defaults()

    def init_to_word_2007_default(self) -> None:
        self._LatentStyles__items.clear()

        self.add_default(StyleIdentifier.Normal, 0, False, False, True)
        self.add_default(StyleIdentifier.Heading1, 9, False, False, True)
        self.add_default(StyleIdentifier.Heading2, 9, True, True, True)
        self.add_default(StyleIdentifier.Heading3, 9, True, True, True)
        self.add_default(StyleIdentifier.Heading4, 9, True, True, True)
        self.add_default(StyleIdentifier.Heading5, 9, True, True, True)
        self.add_default(StyleIdentifier.Heading6, 9, True, True, True)
        self.add_default(StyleIdentifier.Heading7, 9, True, True, True)
        self.add_default(StyleIdentifier.Heading8, 9, True, True, True)
        self.add_default(StyleIdentifier.Heading9, 9, True, True, True)
        self.add_default(StyleIdentifier.Toc1, 39, True, True, False)
        self.add_default(StyleIdentifier.Toc2, 39, True, True, False)
        self.add_default(StyleIdentifier.Toc3, 39, True, True, False)
        self.add_default(StyleIdentifier.Toc4, 39, True, True, False)
        self.add_default(StyleIdentifier.Toc5, 39, True, True, False)
        self.add_default(StyleIdentifier.Toc6, 39, True, True, False)
        self.add_default(StyleIdentifier.Toc7, 39, True, True, False)
        self.add_default(StyleIdentifier.Toc8, 39, True, True, False)
        self.add_default(StyleIdentifier.Toc9, 39, True, True, False)
        self.add_default(StyleIdentifier.Caption, 35, True, True, True)
        self.add_default(StyleIdentifier.Title, 10, False, False, True)
        self.add_default(StyleIdentifier.DefaultParagraphFont, 1, True, True, False)
        self.add_default(StyleIdentifier.Subtitle, 11, False, False, True)
        self.add_default(StyleIdentifier.Strong, 22, False, False, True)
        self.add_default(StyleIdentifier.Emphasis, 20, False, False, True)
        self.add_default(StyleIdentifier.TableGrid, 59, False, False, False)

        self.add_common_defaults()

    def is_customized(self) -> bool:
        return (
            not self.is_word_2003_default()
            and not self.is_word_2007_default()
            and not self.is_word_2013_default()
            and not self.is_word_2019_default()
        )

    def is_word_2003_default(self) -> bool:
        from aspose.words_foss.model.styles.latentstyles import LatentStyles

        def_latent_styles = LatentStyles()
        def_latent_styles.init_to_word_2003_default()

        return self.equals(def_latent_styles)

    def is_word_2007_default(self) -> bool:
        from aspose.words_foss.model.styles.latentstyles import LatentStyles

        def_latent_styles = LatentStyles()
        def_latent_styles.init_to_word_2007_default()

        return self.equals(def_latent_styles)

    def is_word_2013_default(self) -> bool:
        from aspose.words_foss.model.styles.latentstyles import LatentStyles

        def_latent_styles = LatentStyles()
        def_latent_styles.init_to_word_2013_default()

        return self.equals(def_latent_styles)

    def is_word_2019_default(self) -> bool:
        from aspose.words_foss.model.styles.latentstyles import LatentStyles

        def_latent_styles = LatentStyles()
        def_latent_styles.init_to_word_2019_default()

        return self.equals(def_latent_styles)