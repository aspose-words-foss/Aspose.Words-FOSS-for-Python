from __future__ import annotations
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.text.inline import Inline
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    Inline = _lazy_import(globals(), 'Inline', 'aspose.words_foss.model.text.inline', 'Inline')


class FieldToc_partial_part_2:
    def before_unlink(self) -> None:
        for node in self.get_field_result_range():
            inline = node if isinstance(node, Inline) else None
            if inline is not None and inline.font.style_identifier == StyleIdentifier.Hyperlink:
                inline.run_pr.remove(fontattr.Istd)

    @staticmethod
    def get_style_identifier_for_level(entryLevel: int, isTableOfFigures: bool) -> StyleIdentifier:
        if isTableOfFigures:
            return StyleIdentifier.TableOfFigures

        levels = {
            1: StyleIdentifier.Toc1,
            2: StyleIdentifier.Toc2,
            3: StyleIdentifier.Toc3,
            4: StyleIdentifier.Toc4,
            5: StyleIdentifier.Toc5,
            6: StyleIdentifier.Toc6,
            7: StyleIdentifier.Toc7,
            8: StyleIdentifier.Toc8,
            9: StyleIdentifier.Toc9,
        }
        # Word works this way.
        return levels.get(entryLevel, StyleIdentifier.Toc1)