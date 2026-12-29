"""Paragraph rendering for the PDF writer.

Contains the unified styled-block rendering logic used by both the
legacy path and the content-sequence (mixed image+text) path,
eliminating the previous code duplication.
"""


import warnings
from contextlib import contextmanager
from typing import Iterator, Optional

from fpdf import FPDF

from aspose.words_foss import light_document_model as ldm
from aspose.words_foss._visible_runs import is_horizontal_rule_shape, shows_text
from aspose.words_foss.pdf_writer.linked_pictures import visible_runs, with_picture_text
from aspose.words_foss.model.wrap_type import FossWrapType
from aspose.words_foss.pdf_writer.constants import (
    DEFAULT_FONT_NAME,
    DEFAULT_FONT_SIZE_PT,
    EPS_MM,
    EXACT_LINE_BASELINE_RATIO,
    BOTTOM_BORDER_SLOT,
    HORIZONTAL_RULE_CHARS,
    HORIZONTAL_RULE_MIN_WIDTH_PT,
    HORIZONTAL_RULE_RGB,
    LIST_INDENT_PER_LEVEL_MM,
    PT_TO_MM,
    ListLevelAlignment,
    ListTrailingCharacter,
    RelativeVerticalPosition,
    WORD_LINE_SPACING_DIVISOR,
)
from aspose.words_foss.pdf_writer._context import PDFWriterContext
from aspose.words_foss.pdf_writer.font import (
    apply_run_font,
    natural_ascent_mm,
    natural_line_height_mm,
    reset_font,
    set_font_named,
)
from aspose.words_foss.pdf_writer.font_sources import is_symbol_font, real_fonts_available
from aspose.words_foss.pdf_writer.page_bands import register_bookmarks
from aspose.words_foss.pdf_writer.paragraph_frame import (
    FrameRecord,
    ParagraphFrame,
    contrast_runs,
)
from aspose.words_foss.model.enums import (
    FossLineSpacingRule,
    FossNumberStyle,
    FossStyleIdentifier,
    FossStyleType,
)
from aspose.words_foss.pdf_writer.text import (
    apply_caps,
    extract_link_segments,
    get_dominant_color,
    get_dominant_font_name,
    get_dominant_font_size,
    FLOW_BREAKS_RE,
    drop_trailing_flow_break,
    story_breaks,
    is_pure_page_break,
    is_toc_style,
    paragraph_align,
    safe_text,
    symbol_font_text,
    trailing_flow_break,
    write_text,
)
from aspose.words_foss.pdf_writer.complex_text import needs_bidi, shape_text
from aspose.words_foss.pdf_writer.pdf_fonts import bidi_lines, set_line_box, shared_baseline


# ``NumberStyle`` formats; unknown styles fall back to decimal.
def _format_number(num: int, number_style: int) -> str:
    if number_style == FossNumberStyle.ARABIC:
        return str(num)
    if number_style == FossNumberStyle.UPPERCASE_ROMAN:
        return _to_roman(num).upper()
    if number_style == FossNumberStyle.LOWERCASE_ROMAN:
        return _to_roman(num).lower()
    if number_style == FossNumberStyle.UPPERCASE_LETTER:
        return _to_alpha(num).upper()
    if number_style == FossNumberStyle.LOWERCASE_LETTER:
        return _to_alpha(num).lower()
    return str(num)


def _to_roman(num: int) -> str:
    if num <= 0:
        return ""
    pairs = (
        (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
        (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
        (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"),
    )
    out = []
    for value, sym in pairs:
        while num >= value:
            out.append(sym)
            num -= value
    return "".join(out)


def _to_alpha(num: int) -> str:
    if num <= 0:
        return ""
    out = ""
    while num > 0:
        num, rem = divmod(num - 1, 26)
        out = chr(ord("a") + rem) + out
    return out


def _expand_number_format(
    fmt: str,
    lst: ldm.DocList,
    counters: dict[tuple[int, int], int],
    current_level: int,
    current_style: int,
) -> str:
    """Replace ``%N`` placeholders with the counter for level ``N-1``."""
    out = []
    i = 0
    while i < len(fmt):
        ch = fmt[i]
        if ch == "%" and i + 1 < len(fmt) and fmt[i + 1].isdigit():
            lvl_idx = int(fmt[i + 1]) - 1
            if 0 <= lvl_idx < len(lst.list_levels):
                style = lst.list_levels[lvl_idx].number_style
            else:
                style = current_style
            counter = counters.get((lst.list_id, lvl_idx), 0)
            if counter == 0 and lvl_idx == current_level:
                counter = 1
            out.append(_format_number(counter, style))
            i += 2
            continue
        out.append(ch)
        i += 1
    return "".join(out)


def paragraph_gap_pt(
    prev: ldm.FossParagraphFormat, pf: ldm.FossParagraphFormat, add_up: bool = False
) -> float:
    """Word's space (pt) between adjacent paragraphs *prev* and *pf* of one story.

    * "Don't add space between paragraphs of the same style" (contextual
      spacing) set on a paragraph drops its own space after / before next to a
      paragraph of the same style.
    * By default ("HTML paragraph auto spacing") the space before only adds
      what exceeds the previous paragraph's space after (as set, even when
      contextual spacing drops it), i.e. max(after, before) without contextual
      spacing; ``do_not_use_html_paragraph_auto_spacing`` (*add_up*) adds both.

    The *add_up* switch is Word's compatibility option "Don't use HTML
    paragraph auto spacing" (``w:doNotUseHTMLParagraphAutoSpacing``, a
    compatibility setting of ECMA-376 Part 4 / [MS-DOCX]); contextual spacing is
    ``w:contextualSpacing`` (ECMA-376 Part 1 17.3.1.9).  Checked with
    Aspose.Words 26.4 layout; paragraphs around a table keep their whole
    spacing (no collapsing across it).
    """
    same = prev.style_name == pf.style_name
    after = 0.0 if same and prev.no_space_between_paragraphs_of_same_style else prev.space_after
    before = 0.0 if same and pf.no_space_between_paragraphs_of_same_style else pf.space_before
    if not add_up:
        before = max(0.0, before - prev.space_after)
    return after + before


class ParagraphRenderer:
    """Renders LDM paragraphs into PDF."""

    def __init__(self, writer: PDFWriterContext) -> None:
        self._writer = writer
        self._warned_expanded: bool = False
        # Shading/border frames of the paragraphs being rendered (innermost
        # last, ``None`` for undecorated ones) and the last finished frame.
        self._frames: list[Optional[ParagraphFrame]] = []
        self._prev_frame: Optional[FrameRecord] = None
        # (pdf, page, y, story key, format) at the end of the last paragraph's
        # space after, consumed by the next space before.
        self._spacing_mark: Optional[tuple] = None

    # ------------------------------------------------------------------
    # Line height computation
    # ------------------------------------------------------------------

    @staticmethod
    def line_height_mm(
        size_pt: float, pf: ldm.FossParagraphFormat, font_name: str = ""
    ) -> float:
        """Return the line height in mm for a run of *size_pt* inside *pf*.

        Honours Word's ``w:spacing w:lineRule="exact"`` (``rule==1``), which
        pins the line advance to a fixed point value.
        ``atLeast`` (0) acts as a floor above the natural leading;
        ``multiple`` (2) scales the natural leading by ``line_spacing/240``.
        The natural leading is that of the requested *font_name*.
        """

        natural = natural_line_height_mm(size_pt, font_name)
        ls = pf.line_spacing
        if ls <= 0:
            return natural
        if pf.line_spacing_rule == FossLineSpacingRule.EXACTLY:
            return ls * PT_TO_MM
        if pf.line_spacing_rule == FossLineSpacingRule.AT_LEAST:
            return max(natural, ls * PT_TO_MM)
        if pf.line_spacing_rule == FossLineSpacingRule.MULTIPLE:
            return natural * (ls / WORD_LINE_SPACING_DIVISOR) if ls else natural
        return natural

    @classmethod
    def line_box_mm(
        cls, size_pt: float, pf: ldm.FossParagraphFormat, font_name: str = ""
    ) -> tuple[float, float]:
        """(line height, baseline below the line top) in mm that text of
        *size_pt* in *font_name* needs on a line of *pf*
        (``AwFPDF.aw_set_line_box``: the line is as high as its tallest text
        needs, its baseline is the lowest its pieces ask for).
        """
        height = cls.line_height_mm(size_pt, pf, font_name)
        return height, cls.text_baseline_mm(height, size_pt, pf, font_name)

    @staticmethod
    def text_baseline_mm(
        height: float, size_pt: float, pf: ldm.FossParagraphFormat, font_name: str = ""
    ) -> float:
        """Distance (mm) from the top of a line of *height* (``line_height_mm``)
        to the baseline of text of *size_pt* in *font_name* on it, as Word
        places it:

        * single / "multiple": the font's ascent (``natural_ascent_mm``); the
          extra space of a multiple above single lies below the text (ideal
          PDFs: double-spaced AllStyles "Body Text 2" has the baseline of a
          single line).  Below single the text box shrinks with the line.
        * "at least": the extra space above the font's single line lies above
          the text (its descent stays at the line bottom);
        * "exactly": a fixed share of the line, whatever the font
          (``EXACT_LINE_BASELINE_RATIO``).
        """
        ascent = natural_ascent_mm(size_pt, font_name)
        if pf.line_spacing <= 0:
            return ascent
        if pf.line_spacing_rule == FossLineSpacingRule.EXACTLY:
            return EXACT_LINE_BASELINE_RATIO * height
        natural = natural_line_height_mm(size_pt, font_name)
        if pf.line_spacing_rule == FossLineSpacingRule.AT_LEAST:
            return ascent + max(0.0, height - natural)
        if pf.line_spacing_rule == FossLineSpacingRule.MULTIPLE and natural > 0:
            return ascent * min(1.0, height / natural)
        return ascent

    def empty_line_height_mm(
        self, pf: ldm.FossParagraphFormat, runs: list[ldm.FossRun]
    ) -> float:
        """Line height (mm) of a paragraph without text.

        Word sizes its single line by the paragraph mark's font: the mark's
        own formatting over the paragraph style's font (style chain); runs
        of blanks count with their own font.
        """
        size, name = self._mark_font(pf, runs)
        return self.line_height_mm(size, pf, name)

    def _mark_font(self, pf: ldm.FossParagraphFormat, runs: list[ldm.FossRun]) -> tuple[float, str]:
        """(size pt, name) of the line of a paragraph without text (``empty_line_height_mm``)."""
        size = get_dominant_font_size(runs)
        name = get_dominant_font_name(runs)
        for font in [pf.paragraph_break_font, *self._style_fonts(pf)]:
            if font is not None:
                size = size or font.size
                name = name or font.name or ""
        return size or DEFAULT_FONT_SIZE_PT, name

    def _inline_box_line(self, para: ldm.FossParagraph, shape: ldm.FossShape) -> tuple[float, float]:
        """Where an inline *shape* of *para* goes on the paragraph's first
        line (``ShapeRenderer.render_shape``): (its left from the left
        margin, baseline below the line top) in mm. Horizontally by the
        paragraph's alignment between its indents (first-line indent
        included); the baseline is that of the line's text (its dominant
        font, as the line is drawn), without text of its mark's font."""
        w = self._writer
        pf = para.paragraph_format
        first = max(0.0, pf.left_indent + pf.first_line_indent) * PT_TO_MM
        end = max(0.0, pf.right_indent) * PT_TO_MM
        # In a right-to-left paragraph the start (left) indent is on the right.
        left, right = (end, first) if pf.bidi else (first, end)
        room = w._page_width - w._page_margin_left - w._page_margin_right - left - right
        free = max(0.0, room - (shape.width or 0.0) * PT_TO_MM)
        align = paragraph_align(pf)
        x = left + (free if align == "R" else free / 2 if align == "C" else 0.0)
        runs = visible_runs(para)
        if shows_text(runs):
            size, name = get_dominant_font_size(runs) or DEFAULT_FONT_SIZE_PT, get_dominant_font_name(runs)
        else:
            size, name = self._mark_font(pf, runs)
        return x, self.line_box_mm(size, pf, name)[1]

    def _style_fonts(self, pf: ldm.FossParagraphFormat) -> list[ldm.FossFont]:
        """Fonts a paragraph's text inherits, nearest first: its paragraph
        style, the styles that one is based on, then the document defaults
        (``w:docDefaults``).  A paragraph without a style name has the default
        paragraph style: the built-in style with the Normal identifier (sti 0),
        whatever its - possibly localised - name."""
        doc = getattr(self._writer, "_doc", None)
        if doc is None:
            return []
        if pf.style_name:
            style = doc.find_style(pf.style_name)
        else:
            style = next(
                (s for s in doc.styles if s.type == FossStyleType.PARAGRAPH and s.built_in
                 and s.style_identifier == FossStyleIdentifier.NORMAL),
                None,
            )
        fonts: list[ldm.FossFont] = []
        seen: set[int] = set()
        while style is not None and id(style) not in seen:
            seen.add(id(style))
            if style.font is not None:
                fonts.append(style.font)
            style = doc.find_style(style.base_style_name) if style.base_style_name else None
        if doc.doc_defaults_font is not None:
            fonts.append(doc.doc_defaults_font)
        return fonts

    def _style_identifier(self, pf: ldm.FossParagraphFormat) -> int:
        """The paragraph style's identifier: the paragraph's own when the model
        resolved it (the bridge), else that of its named style (the FOSS DOCX
        reader keeps it on the style only)."""
        if pf.style_identifier:
            return pf.style_identifier
        doc = getattr(self._writer, "_doc", None)
        style = doc.find_style(pf.style_name) if doc is not None and pf.style_name else None
        return style.style_identifier if style is not None else pf.style_identifier

    def measured_runs(self, para: ldm.FossParagraph) -> list[ldm.FossRun]:
        """Visible runs of *para* to measure: the text of a linked picture with the font it is drawn in."""
        text_para = with_picture_text(para)
        runs = visible_runs(text_para)
        return runs if text_para is para else self._inherit_style_font(para.paragraph_format, runs)

    def _inherit_style_font(
        self, pf: ldm.FossParagraphFormat, runs: list[ldm.FossRun]
    ) -> list[ldm.FossRun]:
        """Word's inheritance for runs whose font the model left unresolved.

        A run's formatting is its own, then its paragraph style's (and the
        styles that one is based on), then the document defaults.  Readers that
        resolve formatting (DOCX, the bridge) give every run its font name and
        size; a run with neither (e.g. the FOSS Markdown reader, which keeps
        the block formatting on the paragraph style) gets the missing values
        from ``_style_fonts`` - returned as copies, other runs as they are.
        """
        if all(r.font.name or r.font.size > 0 for r in runs):
            return runs
        fonts = self._style_fonts(pf)
        if not fonts:
            return runs
        out = []
        for run in runs:
            f = run.font
            if not f.name and f.size <= 0:
                update = {
                    "name": next((x.name for x in fonts if x.name), ""),
                    "size": next((x.size for x in fonts if x.size > 0), 0.0),
                    "bold": f.bold or any(x.bold for x in fonts),
                    "italic": f.italic or any(x.italic for x in fonts),
                }
                if not f.color:
                    update["color"] = next((x.color for x in fonts if x.color), "")
                run = run.model_copy(update={"font": f.model_copy(update=update)})
            out.append(run)
        return out

    # ------------------------------------------------------------------
    # Public entry point
    # ------------------------------------------------------------------

    def render_paragraph(self, pdf: FPDF, para: ldm.FossParagraph) -> None:
        """Render a single paragraph into the PDF."""
        if is_pure_page_break(para):
            pdf.add_page(same=True)  # a page of the same section: same paper
            self._page_break_mark_line(pdf, para)
            return

        # Pagination options (keep with next / together, widow control, page
        # break before) apply to body paragraphs only: the writer's body loop
        # handles them (``_apply_pagination_controls``).

        # Capture the paragraph's top Y before body rendering — needed
        # to position anchored shapes with
        # ``relative_vertical_position == Paragraph`` ().
        paragraph_top_y = pdf.get_y()

        # The destination's left is where the paragraph's lines start
        # (``_wrap_at_indent``: page/column margin + left indent).
        para_left = self._writer._page_margin_left + max(0.0, para.paragraph_format.left_indent * PT_TO_MM)
        register_bookmarks(pdf, para, self._writer._anchor_links, x=para_left)
        self._emit_bookmark_outlines(pdf, para)
        # Paragraphs nested in this one (text boxes, a header drawn on a page
        # break) get their own frames; only top-level ones join boxes.
        frame = self._open_frame(pdf, para, may_join=not self._frames)
        # Text wraps around anchored shapes only in the body flow (headers,
        # footers and text boxes are drawn with auto page break off).
        in_body_flow = not self._frames and not self._writer._in_table and pdf.auto_page_break
        self._frames.append(frame)
        try:
            if in_body_flow:
                with self._writer._shape_renderer.wrap_bands_scope(pdf):
                    self._render_paragraph_body(pdf, para, paragraph_top_y)
            else:
                self._render_paragraph_body(pdf, para)
        finally:
            self._frames.pop()
            # A paragraph without text lines (empty, image only) leaves it unused.
            self._writer._shape_renderer.first_line_space_mm = None
        self._prev_frame = frame.close(pdf) if frame is not None else None

        self._render_paragraph_relative_shapes(pdf, para, paragraph_top_y)

        # The breaks inside the text were drawn where they stand (``breaks_flow``);
        # the one ending the paragraph breaks the flow after its space after.
        brk = trailing_flow_break(para) if in_body_flow else None
        if brk is not None:
            self._writer.manual_break(pdf, brk)
            self._page_break_mark_line(pdf, para)

    def breaks_flow(self, pdf: FPDF) -> bool:
        """True while the lines of a body paragraph are drawn: only there do
        the page and column breaks in its text break the flow. In headers /
        footers, text boxes and table cells they do not (``story_breaks``);
        table cells are mostly laid out by the table renderer."""
        return len(self._frames) == 1 and not self._writer._in_table and bool(pdf.auto_page_break)

    def _page_break_mark_line(self, pdf: FPDF, para: ldm.FossParagraph) -> None:
        """Pre-2013 documents (``split_pg_break_and_para_mark``, e.g. DOC
        files): the mark of a paragraph that ends with a page break goes to
        the new page as an empty line with the paragraph's space after; the
        next paragraph keeps its space before (Aspose.Words 26.4 does the
        same). Word 2013+ keeps the mark on the old page. The mark after a
        column break always goes to the new column (the compatibility option
        is about page breaks only; Aspose.Words 26.4 does so in both modes)."""
        brk = trailing_flow_break(para)
        if brk is None or (brk == "\f" and not self.compat().split_pg_break_and_para_mark):
            return
        pf = para.paragraph_format
        self._frames.append(None)  # still this paragraph's story level (see ``_spacing_mark``)
        try:
            pdf.ln(self.empty_line_height_mm(pf, []))
            self._apply_space_after(pdf, pf)
        finally:
            self._frames.pop()

    def _render_paragraph_relative_shapes(
        self, pdf: FPDF, para: ldm.FossParagraph, paragraph_top_y: float
    ) -> None:
        """Draw shapes anchored ``relative_vertical_position == Paragraph``.

        The shape's ``top`` field carries the raw OOXML
        ``<wp:positionV/posOffset>`` in points; convert to mm and add
        the paragraph's actual top Y so the shape lands where Word
        places it.
        """
        extras = [
            e for e in para._children
            if isinstance(e, ldm.FossShape) and e._is_positioned
            and e.relative_vertical_position == RelativeVerticalPosition.PARAGRAPH
        ]
        if not extras:
            return
        saved_x, saved_y = pdf.get_x(), pdf.get_y()
        for shape in extras:
            y_mm = paragraph_top_y + shape.top * PT_TO_MM
            self._writer._shape_renderer.render_positioned_shape(
                pdf, shape, y_override=y_mm,
            )
        pdf.set_xy(saved_x, saved_y)

    # ------------------------------------------------------------------
    # Outline helpers
    # ------------------------------------------------------------------

    def _effective_headings_outline_levels(self) -> int:
        """Return the effective headings outline depth."""
        oo = self._writer.options.outline_options
        return max(oo.headings_outline_levels, 0)

    def _effective_bookmarks_outline_level(self) -> int:
        """Return the default bookmark outline level (0: bookmarks not in the outline)."""
        return self._writer.options.outline_options.default_bookmarks_outline_level

    def _start_section_safe(self, pdf: FPDF, text: str, level: int) -> None:
        """Call ``pdf.start_section`` filling any gaps fpdf2 would reject."""
        w = self._writer
        for gap in range(w._last_outline_level + 1, level):
            pdf.start_section("", level=gap - 1)
        w._last_outline_level = level
        pdf.start_section(text, level=level - 1)

    def _emit_heading_outline(self, pdf: FPDF, text: str, level: int) -> None:
        """Emit a PDF outline entry for a heading if allowed by OutlineOptions."""
        w = self._writer
        oo = w.options.outline_options
        # TODO: implement expanded_outline_levels via PDF /Count post-processing
        if oo.expanded_outline_levels > 0 and not self._warned_expanded:
            warnings.warn(
                "OutlineOptions.expanded_outline_levels is not yet implemented; "
                "the value will be ignored",
                stacklevel=2,
            )
            self._warned_expanded = True
        max_level = self._effective_headings_outline_levels()
        if level > max_level:
            return
        if w._in_table and not oo.create_outlines_for_headings_in_tables:
            return
        self._start_section_safe(pdf, text, level)

    def emit_destinations(self, pdf: FPDF, para: ldm.FossParagraph, x: float) -> None:
        """Bookmarks and outline entries of *para* drawn outside ``render_paragraph`` (cell text), at the cursor."""
        register_bookmarks(pdf, para, self._writer._anchor_links, x=x)
        self._emit_bookmark_outlines(pdf, para)
        pf = para.paragraph_format
        if pf.is_heading:
            text = self._plain_text_from_runs(list(visible_runs(para))).strip()
            if text:
                self._emit_heading_outline(pdf, text, min(pf.outline_level + 1, 6))

    def start_story(self) -> None:
        """The next paragraph starts a story (a cell): its own space before, no gap with the previous one."""
        self._spacing_mark = None

    def _emit_bookmark_outlines(self, pdf: FPDF, para: ldm.FossParagraph) -> None:
        """Emit outline entries for bookmarks in this paragraph."""
        if para.paragraph_format.is_heading:
            return
        oo = self._writer.options.outline_options
        default_level = self._effective_bookmarks_outline_level()
        for extra in para._children:
            if not isinstance(extra, ldm.FossBookmarkStart) or not extra.name:
                continue
            if extra.name.startswith("_"):
                continue
            levels = oo.bookmarks_outline_levels
            bm_level = levels[extra.name] if levels.contains(extra.name) else default_level
            if bm_level <= 0:
                continue
            self._start_section_safe(pdf, extra.name, bm_level)

    # ------------------------------------------------------------------
    # Body dispatcher
    # ------------------------------------------------------------------

    def _render_paragraph_body(
        self, pdf: FPDF, para: ldm.FossParagraph, paragraph_top_y: Optional[float] = None
    ) -> None:
        """Render paragraph body: floating images, then styled content.

        *paragraph_top_y* is given for body-flow paragraphs, whose anchored
        wrapped shapes are placed relative to it (see ShapeRenderer).
        """
        w = self._writer
        para = with_picture_text(para)
        pdf.set_x(w._page_margin_left)  # why: the shapes are drawn from the cursor

        # Draw floating (wrapNone) images at their anchor coordinates
        w._shape_renderer.render_floating_images(pdf, para)

        # Anchored (is_inline=False) wrapped images float — don't take inline space.
        w._shape_renderer.render_anchored_wrapped_shapes(pdf, para, paragraph_top_y)

        # ``is_inline=None`` (untagged shapes from older fixtures) is treated as inline.
        has_mixed = any(
            isinstance(i, ldm.FossShape)
            and i.has_image
            and i.is_inline is not False
            and not i._is_positioned
            and i.wrap_type != FossWrapType.NONE
            for i in para._children
        )
        if has_mixed:
            self._render_content_sequence(pdf, para)
            return

        # Legacy path: no inline images — emit any standalone shapes first.
        for item in para._children:
            if isinstance(item, ldm.FossShape):
                if item._is_positioned or item.wrap_type == FossWrapType.NONE:
                    continue
                if item.is_inline is False:
                    # Anchored/floating; already drawn above.
                    continue
                if item.has_image and item.image_data is not None:
                    w._shape_renderer.render_shape(pdf, item)
                elif item.text_box or is_horizontal_rule_shape(item):
                    w._shape_renderer.render_shape(pdf, item, self._inline_box_line(para, item))

        pf = para.paragraph_format
        align = paragraph_align(pf)

        # Ensure each paragraph starts at the left margin.
        pdf.set_x(w._page_margin_left)

        self._render_styled_block(
            pdf, contrast_runs(pf, self._inherit_style_font(pf, visible_runs(para))), pf,
            para.list_format, para.list_label, align,
        )

    # ------------------------------------------------------------------
    # Unified styled-block rendering (DRY fix)
    # ------------------------------------------------------------------

    def _render_styled_block(
        self,
        pdf: FPDF,
        runs: list[ldm.FossRun],
        pf: ldm.FossParagraphFormat,
        list_format: Optional[ldm.FossListFormat],
        list_label: Optional[ldm.FossListLabel],
        align: str,
    ) -> None:
        """Shared heading/code/quote/list/normal rendering logic.

        This single method replaces the duplicated branching that
        previously existed in both ``_render_paragraph_body`` and
        ``_render_content_sequence``'s ``_flush_styled`` closure.
        """
        w = self._writer
        fs = DEFAULT_FONT_SIZE_PT
        # A page / column break in the text ends its line and continues the
        # paragraph on the next page / column, as a natural break would: no
        # new space before, first-line indent or list label there; the space
        # after comes at the paragraph's end. The break ending the paragraph
        # is drawn after it (``render_paragraph``).
        flow_breaks = self.breaks_flow(pdf)
        if flow_breaks:
            runs = drop_trailing_flow_break(runs)
        else:
            runs = story_breaks(runs, in_cell=w._in_table)

        # Apply space before
        self._apply_space_before(pdf, pf)

        if self._is_horizontal_rule(pf, runs):
            self._draw_horizontal_rule(pdf, pf)
            return

        # Heading
        if pf.is_heading:
            level = min(pf.outline_level + 1, 6)
            run_size = get_dominant_font_size(runs)
            size = run_size if run_size > 0 else fs
            line_h = self.line_height_mm(size, pf, get_dominant_font_name(runs))
            text = self._plain_text_from_runs(runs)
            if text.strip():
                self._emit_heading_outline(pdf, text.strip(), level)
            with w._tag(pdf, f"/H{level}", title=text.strip()):
                heading_color = get_dominant_color(runs)
                narrow = w._run_renderer.too_narrow(pdf, runs)
                if narrow:
                    w._run_renderer.render_formatted_runs(
                        pdf, runs, align=align, line_h_override=line_h, pf=pf, flow_breaks=flow_breaks,
                    )
                if runs:
                    apply_run_font(pdf, runs[0].font, default_size=size)
                else:
                    set_font_named(pdf, DEFAULT_FONT_NAME, size=size)
                if heading_color:
                    pdf.set_text_color(*heading_color)
                text = shape_text(text)
                # Each line in its line box, as the run renderer's lines.
                with bidi_lines(pdf, bool(pf.bidi) if needs_bidi(text, bool(pf.bidi)) else None), \
                        shared_baseline(pdf):
                    set_line_box(pdf, self.line_box_mm(size, pf, get_dominant_font_name(runs)))
                    # (odd parts: the breaks between the lines)
                    for k, part in enumerate([] if narrow else FLOW_BREAKS_RE.split(text) if flow_breaks else [text]):
                        if k % 2:
                            w.manual_break(pdf, part)
                        else:
                            pdf.multi_cell(w=0, h=line_h, text=safe_text(part), align=align, new_x="LMARGIN")
            self._apply_space_after(pdf, pf)
            reset_font(pdf)
            return

        # List item
        if list_format and list_format.is_list_item:
            level = list_format.list_level_number
            # Marker at ``npos`` (left_indent + first_line_indent), text at ``tpos`` (left_indent).
            text_indent_mm = (
                pf.left_indent * PT_TO_MM
                if pf.left_indent > 0
                else LIST_INDENT_PER_LEVEL_MM * (level + 1)
            )
            marker_indent_mm = max(0.0, text_indent_mm + pf.first_line_indent * PT_TO_MM)
            label = list_label.label_string if list_label and list_label.label_string else ""
            label_font = list_label.font if label else None
            if not label:
                label = self._compute_list_label(list_format)
                label_font = self._list_level_font(list_format)
            with w._tag(pdf, "/LI"):
                run_size = get_dominant_font_size(runs)
                effective_fs = run_size if run_size > 0 else fs
                line_h = self.line_height_mm(
                    effective_fs, pf, get_dominant_font_name(runs)
                )
                lvl = self._list_level(list_format)
                tab_stops = self._tab_stops_with_hanging(
                    pf, text_indent_mm / PT_TO_MM if text_indent_mm > marker_indent_mm else 0.0
                )
                with self._wrap_at_indent(pdf, text_indent_mm, pf.right_indent * PT_TO_MM), \
                        shared_baseline(pdf):
                    # The label sits in the line box of the item's text (``line_box_mm``).
                    set_line_box(pdf, self.line_box_mm(effective_fs, pf, get_dominant_font_name(runs)))
                    # The label in its own font (installed fonts: e.g. Cyrillic
                    # "а)" labels); a core family when there is none.
                    label_style = (
                        ("B" if label_font.bold else "") + ("I" if label_font.italic else "")
                        if label_font is not None
                        else ""
                    )
                    label_family = (label_font.name if label_font is not None else "") or DEFAULT_FONT_NAME
                    if not real_fonts_available() or is_symbol_font(label_family):
                        label_family, label_style = DEFAULT_FONT_NAME, ""
                    set_font_named(pdf, label_family, style=label_style, size=effective_fs)
                    # Bullets are symbol-font codes (Symbol U+F0B7 ...): draw them in
                    # the matching core font, at the label's own size, rather than
                    # transliterating to a text-font character.
                    symbol = (
                        symbol_font_text(label, label_font.name) if label and label_font else None
                    )
                    if symbol:
                        family, glyphs, factor = symbol
                        label_fs = label_font.size if label_font.size > 0 else effective_fs
                        pdf.set_font(family, size=label_fs * factor)
                    else:
                        glyphs = safe_text(label) if label else ""
                    # The level's alignment places the label relative to its
                    # number position: right-aligned labels ("III.") end there.
                    label_x = marker_indent_mm
                    if glyphs and lvl is not None and lvl.alignment in (
                        ListLevelAlignment.CENTER, ListLevelAlignment.RIGHT
                    ):
                        label_w = pdf.get_string_width(glyphs)
                        label_x -= label_w / 2 if lvl.alignment == ListLevelAlignment.CENTER else label_w
                    pdf.set_x(w._page_margin_left + max(0.0, label_x))
                    if glyphs:
                        write_text(pdf, line_h, glyphs)
                        set_font_named(pdf, label_family, style=label_style, size=effective_fs)
                        # Trailing character: a tab to the next stop (the
                        # hanging indent counts as one), a space, or nothing.
                        trailing = (
                            lvl.trailing_character if lvl is not None else ListTrailingCharacter.TAB
                        )
                        if trailing == ListTrailingCharacter.TAB:
                            w._run_renderer._advance_to_tab_stop(
                                pdf, tab_stops, w._default_tab_stop, line_h,
                            )
                        elif trailing == ListTrailingCharacter.SPACE:
                            pdf.write(h=line_h, text=" ")
                    else:
                        pdf.set_x(pdf.l_margin)
                    # Same line pitch as the label, so the paragraph's line
                    # spacing rule applies to list items too.
                    w._run_renderer.render_formatted_runs(
                        pdf,
                        runs,
                        align=align,  # the aligned path starts the first line after the label
                        newline=True,
                        line_h_override=line_h,
                        tab_stops=tab_stops,
                        default_tab_stop=w._default_tab_stop,
                        pf=pf,
                        flow_breaks=flow_breaks,
                    )
            self._apply_space_after(pdf, pf)
            return

        # Normal paragraph — render with inline formatting
        if not shows_text(runs):
            # One line of the paragraph mark, then the space after as for text.
            pdf.ln(self.empty_line_height_mm(pf, runs))
            self._apply_space_after(pdf, pf)
            return

        run_size = get_dominant_font_size(runs) or fs
        line_h = self.line_height_mm(run_size, pf, get_dominant_font_name(runs))
        hanging_pt = pf.left_indent if pf.first_line_indent < 0 else 0.0

        # Indents are on the start / end side: in a right-to-left paragraph the "left" indent and the
        # first-line indent are on the right (Word; ISO/IEC 29500-1 17.3.1.12 ind start / end).
        start_mm, end_mm = pf.left_indent * PT_TO_MM, pf.right_indent * PT_TO_MM
        rtl = bool(pf.bidi)
        with w._tag(pdf, "/P"), self._wrap_at_indent(
            pdf, end_mm if rtl else start_mm, start_mm if rtl else end_mm
        ):
            # First line at start + first-line indent; wrapped lines at the start indent.
            first_indent_mm = max(0.0, (pf.left_indent + pf.first_line_indent) * PT_TO_MM)
            first_right = None
            if rtl:
                pdf.set_x(pdf.l_margin)
                first_right = w._page_width - w._page_margin_right - first_indent_mm
            else:
                pdf.set_x(w._page_margin_left + first_indent_mm)
            w._run_renderer.render_formatted_runs(
                pdf,
                runs,
                align=align,
                line_h_override=line_h,
                is_toc=is_toc_style(self._style_identifier(pf)),
                tab_stops=self._tab_stops_with_hanging(pf, hanging_pt),
                default_tab_stop=w._default_tab_stop,
                pf=pf,
                first_right=first_right,
                flow_breaks=flow_breaks,
            )
        self._apply_space_after(pdf, pf)

    @contextmanager
    def _wrap_at_indent(
        self, pdf: FPDF, indent_mm: float, right_indent_mm: float = 0.0
    ) -> Iterator[None]:
        """Start wrapped lines at the paragraph's left indent and end them at
        its right indent.

        fpdf2 returns to ``l_margin`` on every line break and wraps at
        ``r_margin``, so the indents are set as the margins while the
        paragraph's lines are written.
        """
        saved, saved_r = pdf.l_margin, pdf.r_margin
        indented = self._writer._page_margin_left + max(0.0, indent_mm)
        indented_r = self._writer._page_margin_right + max(0.0, right_indent_mm)
        pdf.l_margin = indented  # not set_left_margin(): it would move the cursor
        pdf.r_margin = indented_r
        try:
            yield
        finally:
            # A column switch mid-paragraph has already set the new column's margins.
            if pdf.l_margin == indented:
                pdf.l_margin = saved
            if pdf.r_margin == indented_r:
                pdf.r_margin = saved_r

    @staticmethod
    def _tab_stops_with_hanging(
        pf: ldm.FossParagraphFormat, hanging_pt: float
    ) -> ldm.FossTabStopCollection:
        """The paragraph's tab stops plus Word's implicit stop at the hanging
        indent (*hanging_pt*, 0 = none): a tab after a list label or a typed
        "4.1.1" moves the text to where the wrapped lines start."""
        stops = ldm.FossTabStopCollection(
            tab_stops=list(pf.tab_stops) if pf.tab_stops is not None else []
        )
        if hanging_pt > 0 and not any(abs(t.position - hanging_pt) * PT_TO_MM < EPS_MM for t in stops):
            stops.add(hanging_pt)
        return stops

    # ------------------------------------------------------------------
    # Content-sequence path (mixed image+text paragraphs)
    # ------------------------------------------------------------------

    def _render_content_sequence(self, pdf: FPDF, para: ldm.FossParagraph) -> None:
        """Render a paragraph using content_sequence to preserve XML element order."""
        w = self._writer
        pf = para.paragraph_format
        align = paragraph_align(pf)

        self._apply_space_before(pdf, pf)

        pending_runs: list[ldm.FossRun] = []
        # Field codes are not text: only visible runs (this also tags HYPERLINK results with their target).
        visible = {id(run) for run in visible_runs(para)}

        def _flush_styled() -> None:
            if not pending_runs:
                return
            runs_snapshot = list(pending_runs)
            pending_runs.clear()
            plain = safe_text("".join(r.text or "" for r in runs_snapshot))
            if not plain:
                return
            self._render_styled_block(
                pdf, contrast_runs(pf, self._inherit_style_font(pf, runs_snapshot)), pf,
                para.list_format, para.list_label, align,
            )

        for item in para._children:
            if isinstance(item, ldm.FossShape):
                if item._is_positioned or item.wrap_type == FossWrapType.NONE:
                    continue  # drawn by positioned/floating pass
                if item.is_inline is False:
                    continue  # anchored/floating; drawn separately
                if item.has_image and item.image_data is not None:
                    _flush_styled()
                    w._shape_renderer.render_shape(pdf, item)
                elif item.text_box:
                    _flush_styled()
                    w._shape_renderer.render_shape(pdf, item, self._inline_box_line(para, item))
            elif isinstance(item, ldm.FossRun) and id(item) in visible:
                pending_runs.append(item)

        _flush_styled()

    # ------------------------------------------------------------------
    # List label helpers
    # ------------------------------------------------------------------

    @staticmethod
    def _is_horizontal_rule(pf: ldm.FossParagraphFormat, runs: list[ldm.FossRun]) -> bool:
        if not pf.borders or len(pf.borders) <= BOTTOM_BORDER_SLOT:
            return False
        bottom = pf.borders[BOTTOM_BORDER_SLOT]
        if bottom.line_style <= 0 or bottom.line_width < HORIZONTAL_RULE_MIN_WIDTH_PT:
            return False
        return not any((run.text or "").strip(HORIZONTAL_RULE_CHARS) for run in runs)

    def _draw_horizontal_rule(self, pdf: FPDF, pf: ldm.FossParagraphFormat) -> None:
        w = self._writer
        y = pdf.get_y() + self.line_height_mm(DEFAULT_FONT_SIZE_PT, pf) / 2
        bottom = pf.borders[BOTTOM_BORDER_SLOT]
        pdf.set_line_width(bottom.line_width * PT_TO_MM)
        pdf.set_draw_color(*HORIZONTAL_RULE_RGB)
        pdf.line(w._page_margin_left, y, w._page_width - w._page_margin_right, y)
        pdf.set_y(y)
        self._apply_space_after(pdf, pf)

    def _list_level(self, list_format: ldm.FossListFormat) -> Optional[ldm.FossListLevel]:
        """The list level the paragraph belongs to, if the document has it."""
        doc = getattr(self._writer, "_doc", None)
        if doc is None:
            return None
        return doc.resolve_list_level(list_format.list_id, list_format.list_level_number)

    def _list_level_font(self, list_format: ldm.FossListFormat) -> Optional[ldm.FossFont]:
        """Font of the list level's own label (``<w:lvl><w:rPr>``), if any."""
        lvl = self._list_level(list_format)
        return lvl.font if lvl is not None else None

    def _compute_list_label(
        self, list_format: ldm.FossListFormat
    ) -> Optional[str]:
        """Generate the marker for an ordered/bulleted list item."""
        w = self._writer
        doc = getattr(w, "_doc", None)
        if doc is None:
            return None
        list_id = list_format.list_id
        level = list_format.list_level_number
        lst = doc.get_list(list_id)
        if lst is None or not lst.list_levels:
            return None
        lvl = doc.resolve_list_level(list_id, level)
        if lvl is None:
            return None
        if level >= len(lst.list_levels):
            level = len(lst.list_levels) - 1
        if lvl.number_style in (FossNumberStyle.BULLET, FossNumberStyle.NONE):
            return lvl.number_format

        key = (list_id, level)
        counters = w._list_counters
        if key not in counters:
            counters[key] = max(lvl.start_at, 1)
        else:
            counters[key] += 1
        # Advancing a level resets all deeper-level counters.
        for k in list(counters.keys()):
            if k[0] == list_id and k[1] > level:
                counters.pop(k, None)

        fmt = lvl.number_format or "%1."
        return _expand_number_format(fmt, lst, counters, level, lvl.number_style)

    # ------------------------------------------------------------------
    # Spacing helpers
    # ------------------------------------------------------------------

    def _open_frame(
        self, pdf: FPDF, para: ldm.FossParagraph, may_join: bool
    ) -> Optional[ParagraphFrame]:
        """Frame for the paragraph's shading/borders, or ``None`` if it has none."""
        pf = para.paragraph_format
        if self._is_horizontal_rule(pf, visible_runs(para)):
            return None  # drawn as a rule by ``_draw_horizontal_rule``
        w = self._writer
        return ParagraphFrame.open(
            pdf, pf, w._page_margin_left, w._page_width - w._page_margin_right,
            self._prev_frame, may_join,
        )

    def _current_frame(self, pf: ldm.FossParagraphFormat) -> Optional[ParagraphFrame]:
        frame = self._frames[-1] if self._frames else None
        return frame if frame is not None and frame.pf is pf else None

    def _apply_space_before(self, pdf: FPDF, pf: ldm.FossParagraphFormat) -> None:
        """Add vertical space before a paragraph based on space_before.

        A top border also pushes the first line down by its spacing and width;
        the frame's top is where the first line starts.
        """
        # A paragraph the writer moved to a new page starts at its top.
        dropped = pf is self._writer._space_before_dropped_pf
        prev, self._spacing_mark = self._spacing_mark, None
        space = 0.0
        if prev is not None and not dropped and prev[:4] == (
            pdf, pdf.page, pdf.get_y(), (pdf.auto_page_break, len(self._frames))
        ):
            # Right below the previous paragraph of the same story, whose
            # space after is already there: Word's gap replaces it.
            prev_pf = prev[4]
            add_up = self.compat().do_not_use_html_paragraph_auto_spacing
            space = paragraph_gap_pt(prev_pf, pf, add_up) - prev_pf.space_after
        elif not dropped:
            space = max(0.0, pf.space_before)
        if space:
            pdf.ln(space * PT_TO_MM)
        # Kept when the first line is pushed below a shape (``wrap_bands_scope``).
        self._writer._shape_renderer.first_line_space_mm = max(0.0, space) * PT_TO_MM
        frame = self._current_frame(pf)
        if frame is not None and frame.top is None:
            extent = frame.top_extent_mm()
            if extent > 0:
                pdf.ln(extent)
            frame.top = (pdf.page, pdf.get_y())

    def _apply_space_after(self, pdf: FPDF, pf: ldm.FossParagraphFormat) -> None:
        """Add vertical space after a paragraph based on space_after.

        The frame's bottom is below the last line; a bottom border needs its
        spacing and width there before the space after.
        """
        frame = self._current_frame(pf)
        if frame is not None:
            frame.bottom = (pdf.page, pdf.get_y())
            extent = frame.bottom_extent_mm()
            if extent > 0:
                pdf.ln(extent)
        if pf.space_after > 0:
            pdf.ln(pf.space_after * PT_TO_MM)
        # Where the next paragraph would start if nothing else (a table, a
        # page break, ...) comes between: see ``_apply_space_before``. Header
        # and text box paragraphs (no auto page break / nested) are other stories.
        self._spacing_mark = (
            pdf, pdf.page, pdf.get_y(), (pdf.auto_page_break, len(self._frames)), pf,
        )

    def move_spacing_mark(self, pdf: FPDF, y: float) -> None:
        """The next paragraph, moved down from *y* to the cursor (below a wrap
        obstacle), still follows the previous paragraph: its space before is
        Word's gap minus the previous space after (``_apply_space_before``)."""
        mark = self._spacing_mark
        if mark is not None and mark[:3] == (pdf, pdf.page, y):
            self._spacing_mark = (pdf, pdf.page, pdf.get_y(), *mark[3:])

    def compat(self) -> ldm.FossCompatibilityOptions:
        """The document's compatibility options (Word 2013+ defaults without one)."""
        doc = getattr(self._writer, "_doc", None)
        return getattr(doc, "compatibility_options", None) or ldm.FossCompatibilityOptions()

    # ------------------------------------------------------------------
    # Text helpers (thin wrappers for para-level use)
    # ------------------------------------------------------------------

    @staticmethod
    def _plain_text_from_runs(runs: list[ldm.FossRun]) -> str:
        """Return plain text from a list of runs, stripping Markdown links."""

        return "".join(
            apply_caps(chunk, run.font)
            for run in runs
            for chunk, _ in extract_link_segments(run.text or "")
        )

