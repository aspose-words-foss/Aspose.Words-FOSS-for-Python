from __future__ import annotations

from aspose.words_foss.model.text.paragraph import Paragraph


class StyleSearchResult:
    def __init__(self, paragraph: Paragraph, startIndex: int, endIndex: int, isForwardDirection: bool, isParagraphBreakIncluded: bool) -> None:
        self.__paragraph = paragraph
        self.__start_index = startIndex
        self.__end_index = endIndex
        self.__is_forward_direction = isForwardDirection
        self.__is_paragraph_break_included = isParagraphBreakIncluded

    @staticmethod
    def create_if_needed(paragraph: Paragraph, startIndex: int, endIndex: int, isForwardDirection: bool, isParagraphBreakIncluded: bool, isParagraphBreakStyleApplied: bool) -> StyleSearchResult:
        if isParagraphBreakStyleApplied or StyleSearchResult.is_valid_index_range(startIndex, endIndex):
            return StyleSearchResult(paragraph, startIndex, endIndex, isForwardDirection, isParagraphBreakIncluded)
        return None

    @staticmethod
    def create_whole_paragraph_result(paragraph: Paragraph, isForwardDirection: bool) -> StyleSearchResult:
        # The whole paragraph is captured. MS Word does not include a paragraph break in this case.
        from aspose.words_foss.model.fields.fields.linksandreferences.stylefinder import StyleFinder

        inlines = StyleFinder.get_paragraph_inlines(paragraph)
        has_inlines = inlines.count != 0
        return StyleSearchResult(
            paragraph,
            0 if has_inlines else -1,
            inlines.count - 1 if has_inlines else 0,
            isForwardDirection,
            False,
        )

    @property
    def end_index(self) -> int:
        return self.__end_index

    @property
    def has_index_range(self) -> bool:
        return StyleSearchResult.is_valid_index_range(self.__start_index, self.__end_index)

    @property
    def is_forward_direction(self) -> bool:
        return self.__is_forward_direction

    @property
    def is_paragraph_break_included(self) -> bool:
        return self.__is_paragraph_break_included

    @staticmethod
    def is_valid_index_range(startIndex: int, endIndex: int) -> bool:
        return startIndex >= 0 and endIndex >= 0

    @property
    def paragraph(self) -> Paragraph:
        return self.__paragraph

    @property
    def start_index(self) -> int:
        return self.__start_index