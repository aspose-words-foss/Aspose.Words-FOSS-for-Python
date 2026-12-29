"""Formatted-run rendering for the PDF writer.

Handles left-aligned writes, aligned cell rows, highlight rectangles,
and strikethrough lines.
"""


import re
from dataclasses import dataclass
from itertools import takewhile
from typing import Any, Optional, Tuple, Union

from fpdf import FPDF
from fpdf.line_break import BREAKING_SPACE_SYMBOLS_STR

from aspose.words_foss import light_document_model as ldm
from aspose.words_foss.model.enums import FossTabAlignment, FossTabLeader
from aspose.words_foss.pdf_writer.color import parse_color
from aspose.words_foss.pdf_writer.constants import (
    DEFAULT_FONT_SIZE_PT,
    FIT_EPS_MM,
    FPDF_BASELINE_FONT_RATIO,
    HYPERLINK_TEXT_RGB,
    PT_TO_MM,
)
from aspose.words_foss.pdf_writer.font import (
    apply_run_effects,
    apply_run_font,
    clear_run_effects,
    natural_line_height_mm,
    text_box_em,
)
from aspose.words_foss.pdf_writer import complex_text
from aspose.words_foss.pdf_writer.pdf_fonts import bidi_lines, line_content, set_line_box, shared_baseline
from aspose.words_foss.pdf_writer.text import (
    FLOW_BREAKS,
    FLOW_BREAKS_RE,
    caps_parts,
    has_east_asian,
    run_link_segments,
    safe_text,
    word_line_ends,
    write_text,
)
from aspose.words_foss._visible_runs import PAGE_FIELD_NAME
from aspose.words_foss.pdf_writer.paragraph_renderer import _to_alpha, _to_roman
from aspose.words_foss.pdf_writer._context import PDFWriterContext


# Section page number formats (``PageSetup.page_number_style``, Aspose ``NumberStyle``) as PAGE field formats.
_NUMBER_STYLE_FORMAT = {1: "ROMAN", 2: "roman", 3: "ALPHABETIC", 4: "alphabetic"}


def format_page_number(number: int, page_format: str, number_style: int = 0) -> str:
    """*number* in a PAGE field's ``\\*`` number format (``FieldCodePage``):
    ``roman`` / ``ROMAN`` and ``alphabetic`` / ``ALPHABETIC`` in the switch's
    case, anything else (``Arabic``) as an Arabic number. A field without a
    format (``""``) shows the section's page number format *number_style*."""
    if not page_format:
        page_format = _NUMBER_STYLE_FORMAT.get(number_style, "")
    kind = page_format.lower()
    if kind in ("roman", "alphabetic"):
        text = (_to_roman if kind == "roman" else _to_alpha)(number)
        return text.lower() if page_format.islower() else text.upper()
    return str(number)


# Characters at which fpdf2 may wrap a line (plus the manual newline).
_BREAK_CHARS = BREAKING_SPACE_SYMBOLS_STR + "\n"


def _is_break(ch: str) -> bool:
    return ch in _BREAK_CHARS


def _first_break(text: str) -> int:
    """Index of the first line-break opportunity in *text*, or -1."""
    return next((i for i, ch in enumerate(text) if _is_break(ch)), -1)


def _is_markup_link(run: ldm.FossRun) -> bool:
    """True for a Markdown-style ``[text](url)`` link inside plain run text.

    Such a link has no formatting of its own, so it gets the usual blue.
    The result of a HYPERLINK field (``_hyperlink``) keeps the run's own
    colour, as Word does: a "Hyperlink"-styled run is already blue in its
    font, while e.g. TOC entries show in the TOC style's colour.
    """
    return not getattr(run, "_hyperlink", None)


class _Seg(tuple):
    """A segment / atom of the aligned path, ``(run, text, width, size, link, small-caps scale)``,
    with the bidi embedding ``level`` of its characters (one level per segment: segments are split
    where the level changes, see ``_split_levels``)."""

    level = 0


def _derive(src: tuple, values: tuple) -> tuple:
    """*values* as a segment of the same kind as *src* (keeping its bidi level)."""
    if isinstance(src, _Seg):
        seg = _Seg(values)
        seg.level = src.level
        return seg
    return values


@dataclass
class _Piece:
    """One ``pdf.write`` unit of a left-aligned paragraph."""

    run: ldm.FossRun
    size: float
    line_h: float
    text: str  # already caps-applied and ``safe_text``-ed
    link: Optional[str] = None
    plain: bool = False  # tab-separated piece: no link/highlight
    tab_upcoming: Optional[str] = None  # set for a tab marker: text after the tab
    scale: float = 1.0  # size factor (small-caps lowercase letters)
    box: Optional[tuple[float, float]] = None  # the line box its text needs (``AwFPDF.aw_set_line_box``)
    brk: Optional[str] = None  # a page / column break ("\f" / "\v") ending the line; text "\n"

    def apply_font(self, pdf: FPDF, fs: float) -> None:
        apply_run_effects(pdf, self.run.font, default_size=fs, scale=self.scale)


class RunRenderer:
    """Renders formatted runs (text segments with fonts, colors, links)."""

    def __init__(self, writer: PDFWriterContext) -> None:
        self._writer = writer

    # ------------------------------------------------------------------
    # Public rendering methods
    # ------------------------------------------------------------------

    def render_formatted_runs(self, pdf: FPDF, runs: list[ldm.FossRun], **kwargs: Any) -> None:
        """Render runs with inline formatting: bold, italic, underline, colors, sizes.

        The runs are drawn piece by piece; the pieces that end up on one line
        share its baseline, as in Word (``AwFPDF.aw_shared_baseline``).  The
        lines are drawn in visual order already (no ``AwFPDF.aw_bidi_lines``).
        """
        with shared_baseline(pdf), bidi_lines(pdf, None):
            self._render_formatted_runs(pdf, runs, **kwargs)

    def _render_formatted_runs(
        self,
        pdf: FPDF,
        runs: list[ldm.FossRun],
        *,
        align: str = "L",
        newline: bool = True,
        line_h_override: Optional[float] = None,
        is_toc: bool = False,
        tab_stops: Optional[ldm.FossTabStopCollection] = None,
        default_tab_stop: float = 36.0,
        pf: Optional[ldm.FossParagraphFormat] = None,
        first_right: Optional[float] = None,
        flow_breaks: bool = False,
    ) -> None:
        """*flow_breaks*: the page / column breaks in the text end their line
        and continue on the next page / column (``PDFWriterContext.manual_break``);
        otherwise page breaks are dropped."""
        fs = DEFAULT_FONT_SIZE_PT
        # Arabic letters take their contextual forms in logical order, across runs (complex_text).
        runs = self._shaped(runs)
        # Right-to-left paragraphs and text: own line breaking in logical order, each line drawn in
        # visual order (the aligned path; fpdf2's ``write`` draws as it breaks).
        rtl = bool(pf is not None and pf.bidi)
        if complex_text.needs_bidi("".join(r.text or "" for r in runs), rtl):
            self.render_formatted_runs_aligned(
                pdf, runs, align=align, line_h_override=line_h_override, is_toc=is_toc, pf=pf,
                bidi=True, rtl=rtl, first_right=first_right, flow_breaks=flow_breaks,
            )
            return

        # A ``\t`` between runs marks a Word tab stop — TOC entries put
        # the title before the tab and the page number after.  Route
        # TOC entries through the aligned path so the column-split
        # detector can anchor the trailing runs to the right margin
        # (Word's default TOC right-tab stop).  Ordinary numbered
        # paragraphs like ``4.1<tab>Heading`` must stay on the
        # left-aligned path — the aligned renderer would otherwise
        # split them at the tab and collide the trailing text with
        # the number.  A TOC paragraph with its own tab stops (usually a
        # right tab with a dot leader) takes the tab-stop path below, which
        # honours the stop position, its leader and the paragraph indent.
        has_tab = any("\t" in (r.text or "") for r in runs)
        has_stops = bool(tab_stops and tab_stops.tab_stops)
        # The aligned path also breaks lines too narrow for a character.
        if align != "L" or (has_tab and is_toc and not has_stops) or self.too_narrow(pdf, runs):
            self.render_formatted_runs_aligned(
                pdf, runs, align=align, line_h_override=line_h_override, is_toc=is_toc, pf=pf,
                flow_breaks=flow_breaks,
            )
            return

        # Flatten the runs into write pieces first, then write them: a word
        # may span several runs ("grow" + "s"), so the line-break decision
        # needs to look ahead past the current run (see _write_piece).
        pieces: list[_Piece] = []
        for run in runs:
            text = run.text or ""
            if not text and getattr(run, "_page_field", None) is None:
                continue  # (a page number field's result shows the live number even when none is stored)
            font = run.font
            size = font.size if font.size > 0 else fs
            line_h = (
                line_h_override
                if line_h_override is not None
                else natural_line_height_mm(size, font.name)
            )
            box = self._line_box(run.font, size, pf, line_h_override)

            # Odd parts: the page / column breaks (dropped without *flow_breaks*).
            parts = FLOW_BREAKS_RE.split(text) if flow_breaks else [text.replace("\f", "")]
            for k, text in enumerate(parts):
                if k % 2:
                    pieces.append(_Piece(run, size, line_h, "\n", box=box, brk=text))
                    continue
                if "\t" in text:
                    # An empty collection still means real tabs: default stops.
                    if tab_stops is not None:
                        for p_idx, piece in enumerate(text.split("\t")):
                            if p_idx > 0:
                                pieces.append(_Piece(run, size, line_h, "\t", tab_upcoming=piece, box=box))
                            if piece:
                                resolved = self._resolve_run_text(pdf, piece, run)
                                for part, scale in caps_parts(resolved, font):
                                    pieces.append(
                                        _Piece(
                                            run, size, line_h, safe_text(part),
                                            plain=True, scale=scale, box=box,
                                        )
                                    )
                        continue
                    text = text.replace("\t", " ")
                text = self._resolve_run_text(pdf, text, run)
                if not text:
                    continue
                for chunk, link in run_link_segments(run, text):
                    for part, scale in caps_parts(chunk, font):
                        pieces.append(
                            _Piece(run, size, line_h, safe_text(part), link=link, scale=scale, box=box)
                        )
        pieces = [pc for pc in pieces if pc.text]  # safe_text may drop e.g. U+200B

        for idx, pc in enumerate(pieces):
            if pc.brk is not None:
                # The break ends its line (a line of its own when nothing is
                # before it on the line).
                pdf.ln(pc.line_h)
                self._writer.manual_break(pdf, pc.brk)
                continue
            if pc.tab_upcoming is not None:
                apply_run_font(pdf, pc.run.font, default_size=fs)
                set_line_box(pdf, pc.box)  # a tab leader is text of the tab's run
                # A right/center/decimal stop aligns all the text up to the
                # next tab, which often spans runs (TOC: a "\t" run, then
                # the page-number run).
                upcoming = "".join(
                    nxt.text
                    for nxt in takewhile(
                        lambda p: p.tab_upcoming is None, pieces[idx + 1 :]
                    )
                )
                self._advance_to_tab_stop(
                    pdf, tab_stops, default_tab_stop, pc.line_h,
                    upcoming_text=upcoming,
                )
                continue
            prev = pieces[idx - 1] if idx > 0 else None
            mid_word = (
                prev is not None
                and prev.tab_upcoming is None
                and not _is_break(prev.text[-1])
                and not _is_break(pc.text[0])
            )
            cont_w = self._continuation_width(pdf, pieces, idx + 1, fs)
            self._write_piece(pdf, pc, cont_w, mid_word, fs)

        # Reset color
        pdf.set_text_color(0, 0, 0)
        clear_run_effects(pdf)
        if newline:
            pdf.ln()

    def too_narrow(self, pdf: FPDF, runs: list[ldm.FossRun]) -> bool:
        """Whether some character of *runs* is wider than the lines between the margins (fpdf2 raises)."""
        room = pdf.w - pdf.l_margin - pdf.r_margin
        size = max((r.font.size for r in runs), default=0.0) or DEFAULT_FONT_SIZE_PT
        if room >= 2 * size * PT_TO_MM:  # why: no character is wider than two ems
            return False
        m = self._writer._measurer()
        for run, text, _, _, _, scale in self._segments(pdf, runs, measure=m):
            apply_run_effects(m, run.font, default_size=DEFAULT_FONT_SIZE_PT, scale=scale)
            if any(m.get_string_width(ch) > room for ch in set(text)):
                return True
        return False

    @staticmethod
    def _shaped(runs: list[ldm.FossRun]) -> list[ldm.FossRun]:
        """*runs* with Arabic letters in their contextual forms."""
        texts = [r.text or "" for r in runs]
        shaped = complex_text.shape_runs(texts)
        if shaped == texts:
            return runs
        return [r if s == t else r.model_copy(update={"text": s}) for r, s, t in zip(runs, shaped, texts)]

    # ------------------------------------------------------------------
    # Table cells whose runs are drawn each in its own format
    # ------------------------------------------------------------------

    def cell_segments(self, pdf: FPDF, runs: list[ldm.FossRun]) -> list[tuple]:
        """The segments of a cell's *runs* on one line (rotated and unwrapped cells)."""
        return self._segments(pdf, self._shaped(runs), measure=self._writer._measurer())

    def cell_lines(self, pdf: FPDF, runs: list[ldm.FossRun], width: float, rtl: bool) -> list[list[tuple]]:
        """The lines a cell paragraph's *runs* take in *width* mm, as ``draw_cell_lines`` draws them."""
        m, fs = self._writer._measurer(), DEFAULT_FONT_SIZE_PT
        segments = self.cell_segments(pdf, runs)
        if complex_text.needs_bidi("".join(s[1] for s in segments), rtl):
            segments = self._split_levels(m, segments, fs, rtl)
        lines = self._wrap_segments(m, segments, fs, width, width, strict_width=True)
        return [self._cut_end_blanks(line, width) for line in lines]

    def longest_word_mm(self, pdf: FPDF, runs: list[ldm.FossRun]) -> float:
        """Width (mm) of the longest word of a cell paragraph's *runs*."""
        words = self._wrap_segments(self._writer._measurer(), self.cell_segments(pdf, runs), DEFAULT_FONT_SIZE_PT, 0, 0, split_words=False)
        return max(sum(s[2] for s in word if s[1].strip()) for word in words)

    def cell_line_heights(self, lines: list[list[tuple]], line_h: float, pf: ldm.FossParagraphFormat) -> list[float]:
        """Height (mm) of each of the *lines*: its tallest text (``_line_box``), a blank line *line_h*."""
        return [
            max((self._line_box(s[0].font, s[3], pf, line_h)[0] for s in line if s[1].strip()), default=line_h)
            for line in lines
        ]

    def draw_cell_lines(
        self, pdf: FPDF, lines: list[list[tuple]], align: str, line_h: float, pf: ldm.FossParagraphFormat
    ) -> None:
        """Draw the *lines* of ``cell_lines`` from the cursor down, between the current margins."""
        bidi = any(isinstance(s, _Seg) for line in lines for s in line)
        if not bidi and align != "J":  # why: one text string per run and line, not per word
            lines = [
                self._visual_line(line if align == "L" else self._without_end_blanks(line), 0) for line in lines
            ]
        with shared_baseline(pdf), bidi_lines(pdf, None):
            self._draw_lines(pdf, lines, align, line_h, pf, bidi=bidi, rtl=bool(pf.bidi))

    @staticmethod
    def _cut_end_blanks(line: list[tuple], width: float) -> list[tuple]:
        """*line* without the blanks at its end that reach out of *width* mm (underlined ones would show)."""
        over = sum(s[2] for s in line) - width
        while over > FIT_EPS_MM and line and not line[-1][1].strip():
            run, text, w, *rest = line[-1]
            line = line[:-1]
            keep = int((w - over) / w * len(text)) if w > over else 0
            if keep:
                return [*line, (run, text[:keep], w * keep / len(text), *rest)]
            over -= w
        return line

    @staticmethod
    def _without_end_blanks(line: list[tuple]) -> list[tuple]:
        """*line* without the blanks at its end."""
        end = len(line)
        while end and not line[end - 1][1].strip():
            end -= 1
        return line[:end]

    def draw_cell_segments(self, pdf: FPDF, segments: list[tuple], line_h: float, x: float) -> None:
        """Draw *segments* (``cell_segments``) on one line from *x*."""
        with shared_baseline(pdf), bidi_lines(pdf, None):
            self._render_segment_row(pdf, segments, line_h, DEFAULT_FONT_SIZE_PT, at_x=x)
        clear_run_effects(pdf)

    def _line_box(
        self, font: ldm.FossFont, size: float, pf: Optional[ldm.FossParagraphFormat],
        line_h_override: Optional[float],
    ) -> Optional[tuple[float, float]]:
        """The line box text of *font* (at *size* pt) needs in a paragraph
        drawn with the paragraph's line height (*line_h_override*): Word's line
        is as high as its tallest text (``ParagraphRenderer.line_box_mm``).
        ``None`` (fpdf2's cell) without a paragraph format."""
        if pf is None or line_h_override is None:
            return None
        return self._writer._paragraph_renderer.line_box_mm(size, pf, font.name)

    @staticmethod
    def _continuation_width(pdf: FPDF, pieces: list[_Piece], start: int, fs: float) -> float:
        """Width of the word fragment that continues from ``pieces[start]`` on:
        the text up to the first break opportunity, spanning following pieces."""
        width = 0.0
        for pc in pieces[start:]:
            if pc.tab_upcoming is not None:
                break
            cut = _first_break(pc.text)
            head = pc.text if cut < 0 else pc.text[:cut]
            if head:
                pc.apply_font(pdf, fs)
                width += pdf.get_string_width(head)
            if cut >= 0:
                break
        return width

    @staticmethod
    def _break_before_word(pdf: FPDF, word_w: float) -> None:
        """Start a new line when a word of width *word_w* does not fit on the
        rest of the current one.

        fpdf2's ``write()`` wraps at spaces only *inside* the text it is given;
        when the first word of a call does not fit, it has no earlier space to
        break at and splits the word by character ("its e / mployees").  Word
        moves the whole word down instead.  A word wider than a full line is
        left to fpdf2 to split by character.  The limits mirror ``write()``,
        which reserves ``c_margin`` on both sides.
        """
        right = pdf.w - pdf.r_margin - 2 * pdf.c_margin
        x = pdf.get_x()
        tol = FIT_EPS_MM
        if x > pdf.l_margin + tol and x + word_w > right + tol and pdf.l_margin + word_w <= right:
            pdf.ln()

    def _write_piece(
        self, pdf: FPDF, pc: _Piece, cont_w: float, mid_word: bool, fs: float
    ) -> None:
        """Write one piece, breaking the line before a word that does not fit.

        *cont_w* is the width of the word fragment the following pieces add
        to this piece's last word; *mid_word* tells that this piece continues
        a word whose line was already chosen by the previous piece.
        """
        text = pc.text
        parts = [text]
        if cont_w > 0:
            # Write the last word separately so its break decision counts the
            # part of it that lives in the following runs.
            cut = max(text.rfind(ch) for ch in _BREAK_CHARS)
            if cut >= 0:
                parts = [text[: cut + 1], text[cut + 1 :]]
        for part_idx, part in enumerate(parts):
            pc.apply_font(pdf, fs)
            set_line_box(pdf, pc.box)
            if not part:
                continue
            word_start = (part_idx > 0 or not mid_word) and not _is_break(part[0])
            if word_start:
                cut = _first_break(part)
                if cut >= 0:
                    word_w = pdf.get_string_width(part[:cut])
                else:
                    word_w = pdf.get_string_width(part)
                    if part_idx == len(parts) - 1:
                        word_w += cont_w
                self._break_before_word(pdf, word_w)
            self._write_part(pdf, pc, part)

    def _write_part(self, pdf: FPDF, pc: _Piece, text: str) -> None:
        """``pdf.write`` *text* with the piece's link or highlight (strikethrough
        and super/subscript are set on the font, see ``apply_run_effects``)."""
        if pc.plain:
            pdf.write(h=pc.line_h, text=text)
            return
        line_h = pc.line_h
        highlight = parse_color(pc.run.font.highlight_color)
        if pc.link is not None and _is_markup_link(pc.run):
            pdf.set_text_color(*HYPERLINK_TEXT_RGB)
        link_target = self._writer._link_target_for(pdf, pc.link)
        if highlight:
            # Use cell-based rendering so the fill rectangle
            # and text are always perfectly aligned — even
            # when the run wraps across lines.
            self._write_with_highlight(pdf, text, line_h, highlight, pc.run.font, link=link_target)
        else:
            pdf.write(h=line_h, text=text, link=link_target)

    def _advance_to_tab_stop(
        self,
        pdf: FPDF,
        tab_stops: ldm.FossTabStopCollection,
        default_tab_stop: float,
        line_h: float,
        upcoming_text: str = "",
    ) -> None:
        """Advance cursor to the next tab stop position, drawing leader fill.

        Handles CENTER/RIGHT/DECIMAL alignment by offsetting the target
        position based on the width of *upcoming_text*.
        """
        w = self._writer
        current_x = pdf.get_x()
        margin_left = w._page_margin_left
        pos_from_margin = current_x - margin_left
        pos_pt = pos_from_margin / PT_TO_MM

        next_tab = tab_stops.after(pos_pt)
        if next_tab is not None:
            target_pt = next_tab.position
        else:
            step = default_tab_stop if default_tab_stop > 0 else 36.0
            target_pt = ((pos_pt // step) + 1) * step

        if next_tab and upcoming_text:
            alignment = next_tab.alignment
            text_w_mm = pdf.get_string_width(safe_text(upcoming_text))
            text_w_pt = text_w_mm / PT_TO_MM
            if alignment == FossTabAlignment.CENTER:
                target_pt -= text_w_pt / 2
            elif alignment == FossTabAlignment.RIGHT:
                target_pt -= text_w_pt
            elif alignment == FossTabAlignment.DECIMAL:
                dot_idx = -1
                for ci, ch in enumerate(upcoming_text):
                    if ch in ".,":
                        dot_idx = ci
                        break
                if dot_idx >= 0:
                    before_w = pdf.get_string_width(safe_text(upcoming_text[:dot_idx])) / PT_TO_MM
                else:
                    before_w = text_w_pt
                target_pt -= before_w

        target_x = margin_left + target_pt * PT_TO_MM
        gap = target_x - current_x
        if gap <= 0:
            return

        if next_tab and next_tab.leader > 0:
            _LEADER_CHARS = {
                FossTabLeader.DOT: ".",
                FossTabLeader.DASH: "-",
                FossTabLeader.LINE: "_",
                FossTabLeader.HEAVY: "_",
                FossTabLeader.MIDDLE_DOT: "·",
            }
            ch = _LEADER_CHARS.get(next_tab.leader, ".")
            char_w = pdf.get_string_width(ch)
            if char_w > 0:
                count = int(gap / char_w)
                if count > 0:
                    write_text(pdf, line_h, ch * count)

        pdf.set_x(target_x)

    def _segments(
        self, pdf: FPDF, runs: list[ldm.FossRun], *, is_toc: bool = False, flow_breaks: bool = False,
        measure: Optional[FPDF] = None,
    ) -> list[Tuple[ldm.FossRun, str, float, float, Optional[str], float]]:
        """The *runs* as segments of the aligned path, measured on *measure* (default: *pdf*)."""
        fs = DEFAULT_FONT_SIZE_PT
        m = pdf if measure is None else measure
        # Pre-compute chunk widths using each run's own font settings.
        # (run, text, width, size, link, small-caps scale)
        segments: list[Tuple[ldm.FossRun, str, float, float, Optional[str], float]] = []
        for run in runs:
            font = run.font
            size = font.size if font.size > 0 else fs
            # Odd parts: the page / column breaks (dropped without *flow_breaks*),
            # zero-width segments that end their line (``_wrap_segments``).
            raw = run.text or ""
            for k, text in enumerate(FLOW_BREAKS_RE.split(raw) if flow_breaks else [raw.replace("\f", "")]):
                if k % 2:
                    segments.append((run, text, 0.0, size, None, 1.0))
                    continue
                text = self._resolve_run_text(pdf, text, run)
                if not text:
                    continue
                if not is_toc and "\t" in text:
                    text = text.replace("\t", " ")
                # Split runs on ``\t`` so each tab becomes its own segment
                pieces = text.split("\t")
                for idx, piece in enumerate(pieces):
                    if idx > 0:
                        segments.append((run, "\t", 0.0, size, None, 1.0))
                    if not piece:
                        continue
                    for chunk, link in run_link_segments(run, piece):
                        for part, scale in caps_parts(chunk, font):
                            if not part:
                                continue
                            safe_part = safe_text(part)
                            apply_run_effects(m, font, default_size=fs, scale=scale)
                            part_w = m.get_string_width(safe_part)
                            segments.append((run, safe_part, part_w, size, link, scale))
        return segments

    def render_formatted_runs_aligned(
        self,
        pdf: FPDF,
        runs: list[ldm.FossRun],
        *,
        align: str = "C",
        line_h_override: Optional[float] = None,
        is_toc: bool = False,
        pf: Optional[ldm.FossParagraphFormat] = None,
        bidi: bool = False,
        rtl: bool = False,
        first_right: Optional[float] = None,
        flow_breaks: bool = False,
    ) -> None:
        """Render runs with per-run formatting inside an aligned line.

        Computes the total width of all runs, then positions the cursor
        according to *align* before emitting each run with its own font,
        color and style via ``pdf.cell()``.

        *bidi*: the lines are put in visual order (``_visual_line``) in a
        paragraph of direction *rtl*; *first_right* (mm): the right end of
        the first line when it differs from the others (the first-line
        indent of a right-to-left paragraph). *flow_breaks*: as for
        ``_render_formatted_runs``.
        """
        fs = DEFAULT_FONT_SIZE_PT
        w = self._writer
        usable_w = w._page_width - w._page_margin_left - w._page_margin_right

        segments = self._segments(pdf, runs, is_toc=is_toc, flow_breaks=flow_breaks)
        if not segments:
            return

        line_h = (
            line_h_override
            if line_h_override is not None
            else max(natural_line_height_mm(s, r.font.name) for r, _, _, s, _, _ in segments)
        )
        box_pf = pf if line_h_override is not None else None  # see ``_line_box``

        # Tab-based two-column layout (TOC entries): title on the left,
        # trailing content pinned to the right margin, same baseline.
        tab_idx = (
            next((i for i, (_, t, _, _, _, _) in enumerate(segments) if t == "\t"), None)
            if is_toc
            else None
        )
        if tab_idx is not None:
            # (a TOC entry is one line: no breaks)
            left = [s for s in segments[:tab_idx] if s[1] not in ("\t", *FLOW_BREAKS)]
            right = [s for s in segments[tab_idx + 1 :] if s[1] not in ("\t", *FLOW_BREAKS)]
            self._render_segment_row(pdf, left, line_h, fs, at_x=w._page_margin_left, pf=box_pf)
            if right:
                right_w = sum(sw for _, _, sw, _, _, _ in right)
                right_x = max(
                    w._page_margin_left,
                    w._page_margin_left + usable_w - right_w,
                )
                pdf.set_y(pdf.get_y() - line_h)  # stay on the same baseline
                self._render_segment_row(pdf, right, line_h, fs, at_x=right_x, pf=box_pf)
            pdf.set_text_color(0, 0, 0)
            clear_run_effects(pdf)
            return

        # Recompute visible-only total after tab segments have been ruled out.
        visible = [s for s in segments if s[1] != "\t"]
        if not visible:
            return
        if bidi:
            visible = self._split_levels(pdf, visible, fs, rtl)

        # Wrap at spaces between the current margins (the paragraph indents,
        # see ``_wrap_at_indent``); the first line starts where the caller put
        # the cursor (first-line indent).  Each line is placed by *align*;
        # "J" stretches the spaces of every line but the paragraph's last one
        # to the right edge, as Word does (a line ended by a manual line break
        # is stretched too).  Centred and right-aligned lines are placed by
        # their text without the spaces at the line end: Word lets those hang
        # past the margin.
        right = pdf.w - pdf.r_margin
        first_x = pdf.get_x()
        first_right = right if first_right is None else first_right
        lines = self._wrap_segments(pdf, visible, fs, first_right - first_x, right - pdf.l_margin)
        self._draw_lines(pdf, lines, align, line_h, box_pf, bidi=bidi, rtl=rtl, first_right=first_right)

    def _draw_lines(
        self,
        pdf: FPDF,
        lines: list[list[Tuple[ldm.FossRun, str, float, float, Optional[str], float]]],
        align: str,
        line_h: float,
        pf: Optional[ldm.FossParagraphFormat],
        *,
        bidi: bool,
        rtl: bool,
        first_right: Optional[float] = None,
    ) -> None:
        """Draw the wrapped *lines* placed by *align*, the first one from the cursor (to *first_right*)."""
        fs = DEFAULT_FONT_SIZE_PT
        right = pdf.w - pdf.r_margin
        first_x = pdf.get_x()
        first_right = right if first_right is None else first_right
        for k, line in enumerate(lines):
            # A line ended by a page / column break: its line is drawn (and
            # justified, as one ended by a manual line break), then the flow breaks.
            brk = line[-1][1] if line and line[-1][1] in FLOW_BREAKS else None
            if brk is not None:
                line = line[:-1]
            x0 = first_x if k == 0 else pdf.l_margin
            avail = (first_right if k == 0 else right) - x0
            if bidi:
                # Blanks at the end of the line are not drawn (Word lets them hang past the
                # line end, which is the left edge in a right-to-left paragraph).
                while line and not line[-1][1].strip():
                    line = line[:-1]
            line_w = sum(sw for _, _, sw, _, _, _ in line)
            if align in ("C", "R"):
                line_w -= self._trailing_space_width(line)
            x_start = x0
            justified = False
            if align == "C":
                x_start += (avail - line_w) / 2
            elif align == "R" or (align == "J" and rtl and k == len(lines) - 1):
                # (the last line of a justified right-to-left paragraph stays at its start: the right)
                x_start += avail - line_w
            elif align == "J" and k < len(lines) - 1:
                line = self._justify_line(line, avail - line_w)
                justified = True
            if bidi:
                line = self._visual_line(line, 1 if rtl else 0, merge=not justified)
            # Clamp to the left edge when the text is wider than the line
            x_start = max(x0, x_start)
            self._render_segment_row(pdf, line, line_h, fs, at_x=x_start, pf=pf)
            if brk is not None:
                self._writer.manual_break(pdf, brk)
        pdf.set_text_color(0, 0, 0)
        clear_run_effects(pdf)

    @staticmethod
    def _wrap_segments(
        pdf: FPDF,
        segments: list[Tuple[ldm.FossRun, str, float, float, Optional[str], float]],
        fs: float,
        first_w: float,
        rest_w: float,
        split_words: bool = True,
        strict_width: bool = False,
    ) -> list[list[Tuple[ldm.FossRun, str, float, float, Optional[str], float]]]:
        """Break *segments* into lines at spaces (``\\n``: manual line break; a
        page / column break segment ends its line as the line's last segment).

        Returns the segments of each line.  A word may span several segments
        ("grow" + "s"); it moves to the next line as a whole.  Spaces at a soft
        line end are dropped (Word lets them hang in the margin); with *split_words*
        East Asian text also breaks between characters, and a word wider than a
        whole line is split (``word_line_ends``).  A shorter word after blanks at the
        line start stays with them, or is split too (*strict_width*).
        """
        # Flatten to atoms: a word part, a run of spaces, or a line break.
        atoms: list[tuple[str, Tuple[ldm.FossRun, str, float, float, Optional[str], float]]] = []
        for seg in segments:
            run, text, _, size, link, scale = seg
            if text in FLOW_BREAKS:
                atoms.append(("brk", seg))
                continue
            for tok in re.split(r"( +|\n)", text):
                if not tok:
                    continue
                if tok == "\n":
                    atoms.append(("nl", seg))
                    continue
                apply_run_effects(pdf, run.font, default_size=fs, scale=scale)
                atom = _derive(seg, (run, tok, pdf.get_string_width(tok), size, link, scale))
                atoms.append(("space" if tok[0] == " " else "word", atom))

        lines: list[list] = []
        cur: list = []
        cur_w = 0.0
        avail = first_w
        soft_wrapped = False
        i = 0
        while i < len(atoms):
            kind, atom = atoms[i]
            if kind in ("nl", "brk"):
                if kind == "brk":
                    cur.append(atom)
                lines.append(cur)
                cur, cur_w, avail, soft_wrapped = [], 0.0, rest_w, False
                i += 1
                continue
            if kind == "space":
                if cur or not soft_wrapped:
                    cur.append(atom)
                    cur_w += atom[2]
                i += 1
                continue
            j = i
            while j < len(atoms) and atoms[j][0] == "word":
                j += 1
            word = [a for _, a in atoms[i:j]]
            word_w = sum(a[2] for a in word)
            if cur_w + word_w > avail + FIT_EPS_MM:
                full: list[list[tuple]] = []
                fits_line = split_words and word_w <= rest_w + FIT_EPS_MM
                movable = fits_line and not cur or any(a[1].strip() for a in cur)
                if split_words and (not fits_line or strict_width or any(has_east_asian(a[1]) for a in word)):
                    *full, word = RunRenderer._split_word(pdf, word, fs, avail - cur_w, rest_w, movable)
                    word_w = sum(a[2] for a in word)
                elif movable:
                    full = [[]]
                for part in full:
                    while not part and cur and not cur[-1][1].strip():
                        cur.pop()
                    lines.append(cur + part)
                    cur, cur_w, avail, soft_wrapped = [], 0.0, rest_w, True
            cur.extend(word)
            cur_w += word_w
            i = j
        lines.append(cur)
        return lines

    @staticmethod
    def _split_word(
        pdf: FPDF, word: list[tuple], fs: float, room: float, rest_w: float, movable: bool
    ) -> list[list[tuple]]:
        """The atoms of *word* split into lines of *room*, then *rest_w* mm (``word_line_ends``)."""
        widths: list[float] = []
        for run, text, _, _, _, scale in word:
            apply_run_effects(pdf, run.font, default_size=fs, scale=scale)
            widths += map(pdf.get_string_width, text)
        ends = word_line_ends("".join(a[1] for a in word), widths, room, rest_w, movable)
        lines: list[list[tuple]] = [[]]
        pos = 0
        for atom in word:
            run, text, _, size, link, scale = atom
            apply_run_effects(pdf, run.font, default_size=fs, scale=scale)
            cuts = [e - pos for e in ends if pos <= e < pos + len(text)]
            for k, (start, stop) in enumerate(zip([0, *cuts], [*cuts, len(text)])):
                if k:
                    lines.append([])
                if stop > start:
                    part = text[start:stop]
                    lines[-1].append(_derive(atom, (run, part, pdf.get_string_width(part), size, link, scale)))
            pos += len(text)
        return lines

    @staticmethod
    def _justify_line(
        line: list[Tuple[ldm.FossRun, str, float, float, Optional[str], float]],
        extra: float,
    ) -> list[Tuple[ldm.FossRun, str, float, float, Optional[str], float]]:
        """Widen the spaces of *line* to share *extra* mm equally (per space)."""
        n_spaces = sum(len(t) for _, t, _, _, _, _ in line if not t.strip())
        if extra <= 0 or n_spaces == 0:
            return line
        per_space = extra / n_spaces
        out = []
        for seg in line:
            r, t, sw, s, lk, sc = seg
            out.append(_derive(seg, (r, t, sw + per_space * len(t), s, lk, sc)) if not t.strip() else seg)
        return out

    @staticmethod
    def _split_levels(
        pdf: FPDF,
        segments: list[Tuple[ldm.FossRun, str, float, float, Optional[str], float]],
        fs: float,
        rtl: bool,
    ) -> list[_Seg]:
        """*segments* (one paragraph, logical order) split where the bidi embedding level of their
        characters changes; every piece carries its level (``complex_text.paragraph_levels``: the
        port's bidi algorithm over the whole paragraph, with each run's complex-script language)."""
        levels = complex_text.paragraph_levels([(seg[1], seg[0].font.locale_id_bi) for seg in segments], rtl)
        out: list[_Seg] = []
        pos = 0
        for seg in segments:
            run, text, width, size, link, scale = seg
            seg_levels = levels[pos:pos + len(text)]
            pos += len(text)
            start = 0
            for i in range(1, len(text) + 1):
                if i < len(text) and seg_levels[i] == seg_levels[start]:
                    continue
                part = text[start:i]
                if start == 0 and i == len(text):
                    part_w = width
                else:
                    apply_run_effects(pdf, run.font, default_size=fs, scale=scale)
                    part_w = pdf.get_string_width(part)
                piece = _Seg((run, part, part_w, size, link, scale))
                piece.level = seg_levels[start]
                out.append(piece)
                start = i
        return out

    @staticmethod
    def _visual_line(
        line: list[Tuple[ldm.FossRun, str, float, float, Optional[str], float]],
        base_level: int,
        merge: bool = True,
    ) -> list[Tuple[ldm.FossRun, str, float, float, Optional[str], float]]:
        """The atoms of one line (logical order) in visual order (UAX #9 L1-L2, ``complex_text``);
        the text of a right-to-left atom is drawn reversed, with mirrored characters (L3, L4).

        *merge*: neighbouring atoms of one run (same link, size) are drawn as one piece, so a
        right-to-left phrase is one text string, as in Word's PDFs - extractors reverse a
        right-to-left string as a whole (not for justified lines: their spaces are widened)."""
        levels = [getattr(atom, "level", 0) for atom in line]
        for i in range(len(line) - 1, -1, -1):  # L1: blanks at the line end
            if line[i][1].strip():
                break
            levels[i] = base_level
        out = []
        for i in complex_text.visual_order(levels):
            atom = line[i]
            if levels[i] % 2:
                run, text, width, size, link, scale = atom
                atom = _derive(atom, (run, complex_text.rtl_drawing_text(text), width, size, link, scale))
            prev = out[-1] if out else None
            if (
                merge and prev is not None and prev[0] is atom[0]
                and (prev[3], prev[4], prev[5]) == (atom[3], atom[4], atom[5])
            ):
                out[-1] = _derive(prev, (prev[0], prev[1] + atom[1], prev[2] + atom[2]) + tuple(prev[3:]))
                continue
            out.append(atom)
        return out

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _render_segment_row(
        self,
        pdf: FPDF,
        segments: list[Tuple[ldm.FossRun, str, float, float, Optional[str], float]],
        line_h: float,
        fs: float,
        *,
        at_x: float,
        pf: Optional[ldm.FossParagraphFormat] = None,
    ) -> None:
        """Emit *segments* on a single line starting at *at_x*; with the
        paragraph format *pf*, each segment's text has its line box."""
        pdf.set_x(at_x)
        for run, safe, seg_w, size, link, scale in segments:
            apply_run_effects(pdf, run.font, default_size=fs, scale=scale)
            if pf is not None:
                set_line_box(pdf, self._line_box(run.font, size, pf, line_h))
            highlight = parse_color(run.font.highlight_color)
            if highlight:
                self._draw_highlight(pdf, safe, line_h, highlight, run.font)
            if link is not None and _is_markup_link(run):
                pdf.set_text_color(*HYPERLINK_TEXT_RGB)
            link_target = self._writer._link_target_for(pdf, link)
            pdf.cell(w=seg_w, h=line_h, text=safe, link=link_target)
        pdf.ln(line_h)

    @staticmethod
    def _trailing_space_width(
        line: list[Tuple[ldm.FossRun, str, float, float, Optional[str], float]],
    ) -> float:
        """Width of the blank segments at the end of *line*."""
        width = 0.0
        for _, text, seg_w, _, _, _ in reversed(line):
            if text.strip():
                break
            width += seg_w
        return width

    @classmethod
    def _draw_highlight(
        cls,
        pdf: FPDF,
        text: str,
        line_h: float,
        rgb: Tuple[int, int, int],
        font: ldm.FossFont,
    ) -> None:
        """Paint a single highlight rectangle behind *text*."""
        if not text:
            return
        w = pdf.get_string_width(text)
        if w <= 0:
            return
        pdf.set_fill_color(*rgb)
        cls._fill_text_rect(pdf, pdf.get_x(), pdf.get_y(), w, line_h, font)

    def _write_with_highlight(
        self,
        pdf: FPDF,
        text: str,
        line_h: float,
        rgb: Tuple[int, int, int],
        font: ldm.FossFont,
        *,
        link: Union[int, str] = "",
    ) -> None:
        """Write *text* with a filled highlight background.

        Paints the fill rectangle separately and writes the text on top so
        the rectangle stays aligned with the glyphs.  ``pdf.cell`` offsets
        text by ``c_margin`` (1 mm by default); using ``fill=True`` would
        anchor the fill at the cell's left edge instead, producing a
        half-character drift between text and highlight.
        """
        w = self._writer
        right_edge = pdf.w - pdf.r_margin  # honours the paragraph's right indent
        pdf.set_fill_color(*rgb)

        while text:
            x = pdf.get_x()
            avail = right_edge - x
            text_w = pdf.get_string_width(text)

            if text_w <= avail:
                self._fill_text_rect(pdf, x, pdf.get_y(), text_w, line_h, font)
                pdf.cell(w=text_w, h=line_h, text=text, link=link)
                break

            # Find the last space-separated word that fits.
            words = text.split(" ")
            fit_count = 0
            for i in range(len(words)):
                test_str = " ".join(words[: i + 1])
                if pdf.get_string_width(test_str) > avail:
                    break
                fit_count = i + 1

            if fit_count:
                first = " ".join(words[:fit_count])
                rest = " ".join(words[fit_count:])
            else:  # a word wider than the line is split by character
                ends = word_line_ends(
                    words[0], [pdf.get_string_width(ch) for ch in words[0]], avail, avail, False, east_asian=False
                )
                cut = ends[0] if ends else len(words[0])
                first, rest = text[:cut], text[cut:]

            first_w = pdf.get_string_width(first)
            self._fill_text_rect(pdf, x, pdf.get_y(), first_w, line_h, font)
            pdf.cell(w=first_w, h=line_h, text=first, link=link)

            # Advance to the next line at the left margin.
            pdf.ln(line_h)
            pdf.set_x(w._page_margin_left)

            text = rest

    @staticmethod
    def _fill_text_rect(
        pdf: FPDF, x: float, y: float, w: float, h: float, font: ldm.FossFont
    ) -> None:
        """Paint the highlight rectangle behind a cell of width *w* and height *h*.

        Word fills the run's text box, not the whole line: from the font's
        ascent above the baseline to its descent below (Calibri 11 pt: a
        13.4 pt band, whatever the line spacing).  The baseline is where
        ``pdf.cell`` puts it in the cell; the rectangle shifts by
        ``pdf.c_margin`` to match the text origin ``pdf.cell`` uses; it moves
        with the text to the line's common baseline (``line_content``).
        """
        if w <= 0:
            return
        baseline = y + 0.5 * h + FPDF_BASELINE_FONT_RATIO * pdf.font_size  # drawn size, mm
        size = font.size * PT_TO_MM if font.size > 0 else pdf.font_size  # the run's own size
        asc, desc = text_box_em(pdf, font.name or "", bool(font.bold), bool(font.italic))
        with line_content(pdf, baseline):
            pdf.rect(x + pdf.c_margin, baseline - asc * size, w, (asc + desc) * size, "F")

    def _resolve_run_text(self, pdf: FPDF, text: str, run: Optional[ldm.FossRun] = None) -> str:
        """The text drawn for *run*: the result of a PAGE field (*run* tagged
        by ``visible_runs``) is the live page number in the field's number
        format (the section's page number style without a ``\\*`` switch),
        the result of a NUMPAGES / SECTIONPAGES field the live page count in
        the field's number format (Arabic without a ``\\*`` switch: Word does
        not apply the section's page number format to a count), or the stored
        result while the count is not known yet (``LdmPdfWriter.page_count``);
        any other run's text is drawn as it is."""
        page_field = getattr(run, "_page_field", None)
        if page_field is None:
            return text
        name, page_format = page_field
        if name != PAGE_FIELD_NAME:
            count = self._writer.page_count(name)
            return text if count is None else format_page_number(count, page_format)
        number = self._writer.page_number(pdf)
        return format_page_number(number, page_format, self._writer._layout.number_style)
