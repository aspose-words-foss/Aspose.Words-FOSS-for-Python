from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.model.footnotes.footnote import Footnote
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown import footnotereferenceblock
else:
    footnotereferenceblock = _lazy_import(globals(), 'footnotereferenceblock', 'aspose.words_foss.rw.markdown', 'footnotereferenceblock')

if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.writer.markdownparagraphwriter import MarkdownParagraphWriter
    from aspose.words_foss.rw.markdown.writer.markdownwriter import MarkdownWriter


class MarkdownFootnoteWriter:
    def __init__(self) -> None:
        self.__cur_footnote_paragraphs: list["MarkdownParagraphWriter"] = None
        self.__footnotes: list[list["MarkdownParagraphWriter"]] = []
        self.__footnote = None

    def add_paragraph(self, paragraphWriter: "MarkdownParagraphWriter") -> None:
        self.__cur_footnote_paragraphs.append(paragraphWriter)

    @property
    def footnote(self) -> Footnote:
        return self.__footnote

    @footnote.setter
    def footnote(self, value: Footnote) -> None:
        self.__footnote = value

    @staticmethod
    def get_reference(refIndex: int) -> str:
        return (
            f"{footnotereferenceblock.FootnoteReferenceBlock.OpeningDelimiter}"
            f"{refIndex}"
            f"{footnotereferenceblock.FootnoteReferenceBlock.ClosingDelimiter}"
        )

    @property
    def is_in_footnote(self) -> bool:
        return self.footnote is not None

    def on_footnote_end(self) -> None:
        self.footnote = None

    def on_footnote_start(self, footnote: Footnote) -> None:
        # IN. I think footnote definitions most frequently contain one single paragraph, so init with capacity 1.
        self.__cur_footnote_paragraphs = []
        self.__footnotes.append(self.__cur_footnote_paragraphs)

        self.footnote = footnote

    @property
    def reference(self) -> str:
        return self.get_reference(len(self.__footnotes))

    def write_definitions(self, writer: "MarkdownWriter") -> None:
        i = 0
        while i < len(self.__footnotes):
            writer.builder.append(writer.save_options.paragraph_break)

            # Append reference mark.
            writer.builder.append(f"{self.get_reference(i + 1)}: ")

            paragraph_writers = self.__footnotes[i]
            j = 0
            while j < len(paragraph_writers):
                paragraph_writers[j].write()

                # Write paragraph break for all paragraphs except of the very last.
                if j < len(paragraph_writers) - 1:
                    writer.builder.append(writer.save_options.paragraph_break)
                j += 1
            i += 1