from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.sections import storytype
    from aspose.words_foss.model.sections.storytype import StoryType
else:
    storytype = _lazy_import(globals(), 'storytype', 'aspose.words_foss.model.sections', 'storytype')


def is_footer(storyType: StoryType) -> bool:
    return (
        (storyType == storytype.StoryType.EvenPagesFooter) or
        (storyType == storytype.StoryType.FirstPageFooter) or
        (storyType == storytype.StoryType.PrimaryFooter))


def is_header(storyType: StoryType) -> bool:
    return (
        (storyType == storytype.StoryType.EvenPagesHeader) or
        (storyType == storytype.StoryType.FirstPageHeader) or
        (storyType == storytype.StoryType.PrimaryHeader))