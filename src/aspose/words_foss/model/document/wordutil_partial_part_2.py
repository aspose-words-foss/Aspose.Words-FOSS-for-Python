from __future__ import annotations
import math

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.footnotes.footnoteseparatortype import FootnoteSeparatorType
    from aspose.words_foss.model.sections.headerfootertype import HeaderFooterType
    from aspose.words_foss.model.sections.storytype import StoryType
    from aspose.words_foss.model.borders.textureindex import TextureIndex
else:
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    FootnoteSeparatorType = _lazy_import(globals(), 'FootnoteSeparatorType', 'aspose.words_foss.model.footnotes.footnoteseparatortype', 'FootnoteSeparatorType')
    HeaderFooterType = _lazy_import(globals(), 'HeaderFooterType', 'aspose.words_foss.model.sections.headerfootertype', 'HeaderFooterType')
    StoryType = _lazy_import(globals(), 'StoryType', 'aspose.words_foss.model.sections.storytype', 'StoryType')
    TextureIndex = _lazy_import(globals(), 'TextureIndex', 'aspose.words_foss.model.borders.textureindex', 'TextureIndex')


def footnote_separator_type_to_story_type(type: FootnoteSeparatorType) -> StoryType:
    if type == FootnoteSeparatorType.FootnoteSeparator:
        return StoryType.FootnoteSeparator
    if type == FootnoteSeparatorType.FootnoteContinuationSeparator:
        return StoryType.FootnoteContinuationSeparator
    if type == FootnoteSeparatorType.FootnoteContinuationNotice:
        return StoryType.FootnoteContinuationNotice
    if type == FootnoteSeparatorType.EndnoteSeparator:
        return StoryType.EndnoteSeparator
    if type == FootnoteSeparatorType.EndnoteContinuationSeparator:
        return StoryType.EndnoteContinuationSeparator
    if type == FootnoteSeparatorType.EndnoteContinuationNotice:
        return StoryType.EndnoteContinuationNotice
    raise InvalidOperationException("Unknown footnote or endnote separator type.")


def get_filling_level_by_texture_index(index: TextureIndex) -> float:
    if index in (TextureIndex.TextureNone, TextureIndex.TextureNil):
        return 0.0
    if index == TextureIndex.Texture2Pt5Percent:
        return 0.025
    if index == TextureIndex.Texture5Percent:
        return 0.05
    if index == TextureIndex.Texture7Pt5Percent:
        return 0.075
    if index == TextureIndex.Texture10Percent:
        # C# returns 0.1f, widened to double
        return 0.10000000149011612
    if index == TextureIndex.Texture12Pt5Percent:
        return 0.125
    if index == TextureIndex.Texture15Percent:
        return 0.15
    if index == TextureIndex.Texture17Pt5Percent:
        return 0.175
    if index == TextureIndex.Texture20Percent:
        return 0.2
    if index == TextureIndex.Texture22Pt5Percent:
        return 0.225
    if index in (
        TextureIndex.Texture25Percent,
        TextureIndex.TextureHorizontal,
        TextureIndex.TextureVertical,
        TextureIndex.TextureDiagonalDown,
        TextureIndex.TextureDiagonalUp,
    ):
        return 0.25
    if index == TextureIndex.Texture27Pt5Percent:
        return 0.275
    if index in (
        TextureIndex.Texture30Percent,
        TextureIndex.TextureDiagonalCross,
    ):
        return 0.3
    if index == TextureIndex.Texture32Pt5Percent:
        return 0.325
    if index in (
        TextureIndex.Texture35Percent,
        TextureIndex.TextureCross,
    ):
        return 0.35
    if index == TextureIndex.Texture37Pt5Percent:
        return 0.375
    if index == TextureIndex.Texture40Percent:
        return 0.4
    if index == TextureIndex.Texture42Pt5Percent:
        return 0.425
    if index == TextureIndex.Texture45Percent:
        return 0.45
    if index == TextureIndex.Texture47Pt5Percent:
        return 0.475
    if index in (
        TextureIndex.Texture50Percent,
        TextureIndex.TextureDarkHorizontal,
        TextureIndex.TextureDarkVertical,
        TextureIndex.TextureDarkDiagonalDown,
        TextureIndex.TextureDarkDiagonalUp,
        TextureIndex.TextureDarkCross,
    ):
        return 0.5
    if index == TextureIndex.Texture52Pt5Percent:
        return 0.525
    if index == TextureIndex.Texture55Percent:
        return 0.55
    if index == TextureIndex.Texture57Pt5Percent:
        return 0.575
    if index == TextureIndex.Texture60Percent:
        return 0.6
    if index == TextureIndex.Texture62Pt5Percent:
        return 0.625
    if index == TextureIndex.Texture65Percent:
        return 0.65
    if index == TextureIndex.Texture67Pt5Percent:
        return 0.675
    if index in (
        TextureIndex.Texture70Percent,
        TextureIndex.TextureDarkDiagonalCross,
    ):
        return 0.7
    if index == TextureIndex.Texture72Pt5Percent:
        return 0.725
    if index == TextureIndex.Texture75Percent:
        return 0.75
    if index == TextureIndex.Texture77Pt5Percent:
        return 0.775
    if index == TextureIndex.Texture80Percent:
        return 0.8
    if index == TextureIndex.Texture82Pt5Percent:
        return 0.825
    if index == TextureIndex.Texture85Percent:
        return 0.85
    if index == TextureIndex.Texture87Pt5Percent:
        return 0.875
    if index == TextureIndex.Texture90Percent:
        return 0.9
    if index == TextureIndex.Texture92Pt5Percent:
        return 0.925
    if index == TextureIndex.Texture95Percent:
        return 0.95
    if index == TextureIndex.Texture97Pt5Percent:
        return 0.975
    if index == TextureIndex.TextureSolid:
        return 1.0
    raise InvalidOperationException("Unknown texture.")


def get_texture_index_by_filling_level(value: float) -> TextureIndex:
    scaled = 40 * value
    # (int) of a double: NaN gives 0, the rest truncate and saturate
    level = 0
    if scaled == scaled:
        if scaled >= 2147483647.0:
            level = 2147483647
        elif scaled <= -2147483648.0:
            level = -2147483648
        else:
            level = math.trunc(scaled)
    if not 0 <= level < 40:
        return TextureIndex.TextureSolid
    table = (
        TextureIndex.TextureNone,  # 0
        TextureIndex.Texture2Pt5Percent,  # 1
        TextureIndex.Texture5Percent,  # 2
        TextureIndex.Texture7Pt5Percent,  # 3
        TextureIndex.Texture10Percent,  # 4
        TextureIndex.Texture12Pt5Percent,  # 5
        TextureIndex.Texture15Percent,  # 6
        TextureIndex.Texture17Pt5Percent,  # 7
        TextureIndex.Texture20Percent,  # 8
        TextureIndex.Texture22Pt5Percent,  # 9
        TextureIndex.Texture25Percent,  # 10
        TextureIndex.Texture27Pt5Percent,  # 11
        TextureIndex.Texture30Percent,  # 12
        TextureIndex.Texture32Pt5Percent,  # 13
        TextureIndex.Texture35Percent,  # 14
        TextureIndex.Texture37Pt5Percent,  # 15
        TextureIndex.Texture40Percent,  # 16
        TextureIndex.Texture42Pt5Percent,  # 17
        TextureIndex.Texture45Percent,  # 18
        TextureIndex.Texture47Pt5Percent,  # 19
        TextureIndex.Texture50Percent,  # 20
        TextureIndex.Texture52Pt5Percent,  # 21
        TextureIndex.Texture55Percent,  # 22
        TextureIndex.Texture57Pt5Percent,  # 23
        TextureIndex.Texture60Percent,  # 24
        TextureIndex.Texture62Pt5Percent,  # 25
        TextureIndex.Texture65Percent,  # 26
        TextureIndex.Texture67Pt5Percent,  # 27
        TextureIndex.Texture70Percent,  # 28
        TextureIndex.Texture72Pt5Percent,  # 29
        TextureIndex.Texture75Percent,  # 30
        TextureIndex.Texture77Pt5Percent,  # 31
        TextureIndex.Texture80Percent,  # 32
        TextureIndex.Texture82Pt5Percent,  # 33
        TextureIndex.Texture85Percent,  # 34
        TextureIndex.Texture87Pt5Percent,  # 35
        TextureIndex.Texture90Percent,  # 36
        TextureIndex.Texture92Pt5Percent,  # 37
        TextureIndex.Texture95Percent,  # 38
        TextureIndex.Texture97Pt5Percent,  # 39
    )
    return table[level]


def header_footer_type_to_story_type(type: HeaderFooterType) -> StoryType:
    if type == HeaderFooterType.FooterEven:
        return StoryType.EvenPagesFooter
    if type == HeaderFooterType.FooterFirst:
        return StoryType.FirstPageFooter
    if type == HeaderFooterType.FooterPrimary:
        return StoryType.PrimaryFooter
    if type == HeaderFooterType.HeaderEven:
        return StoryType.EvenPagesHeader
    if type == HeaderFooterType.HeaderFirst:
        return StoryType.FirstPageHeader
    if type == HeaderFooterType.HeaderPrimary:
        return StoryType.PrimaryHeader
    raise InvalidOperationException("Unknown header or footer type.")


def is_complex_texture(index: TextureIndex) -> bool:
    return index in (
        TextureIndex.TextureHorizontal,
        TextureIndex.TextureVertical,
        TextureIndex.TextureDiagonalDown,
        TextureIndex.TextureDiagonalUp,
        TextureIndex.TextureDiagonalCross,
        TextureIndex.TextureCross,
        TextureIndex.TextureDarkHorizontal,
        TextureIndex.TextureDarkVertical,
        TextureIndex.TextureDarkDiagonalDown,
        TextureIndex.TextureDarkDiagonalUp,
        TextureIndex.TextureDarkCross,
        TextureIndex.TextureDarkDiagonalCross,
    )


def story_type_to_header_footer_type(type: StoryType) -> HeaderFooterType:
    if type == StoryType.EvenPagesFooter:
        return HeaderFooterType.FooterEven
    if type == StoryType.FirstPageFooter:
        return HeaderFooterType.FooterFirst
    if type == StoryType.PrimaryFooter:
        return HeaderFooterType.FooterPrimary
    if type == StoryType.EvenPagesHeader:
        return HeaderFooterType.HeaderEven
    if type == StoryType.FirstPageHeader:
        return HeaderFooterType.HeaderFirst
    if type == StoryType.PrimaryHeader:
        return HeaderFooterType.HeaderPrimary
    raise InvalidOperationException("This story is not a header or footer story.")


def validate_texture_index(index: TextureIndex) -> TextureIndex:
    if index in (
        TextureIndex.TextureNone,
        TextureIndex.TextureNil,
        TextureIndex.Texture2Pt5Percent,
        TextureIndex.Texture5Percent,
        TextureIndex.Texture7Pt5Percent,
        TextureIndex.Texture10Percent,
        TextureIndex.Texture12Pt5Percent,
        TextureIndex.Texture15Percent,
        TextureIndex.Texture17Pt5Percent,
        TextureIndex.Texture20Percent,
        TextureIndex.Texture22Pt5Percent,
        TextureIndex.Texture25Percent,
        TextureIndex.TextureHorizontal,
        TextureIndex.TextureVertical,
        TextureIndex.TextureDiagonalDown,
        TextureIndex.TextureDiagonalUp,
        TextureIndex.Texture27Pt5Percent,
        TextureIndex.Texture30Percent,
        TextureIndex.TextureDiagonalCross,
        TextureIndex.Texture32Pt5Percent,
        TextureIndex.Texture35Percent,
        TextureIndex.TextureCross,
        TextureIndex.Texture37Pt5Percent,
        TextureIndex.Texture40Percent,
        TextureIndex.Texture42Pt5Percent,
        TextureIndex.Texture45Percent,
        TextureIndex.Texture47Pt5Percent,
        TextureIndex.Texture50Percent,
        TextureIndex.TextureDarkHorizontal,
        TextureIndex.TextureDarkVertical,
        TextureIndex.TextureDarkDiagonalDown,
        TextureIndex.TextureDarkDiagonalUp,
        TextureIndex.TextureDarkCross,
        TextureIndex.Texture52Pt5Percent,
        TextureIndex.Texture55Percent,
        TextureIndex.Texture57Pt5Percent,
        TextureIndex.Texture60Percent,
        TextureIndex.Texture62Pt5Percent,
        TextureIndex.Texture65Percent,
        TextureIndex.Texture67Pt5Percent,
        TextureIndex.Texture70Percent,
        TextureIndex.TextureDarkDiagonalCross,
        TextureIndex.Texture72Pt5Percent,
        TextureIndex.Texture75Percent,
        TextureIndex.Texture77Pt5Percent,
        TextureIndex.Texture80Percent,
        TextureIndex.Texture82Pt5Percent,
        TextureIndex.Texture85Percent,
        TextureIndex.Texture87Pt5Percent,
        TextureIndex.Texture90Percent,
        TextureIndex.Texture92Pt5Percent,
        TextureIndex.Texture95Percent,
        TextureIndex.Texture97Pt5Percent,
        TextureIndex.TextureSolid,
    ):
        return index
    return TextureIndex.TextureNone