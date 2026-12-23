from __future__ import annotations
from aspose.words_foss.model.document.wordutil_partial_part_1 import format_date_time, normalize_to_word
from aspose.words_foss.model.document.wordutil_partial_part_2 import footnote_separator_type_to_story_type, get_filling_level_by_texture_index, header_footer_type_to_story_type, is_complex_texture, story_type_to_header_footer_type
from typing import overload

from aspose.foundation.base import convertutilcore, debug
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.sections.papersize import PaperSize
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document.wordutil_partial_part_1 import normalize_to_word_art
    from aspose.words_foss.model.document.wordutil_partial_part_2 import get_texture_index_by_filling_level
    from aspose.words_foss.model.document.wordutil_partial_part_2 import validate_texture_index
    from aspose.foundation.base import enumutilpal
    from aspose.foundation.bidi import characterclassifier
    from aspose.foundation.drawing import geometryutil
    from aspose.words_foss.model.formatting.charactercategory import CharacterCategory
    from aspose.words_foss.model.text.complexfontname import ComplexFontName
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from dotnet.drawing import Size
    from dotnet.drawing import SizeF
    from aspose.words_foss.model.document.eastasianwidthresolver import EastAsianWidthResolver
    from aspose.words_foss.model.text.font import Font
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.document.iwarningcallback import IWarningCallback
    from aspose.words_foss.model.styles.style import Style
    from aspose.words_foss.model.styles import styleindex
    from aspose.words_foss.model.themes.themefont import ThemeFont
    from aspose.words_foss.model.document.warninginfo import WarningInfo
    from aspose.words_foss.model.document import warningstrings
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
    from aspose.words_foss.model.document import wordutil_partial_part_1
    from aspose.words_foss.model.document import wordutil_partial_part_2
else:
    enumutilpal = _lazy_import(globals(), 'enumutilpal', 'aspose.foundation.base', 'enumutilpal')
    characterclassifier = _lazy_import(globals(), 'characterclassifier', 'aspose.foundation.bidi', 'characterclassifier')
    geometryutil = _lazy_import(globals(), 'geometryutil', 'aspose.foundation.drawing', 'geometryutil')
    CharacterCategory = _lazy_import(globals(), 'CharacterCategory', 'aspose.words_foss.model.formatting.charactercategory', 'CharacterCategory')
    CompositeNode = _lazy_import(globals(), 'CompositeNode', 'aspose.words_foss.model.nodes.compositenode', 'CompositeNode')
    Size = _lazy_import(globals(), 'Size', 'dotnet.drawing', 'Size')
    SizeF = _lazy_import(globals(), 'SizeF', 'dotnet.drawing', 'SizeF')
    EastAsianWidthResolver = _lazy_import(globals(), 'EastAsianWidthResolver', 'aspose.words_foss.model.document.eastasianwidthresolver', 'EastAsianWidthResolver')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    ThemeFont = _lazy_import(globals(), 'ThemeFont', 'aspose.words_foss.model.themes.themefont', 'ThemeFont')
    WarningInfo = _lazy_import(globals(), 'WarningInfo', 'aspose.words_foss.model.document.warninginfo', 'WarningInfo')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


__paper_sizes: list[Size] = []
__paper_size_tolerance: int = convertutilcore.mm_to_twip(2)
MaxFontSize: float = 1638.0
StyleLimit: int = 0x0FFE - 1
StyleNil: int = 0x0FFF
__header_sort_order: list[int] = [2, 1, 5, 4, 0, 3]
__aspose_logo_hash: list[int] = [
    255, 11, 168, 230, 245, 107, 6, 31, 172, 111, 17, 18, 196, 60, 44, 20, 217, 181, 65, 83, 32, 75,
    20, 10, 249, 225, 250, 64, 198, 16, 75, 52,
]
__quotation_marks: list[str] = ['"', '«', '»', '“', '”', '„', '‟']
__times_new_roman: str = "Times New Roman"
__times_new_roman_cyr: str = "Times New Roman CYR"


def _static_init() -> None:
    global __paper_sizes
    paper_size_count = enumutilpal.get_effective_array_length(PaperSize, 20)
    __paper_sizes = [Size()] * paper_size_count
    __paper_sizes[PaperSize.A3] = convertutilcore.mm_to_twip(297, 420)
    __paper_sizes[PaperSize.A4] = convertutilcore.mm_to_twip(210, 297)
    __paper_sizes[PaperSize.A5] = convertutilcore.mm_to_twip(148, 210)
    __paper_sizes[PaperSize.B4] = convertutilcore.mm_to_twip(250, 353)
    __paper_sizes[PaperSize.B5] = convertutilcore.mm_to_twip(176, 250)
    __paper_sizes[PaperSize.Executive] = convertutilcore.inch_to_twip(7.25, 10.5)
    __paper_sizes[PaperSize.Folio] = convertutilcore.inch_to_twip(8.5, 13)
    __paper_sizes[PaperSize.Ledger] = convertutilcore.inch_to_twip(17, 11)
    __paper_sizes[PaperSize.Legal] = convertutilcore.inch_to_twip(8.5, 14)
    __paper_sizes[PaperSize.Letter] = convertutilcore.inch_to_twip(8.5, 11)
    __paper_sizes[PaperSize.EnvelopeDL] = convertutilcore.mm_to_twip(110, 220)
    __paper_sizes[PaperSize.Quarto] = convertutilcore.inch_to_twip(8.47, 10.83)
    __paper_sizes[PaperSize.Statement] = convertutilcore.inch_to_twip(5.5, 8.5)
    __paper_sizes[PaperSize.Tabloid] = convertutilcore.inch_to_twip(11, 17)
    __paper_sizes[PaperSize.Paper10x14] = convertutilcore.inch_to_twip(10, 14)
    __paper_sizes[PaperSize.Paper11x17] = convertutilcore.inch_to_twip(11, 17)
    __paper_sizes[PaperSize.Number10Envelope] = convertutilcore.inch_to_twip(4.125, 9.5)
    __paper_sizes[PaperSize.JisB4] = convertutilcore.mm_to_twip(257, 364)
    __paper_sizes[PaperSize.JisB5] = convertutilcore.mm_to_twip(182, 257)


def add_double_quotes(s: str) -> str:
    return '"' + ('' if s is None else s) + '"'


def check_valid_and_warn(style: Style, warningCallback: IWarningCallback, warningSource: WarningSource) -> bool:
    if is_valid_istd(style.istd):
        return True

    if warningCallback is not None:
        name = '' if style.name is None else str(style.name)
        warningCallback.warning(
            WarningInfo(WarningType.DataLoss, warningSource, warningstrings.InvalidStyleIstd.format(name)))

    return False


def decode_ms_word_uri(wordUri: str) -> str:
    wordUri = trim_double_quotes(wordUri)
    wordUri = wordUri.replace('\\\\', '\\')
    return wordUri


def encode_ms_word_uri(uri: str) -> str:
    uri = uri.replace('\\', '\\\\')
    uri = add_double_quotes(uri)
    return uri


def ensure_non_empty_story(story: CompositeNode) -> None:
    from aspose.words_foss.model.text.paragraph import Paragraph
    if is_add_paragraph_needed(story):
        story.append_child(Paragraph(story.document))


@overload
def get_character_category(c: int, /) -> CharacterCategory: ...
@overload
def get_character_category(c: int, font: Font, /) -> CharacterCategory: ...
def get_character_category(c: int, font: Font = ..., /) -> CharacterCategory:
    if font is ...:
        if 0 <= c <= 127:
            return CharacterCategory.Ascii

        if c <= 0xffff and characterclassifier.is_cjk(c):
            return CharacterCategory.FarEast

        if c > 0xffff and characterclassifier.is_surrogate_cjk(c):
            return CharacterCategory.FarEast

        if 0x0590 <= c <= 0x0dff:
            return CharacterCategory.ComplexScript

        if 0xFB1D <= c <= 0xFB4F:
            return CharacterCategory.ComplexScript

        if (0xFB50 <= c <= 0xFDFF) or (0xFE70 <= c <= 0xFEFF):
            return CharacterCategory.ComplexScript

        if characterclassifier.is_thai(chr(c & 0xFFFF)):
            return CharacterCategory.ComplexScript

        return CharacterCategory.Other

    if font.complex_script:
        return CharacterCategory.ComplexScript

    return get_character_category_ignore_complex_script(c, font)


def get_character_category_ignore_complex_script(c: int, font: Font) -> CharacterCategory:
    char_category = get_character_category(c)

    if char_category != CharacterCategory.Other:
        return char_category

    hint_value = font.parent.get_direct_run_attr(fontattr.CharacterCategoryHint)

    if hint_value is None:
        return char_category

    hint = CharacterCategory(hint_value)

    if hint == CharacterCategory.FarEast:
        if 0x0100 <= c <= 0x02AF and font.theme_font_far_east == ThemeFont.None_:
            return CharacterCategory.Other

        if (0x02B0 <= c <= 0x4FF
                and (font.name_far_east == __times_new_roman or font.name_far_east == __times_new_roman_cyr)
                and font.theme_font_far_east == ThemeFont.None_):
            return CharacterCategory.Other

        if 0x0500 <= c <= 0x058F:
            return CharacterCategory.Other

        return (CharacterCategory.FarEast
                if EastAsianWidthResolver.is_wide_character(c, font.locale_id_far_east)
                else CharacterCategory.Other)

    if hint == CharacterCategory.ComplexScript:
        return CharacterCategory.Other

    return hint


def get_complex_font_name_by_category(characterCategory: CharacterCategory, nameAscii: ComplexFontName, nameBi: ComplexFontName, nameFarEast: ComplexFontName, nameOther: ComplexFontName) -> ComplexFontName:
    if characterCategory == CharacterCategory.Ascii:
        return nameAscii
    if characterCategory == CharacterCategory.ComplexScript:
        return nameBi
    if characterCategory == CharacterCategory.FarEast:
        return nameFarEast
    return nameOther


def get_font_name_by_category(characterCategory: CharacterCategory, nameAscii: str, nameBi: str, nameFarEast: str, nameOther: str) -> str:
    if characterCategory == CharacterCategory.Ascii:
        return nameAscii
    if characterCategory == CharacterCategory.ComplexScript:
        return nameBi
    if characterCategory == CharacterCategory.FarEast:
        return nameFarEast
    return nameOther


def is_add_paragraph_needed(story: CompositeNode) -> bool:
    last_child = story.last_non_annotation_child

    if last_child is None:
        return True

    node_type = last_child.node_type

    if node_type == NodeType.Paragraph:
        return False

    if node_type == NodeType.StructuredDocumentTag:
        last_child.ensure_correct_last_child()
        return is_add_paragraph_needed(last_child)

    return True


def is_in_quotation_marks(s: str) -> bool:
    if not s or len(s) < 2:
        return False

    return s[0] in __quotation_marks and s[-1] in __quotation_marks


def is_valid_istd(istd: int) -> bool:
    return istd < StyleLimit


def paper_size_to_size(paperSize: PaperSize) -> Size:
    if not 0 <= paperSize < len(__paper_sizes):
        raise IndexError(f"Index {int(paperSize)} was out of range.")
    return __paper_sizes[paperSize]


def paragraph_can_be_removed(paragraph: 'Paragraph') -> bool:
    previous_node = paragraph.previous_non_annotation_sibling
    if not isinstance(previous_node, CompositeNode):
        previous_node = None

    if previous_node is not None and (
            previous_node.node_type == NodeType.Paragraph or not is_add_paragraph_needed(previous_node)):
        return True

    parent = paragraph
    while (parent is not None
           and parent.node_type != NodeType.Body
           and parent.node_type != NodeType.Cell
           and parent.node_type != NodeType.Comment
           and parent.node_type != NodeType.Footnote):
        parent = parent.parent_node if parent.next_non_annotation_sibling is None else None

    if parent is None:
        return True

    return False


def size_to_paper_size(width: int, height: int, isLandscape: bool) -> PaperSize:
    for i in range(len(__paper_sizes)):
        if i == PaperSize.Custom:
            continue

        ref_size = __paper_sizes[i]

        if geometryutil.equals_paper_size(
                SizeF(float(ref_size.width), float(ref_size.height)),
                SizeF(float(width), float(height)),
                isLandscape,
                __paper_size_tolerance):
            return PaperSize(i)

    return PaperSize.Custom


def to_aspose_istd(istd: int) -> int:
    return styleindex.Nil if istd == StyleNil else istd


def to_word_istd(istd: int) -> int:
    return StyleNil if istd == styleindex.Nil else istd


@overload
def trim_double_quotes(s: str, /) -> str: ...
@overload
def trim_double_quotes(s: str, isAllOccurrences: bool, /) -> str: ...
def trim_double_quotes(s: str, isAllOccurrences: bool = ..., /) -> str:
    if isAllOccurrences is ...:
        isAllOccurrences = True

    if isAllOccurrences:
        return s.strip('"')

    if s.startswith('"'):
        s = s[1:]
    if s.endswith('"'):
        s = s[:-1]

    return s


def trim_quotation_marks(s: str) -> str:
    chars = ''.join(__quotation_marks)
    s = s.lstrip(chars)
    s = s.rstrip(chars)

    return s


_static_init()