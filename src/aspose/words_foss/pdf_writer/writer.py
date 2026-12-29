"""PDF writer orchestrator operating on the light document model.

Converts an ldm.Document into a PDF file using fpdf2.  This is a thin
orchestrator that delegates to specialised sub-renderers for paragraphs,
tables, shapes, and formatted runs.
"""


import re
from contextlib import contextmanager
from pathlib import Path
from typing import Iterator, Optional, Union

from fpdf import FPDF
from fpdf.prefs import ViewerPreferences

from aspose.words_foss import light_document_model as ldm
from aspose.words_foss._visible_runs import NUMPAGES_FIELD_NAME, shows_text
from aspose.words_foss.pdf_writer.constants import (
    A4_HEIGHT_MM,
    A4_WIDTH_MM,
    COMPLIANCE_TO_VERSION,
    DEFAULT_FONT_NAME,
    DEFAULT_FONT_SIZE_PT,
    DEFAULT_MARGIN_MM,
    PT_TO_MM,
)
from aspose.words_foss.pdf_writer.font import set_font_named
from aspose.words_foss.pdf_writer.pdf_fonts import AwFPDF, FontContext
from aspose.words_foss.pdf_writer.page_bands import (
    PageLayout,
    install_page_footer,
    install_page_header,
    section_layouts,
)
from aspose.words_foss.pdf_writer.linked_pictures import visible_runs, with_picture_text
from aspose.words_foss.pdf_writer.paragraph_renderer import ParagraphRenderer, paragraph_gap_pt
from aspose.words_foss.pdf_writer.run_renderer import RunRenderer
from aspose.words_foss.pdf_writer.shape_renderer import (
    REL_H_COLUMN,
    REL_V_LINE,
    REL_V_PARAGRAPH,
    ShapeRenderer,
    keep_on_page,
)
from aspose.words_foss.pdf_writer.table_renderer import TableRenderer
from aspose.words_foss.pdf_writer.text_frame import render_text_frame, split_frames
from aspose.words_foss.pdf_writer.text import (
    apply_caps,
    cell_text,
    drop_trailing_flow_break,
    ends_with_page_break,
    extract_link_segments,
    has_column_break,
    is_pure_page_break,
    has_east_asian,
    is_toc_style,
    paragraph_align,
    plain_text,
    safe_text,
    word_line_ends,
)
from aspose.words_foss.foss_saving import PdfSaveOptions, PdfZoomBehavior
from aspose.words_foss.model.enums import FossSectionStart, FossTabAlignment

# Tolerance (mm) for comparing computed lengths / positions: float rounding,
# far below anything visible (1e-2 mm = 0.03 pt).
_EPS_MM = 0.01

# Word's default tab stop interval when the document sets none
# (``w:defaultTabStop`` default: 720 twips = 0.5 inch = 36 pt).
WORD_DEFAULT_TAB_STOP_PT = 36.0

_FIT_HEIGHT = PdfZoomBehavior.FIT_HEIGHT
_FIT_BOX = PdfZoomBehavior.FIT_BOX

_ZOOM_BEHAVIOR_TO_DISPLAY_MODE = {
    PdfZoomBehavior.FIT_PAGE: "fullpage",
    PdfZoomBehavior.FIT_WIDTH: "fullwidth",
}

_OPEN_ACTION_RE = re.compile(rb"/OpenAction\s*\[[^\]]*\]")

_ZOOM_BEHAVIOR_TO_DEST = {
    _FIT_HEIGHT: b"/FitV null",
    _FIT_BOX: b"/FitB",
}


def _remove_open_action(pdf_bytes: bytes) -> bytes:
    match = _OPEN_ACTION_RE.search(pdf_bytes)
    if match is None:
        return pdf_bytes
    return pdf_bytes[: match.start()] + b" " * len(match.group()) + pdf_bytes[match.end() :]


def _replace_open_action(pdf_bytes: bytes, zoom_behavior: str) -> bytes:
    match = _OPEN_ACTION_RE.search(pdf_bytes)
    if match is None:
        return pdf_bytes
    page_ref_match = re.search(rb"\d+ \d+ R", match.group())
    if page_ref_match is None:
        return pdf_bytes
    page_ref = page_ref_match.group()
    dest = _ZOOM_BEHAVIOR_TO_DEST[zoom_behavior]
    new_action = b"/OpenAction [" + page_ref + b" " + dest + b"]"
    old = match.group()
    if len(new_action) <= len(old):
        padded = new_action + b" " * (len(old) - len(new_action))
    else:
        padded = new_action
    return pdf_bytes[: match.start()] + padded + pdf_bytes[match.end() :]


class _ColumnState:
    """Tracks multi-column layout position within a section."""

    __slots__ = (
        "ncols", "col_x", "col_w", "line_between", "current",
        "margin_top", "margin_left", "margin_right",
    )

    def __init__(
        self,
        ncols: int,
        col_x: list[float],
        col_w: list[float],
        line_between: bool,
        current: int,
        margin_top: float,
        margin_left: float,
        margin_right: float,
    ) -> None:
        self.ncols = ncols
        self.col_x = col_x
        self.col_w = col_w
        self.line_between = line_between
        self.current = current
        self.margin_top = margin_top
        self.margin_left = margin_left
        self.margin_right = margin_right


class LdmPdfWriter:
    """Converts a ``light_document_model.Document`` to a PDF file."""

    def __init__(self, options: Optional[PdfSaveOptions] = None):
        self.options = options or PdfSaveOptions()
        # Page layout defaults — overridden by write() from section page_setup
        self._page_margin_left = DEFAULT_MARGIN_MM
        self._page_margin_right = DEFAULT_MARGIN_MM
        self._page_margin_bottom = DEFAULT_MARGIN_MM
        self._page_width = A4_WIDTH_MM
        self._page_height = A4_HEIGHT_MM
        self._page_full_margin_left = DEFAULT_MARGIN_MM
        self._page_full_margin_right = DEFAULT_MARGIN_MM
        # Section page layout of the current page, and the one that takes
        # over on the next new page (see ``_apply_pending_layout``).
        self._layout = PageLayout(None)
        self._pending_layout: Optional[PageLayout] = None
        # Printed number of the pending layout's first page when its section restarts the numbering.
        self._pending_number: Optional[int] = None
        # Internal-link registry: anchor name -> fpdf2 link ID.
        self._anchor_links: dict[str, int] = {}
        # Names of the document's bookmarks (None: not known, link every anchor).
        self._bookmark_names: Optional[set[str]] = None
        # Printed page number minus pdf.page_no() (``page_number``); a section restarting the
        # numbering resets it on its first page.
        self._page_number_offset = 0
        # Outline generation state
        self._in_table: bool = False
        self._last_outline_level: int = 0
        # Exposed to sub-renderers that need style lookups (e.g. table borders).
        self._doc: Optional[ldm.FossDocument] = None
        self._list_counters: dict[tuple[int, int], int] = {}
        # Shapes already drawn out-of-band (currently anchored-wrapped
        # images placed at the prior column's bottom by the balancer);
        # the paragraph renderer skips re-drawing them.
        self._pre_rendered_shapes: set[int] = set()
        # Per-column last cursor Y in the active multi-column flow;
        # exposed so floating tables can pick the right column's
        # anchor Y instead of the live cursor.
        self._active_col_y: dict[int, float] = {}
        # Column geometry of that flow (None outside multi-column sections).
        self._active_col_state: Optional[_ColumnState] = None
        # Images pre-drawn at a column's bottom by the balancer, as
        # (page_no, col_idx, top, bottom): a later continuous section's
        # text in that column starts below them (wrap top-and-bottom).
        self._col_obstacles: list[tuple[int, int, float, float]] = []
        # Pagination controls: Y where body text starts on the current page,
        # the page break trigger to restore after an early widow break, and
        # a scratch FPDF for measuring text widths.
        self._flow_top_y: float = 0.0
        # Page of the body flow's last column break in the current section.
        self._col_break_page: Optional[int] = None
        self._saved_page_break_trigger: Optional[float] = None
        self._measure_pdf: Optional[FPDF] = None
        # Fonts of the current / last write (see ``write``).
        self._font_context = FontContext()
        self.font_warnings: list[str] = self._font_context.warnings
        # Format of the paragraph just moved to a new page by those controls:
        # its space before is dropped there (see ``_soft_page_break``).
        self._space_before_dropped_pf: Optional[ldm.FossParagraphFormat] = None
        # Page counts for NUMPAGES / SECTIONPAGES (``page_count``): the section layouts of the pass, the section
        # (index in ``_layouts``) of each page the pass made, whether it drew such a field, and the counts the
        # previous pass made - (pages of the document, pages of each section), None in the first pass.
        self._layouts: list[PageLayout] = []
        self._page_sections: dict[int, int] = {}
        self._page_count_fields = False
        self._page_counts: Optional[tuple[int, tuple[int, ...]]] = None

        # Sub-renderers (composed, not inherited)
        self._new_renderers()

    def _new_renderers(self) -> None:
        """Sub-renderers (composed, not inherited) with a fresh state: they keep
        some layout state between blocks (spacing marks, the previous frame)."""
        self._paragraph_renderer = ParagraphRenderer(self)
        self._run_renderer = RunRenderer(self)
        self._shape_renderer = ShapeRenderer(self)
        self._table_renderer = TableRenderer(self)

    def write(self, doc: ldm.FossDocument, output_path: Union[str, Path]) -> None:
        """Convert *doc* to PDF and write to *output_path*.

        A NUMPAGES / SECTIONPAGES field shows a number known only once the
        layout is done, and the width of that number moves the text around it
        (a centred or right-aligned "Page 3 of 12", a line that wraps). So the
        document is laid out again with the counts of the previous pass until
        a pass makes the counts it was given (normally the second one). The
        first pass draws the stored results. A layout whose counts cycle (the number's own width
        changing the count back) stops at the first repeated counts.
        Documents without these fields are laid out once.
        """
        output_path = Path(output_path)

        self._page_counts = None
        pdf = self._render(doc)
        tried: set[tuple[int, tuple[int, ...]]] = set()
        while self._page_count_fields and (counts := self._counted_pages(pdf)) not in tried:
            tried.add(counts)
            self._page_counts = counts
            pdf = self._render(doc)

        self._apply_viewer_options(pdf)
        self._apply_document_info(pdf, doc)

        output_path.parent.mkdir(parents=True, exist_ok=True)

        if self.options.zoom_behavior == PdfZoomBehavior.NONE:
            pdf_bytes = pdf.output()
            pdf_bytes = _remove_open_action(pdf_bytes)
            output_path.write_bytes(pdf_bytes)
        elif self.options.zoom_behavior in (_FIT_HEIGHT, _FIT_BOX):
            pdf_bytes = pdf.output()
            pdf_bytes = _replace_open_action(pdf_bytes, self.options.zoom_behavior)
            output_path.write_bytes(pdf_bytes)
        else:
            pdf.output(str(output_path))

    def _counted_pages(self, pdf: FPDF) -> tuple[int, tuple[int, ...]]:
        """The page counts of the pass that made *pdf*: its number of pages and
        the number of pages of each section (``_page_sections``; pages a
        rewound trial rendering added past the end do not count)."""
        total = pdf.pages_count
        per_section = [0] * len(self._layouts)
        for page, section in self._page_sections.items():
            if page <= total:
                per_section[section] += 1
        return total, tuple(per_section)

    def page_count(self, field_name: str) -> Optional[int]:
        """What a NUMPAGES (*field_name*) or SECTIONPAGES field shows on the
        current page: the number of pages of the document, or of the section
        the page belongs to (the one whose header / footer it has), as the
        previous layout pass counted them; None in the first pass (see
        ``write``)."""
        self._page_count_fields = True
        if self._page_counts is None:
            return None
        total, per_section = self._page_counts
        if field_name == NUMPAGES_FIELD_NAME:
            return total
        section = self._section_index()
        return per_section[section] if section < len(per_section) else None

    def _section_index(self) -> int:
        """Index of the current page's section (its layout in ``_layouts``)."""
        return next((i for i, layout in enumerate(self._layouts) if layout is self._layout), 0)

    def _render(self, doc: ldm.FossDocument) -> FPDF:
        """Lay *doc* out into a new FPDF (one layout pass of ``write``)."""
        self._new_renderers()
        self._page_count_fields = False
        self._page_sections = {}

        # Fresh anchor-link state per write
        self._anchor_links = {}
        self._bookmark_names = {
            bm.name
            for bm in doc.get_child_nodes(ldm.FossNodeType.BOOKMARK_START, deep=True)
            if bm.name
        }
        self._default_tab_stop = doc.default_tab_stop
        self._in_table = False
        self._last_outline_level = 0
        self._doc = doc
        self._list_counters = {}
        self._pre_rendered_shapes = set()

        # Page geometry and header / footer stories of every section; the
        # first section's apply from the first page on.
        layouts = section_layouts(doc)
        self._layouts = layouts
        first = layouts[0]

        # Installed fonts are referenced by name, never embedded (EMBED_NONE);
        # substitutions / missing glyphs are collected in ``font_warnings``.
        self._font_context = FontContext()
        self.font_warnings = self._font_context.warnings
        self._measure_pdf = None
        pdf = AwFPDF(unit="mm", format=(first.width, first.height), font_context=self._font_context)
        self._apply_text_inset(pdf)
        # Apply PDF version from compliance setting
        version = COMPLIANCE_TO_VERSION.get(self.options.compliance)
        if version:
            pdf.pdf_version = version

        # Page numbers start at 1 unless the first section restarts them
        self._page_number_offset = first.starting_number - 1 if first.restart_numbering else 0

        first.first_page = 1
        self._pending_layout = None
        self._pending_number = None
        self._space_before_dropped_pf = None
        self._apply_page_layout(pdf, first)

        install_page_header(pdf, self, layouts)
        install_page_footer(pdf, self, layouts)
        self._install_flow_top_tracking(pdf)

        pdf.add_page()
        set_font_named(pdf, DEFAULT_FONT_NAME, size=DEFAULT_FONT_SIZE_PT)

        # Render cover-page positioned shapes first
        self._shape_renderer.render_positioned_shapes(pdf, doc)

        # Body
        active_col_state: Optional[_ColumnState] = None
        prev_section: Optional[ldm.FossSection] = None
        # Per-column "cursor parked here last time" Y; balanced flows
        # bounce between columns and each side has to resume from its
        # own last position instead of the page top.
        col_y: dict[int, float] = {}
        for sec_idx, section in enumerate(doc.sections):
            layout = layouts[sec_idx]
            section_start = section.page_setup.section_start
            if (
                section_start == FossSectionStart.CONTINUOUS
                and not self._layout.same_paper(layout)
            ):
                # Word cannot change the paper mid-page: a continuous section
                # with another page size / orientation starts a new page.
                section_start = FossSectionStart.NEW_PAGE

            # Continuous / new-column section breaks inherit the previous
            # flow when column geometry is unchanged.
            continues_flow = (
                active_col_state is not None
                and section_start in (FossSectionStart.CONTINUOUS, FossSectionStart.NEW_COLUMN)
                and self._column_layouts_match(prev_section, section)
            )
            # NewColumn without a shared column flow acts like NextPage
            # (Word does the same).
            new_column = continues_flow and section_start == FossSectionStart.NEW_COLUMN

            if continues_flow:
                col_state = active_col_state
                self._continue_page_with(pdf, layout)
            else:
                if active_col_state is not None:
                    col_y[active_col_state.current] = pdf.get_y()
                    self._restore_full_width(
                        pdf, active_col_state.margin_left, active_col_state.margin_right,
                    )
                    self._remove_column_hook(pdf)
                    if section_start == FossSectionStart.CONTINUOUS:
                        # Continuous break out of a column flow: the new
                        # layout starts below the lowest column, not at the
                        # Y of whichever column the flow ended in.
                        pdf.set_y(self._skip_column_obstacles(
                            pdf, range(active_col_state.ncols), max(col_y.values()),
                            section.body.children,
                        ))
                    active_col_state = None
                if sec_idx > 0 and section_start != FossSectionStart.CONTINUOUS:
                    self._start_section_page(pdf, section_start, layout)
                elif sec_idx > 0:
                    # Word lays a continuous section out between its own
                    # left / right margins at once.
                    self._set_side_margins(pdf, layout.margin_left, layout.margin_right)
                    self._continue_page_with(pdf, layout)
                # Columns of the section's own margins (in effect from here).
                col_state = self._init_column_state(
                    section, self._page_full_margin_left, self._page_full_margin_right,
                    layout.margin_top,
                )
                col_y = {}
                self._col_obstacles = []
                if col_state is not None:
                    self._install_column_hook(pdf, col_state, col_y)
                    self._apply_column(pdf, col_state, 0)
                    active_col_state = col_state
                    # A section starting mid-page starts every column at
                    # that Y, not at the page top (above it is earlier text).
                    for col_idx in range(col_state.ncols):
                        col_y[col_idx] = pdf.get_y()

            self._active_col_y = col_y
            self._active_col_state = col_state
            if new_column:
                self.break_flow(pdf)
            col_w_mm = (
                col_state.col_w[0] if col_state and col_state.col_w else 0.0
            )

            children = list(section.body.children)
            # Non-final sections carry their ``w:sectPr`` inside an empty
            # paragraph at the very end. Word doesn't render it; we did,
            # which left an extra blank line of space before the next
            # section's first floating element. A paragraph holding a shape
            # (an inline text box or picture, a floating object's anchor) is
            # not empty: it is drawn.
            is_last_section = sec_idx == len(doc.sections) - 1
            if not is_last_section and children and isinstance(children[-1], ldm.FossParagraph):
                tail = children[-1]
                if not "".join(r.text or "" for r in tail.runs).strip() \
                        and not any(isinstance(c, ldm.FossShape) for c in tail._children):
                    children = children[:-1]
            # Framed paragraphs leave the flow (``text_frame``): the flow's
            # blocks see their real neighbours (spacing, keep chains, column
            # balance); each frame is drawn where the flow reaches its anchor.
            children, frames_at = split_frames(children)

            # Common start Y of the section's columns and, per column, where
            # its text really starts (below a wrapped image of an earlier
            # section) — see ``_start_continuous_columns``.
            section_y = pdf.get_y()
            section_page = pdf.page_no()
            if continues_flow and not new_column and col_state is not None:
                section_y = self._start_continuous_columns(
                    pdf, col_state, col_y, children, col_w_mm,
                )

            # Word balances the columns of a section's last page only when a
            # continuous section break ends the section (not before a next /
            # odd / even page break, nor at the document's end), and never on
            # a page holding a manual column break: the break ends its column
            # by hand, the content before it stays there, the rest flows on.
            # So the blocks up to the last column break are not balanced
            # (balancing must not push the break itself into a later column).
            balance_h: Optional[float] = None
            last_col_break = -1
            if col_state is not None and self._ends_with_continuous_break(doc, sec_idx):
                balance_h = self._section_balance_height(col_state, children)
                last_col_break = max(
                    (i for i, c in enumerate(children)
                     if isinstance(c, ldm.FossParagraph) and has_column_break(c)),
                    default=-1,
                )
            self._col_break_page = None
            # (page, its ``_last_page_share``) of a page after the section's first
            page_share: Optional[tuple[int, Optional[tuple[float, float]]]] = None

            for child_idx, child in enumerate(children):
                for frame in frames_at.get(child_idx, ()):
                    render_text_frame(self, pdf, frame)
                if (
                    col_state is not None
                    and balance_h is not None
                    and child_idx > last_col_break
                    and col_state.current < col_state.ncols - 1
                ):
                    child_h = self._estimate_child_height(
                        child, col_w_mm, children[child_idx - 1] if child_idx else None,
                    )
                    target_y: Optional[float] = None
                    if pdf.page_no() == section_page and last_col_break < 0:
                        target_y = self._balanced_bottom(pdf, col_state, section_y, balance_h)
                    else:
                        if page_share is None or page_share[0] != pdf.page_no():
                            page_share = (pdf.page_no(), self._last_page_share(
                                pdf, col_state, col_y, children[child_idx:], col_w_mm,
                            ))
                        if page_share[1] is not None:
                            target_y = self._balanced_bottom(pdf, col_state, *page_share[1])
                    # Blocks are not split between columns here: the break
                    # goes to the block boundary nearest the target (before
                    # this block when more than half of it would pass it).
                    if target_y is not None and pdf.get_y() + child_h / 2 > target_y:
                        text_bottom = pdf.get_y()
                        if isinstance(child, ldm.FossParagraph):
                            self._pre_draw_anchored_wrapped(pdf, child)
                        # The column's text ends above the pre-drawn image;
                        # the image is kept as a column obstacle instead.
                        col_y[col_state.current] = text_bottom
                        self._force_next_column(pdf, col_state, col_y)

                if isinstance(child, ldm.FossParagraph):
                    early_break = self._apply_pagination_controls(pdf, children, child_idx)
                    self._skip_wrap_bands_before(pdf, children, child_idx)
                    self._paragraph_renderer.render_paragraph(pdf, child)
                    self._space_before_dropped_pf = None
                    nxt = children[child_idx + 1] if child_idx + 1 < len(children) else None
                    if (
                        isinstance(nxt, ldm.FossParagraph) and ends_with_page_break(child)
                        and not doc.compatibility_options.split_pg_break_and_para_mark
                    ):
                        # A page break ending a paragraph keeps the paragraph
                        # mark on the old page (Word 2013+): the next paragraph
                        # starts the new page as after a natural break, without
                        # its space before. (Older documents move the mark to
                        # the new page: ``_page_break_mark_line``.)
                        self._space_before_dropped_pf = nxt.paragraph_format
                    if early_break:
                        self._restore_page_break_trigger(pdf)
                elif isinstance(child, ldm.FossTable):
                    self._in_table = True
                    self._table_renderer.render_table(pdf, child)
                    self._in_table = False
            for frame in frames_at.get(len(children), ()):
                render_text_frame(self, pdf, frame)

            if col_state is not None:
                col_y[col_state.current] = pdf.get_y()

            prev_section = section

        if active_col_state is not None:
            self._restore_full_width(
                pdf, active_col_state.margin_left, active_col_state.margin_right,
            )
            self._remove_column_hook(pdf)
        self._active_col_state = None
        return pdf

    @staticmethod
    def _apply_text_inset(pdf: FPDF) -> None:
        """No fpdf2 cell inset (``c_margin``, 1 mm a side).

        Word puts text exactly at the margin / indent / cell padding; the
        extra 1 mm on each side of every line decides line breaks (a line
        that just fits in Word wrapped here).  Same layout model with
        installed fonts and with the core-font fallback.
        """
        pdf.c_margin = 0.0

    # ------------------------------------------------------------------
    # Viewer-option helpers
    # ------------------------------------------------------------------

    @staticmethod
    def _apply_document_info(pdf: FPDF, doc: ldm.FossDocument) -> None:
        """Document information dictionary from the built-in properties, as Aspose.Words writes it."""
        props = doc.built_in_properties
        for name, setter in (("title", pdf.set_title), ("author", pdf.set_author), ("subject", pdf.set_subject),
                             ("keywords", pdf.set_keywords), ("name_of_application", pdf.set_creator)):
            if props.get(name):
                setter(props[name])

    def _apply_viewer_options(self, pdf: FPDF) -> None:
        opts = self.options
        if opts.display_doc_title:
            pdf.viewer_preferences = ViewerPreferences(display_doc_title=True)

        zb = opts.zoom_behavior
        display_mode = _ZOOM_BEHAVIOR_TO_DISPLAY_MODE.get(zb)
        if display_mode is not None:
            pdf.set_display_mode(display_mode)
        elif zb == PdfZoomBehavior.ZOOM_FACTOR and opts.zoom_factor:
            # 0 means "unspecified", not a zoom of nothing.
            pdf.set_display_mode(opts.zoom_factor)

    # ------------------------------------------------------------------
    # Column balancing
    # ------------------------------------------------------------------

    def _section_balance_height(self, col_state: _ColumnState, children: list) -> Optional[float]:
        """Estimated inline-flow height (mm) of a section's *children*
        (already filtered to skip section-marker paragraphs) that the
        columns share; None when there is nothing to balance."""
        col_w = col_state.col_w[0] if col_state.col_w else 0.0
        if col_w <= 0:
            return None
        total_h = self._estimate_blocks_height(children, col_w)
        return total_h if total_h > 0 else None

    @staticmethod
    def _ends_with_continuous_break(doc: ldm.FossDocument, sec_idx: int) -> bool:
        """True when a continuous section break ends section *sec_idx*: the
        next section starts on the same page. Only then does Word balance the
        columns of the section's last page."""
        if sec_idx + 1 >= len(doc.sections):
            return False
        return doc.sections[sec_idx + 1].page_setup.section_start == FossSectionStart.CONTINUOUS

    def _last_page_share(
        self,
        pdf: FPDF,
        state: _ColumnState,
        col_y: dict[int, float],
        rest: list,
        col_w_mm: float,
    ) -> Optional[tuple[float, float]]:
        """(Top Y, content height) the columns of the current page share when
        it is the balanced section's last page (a page after the section's
        first, or after the page of its last column break): the text already
        on the page plus the estimated *rest* of the section fit side by side
        in its columns. None when they do not (a page before the last: the
        columns fill to the bottom and break as any page, a table between its
        rows - ideal AllStyles2007 p. 7) or when the page holds a manual
        column break (Word does not balance it)."""
        if pdf.page_no() == self._col_break_page:
            return None
        top = self._flow_top_y
        used = sum(col_y.get(c, top) - top for c in range(state.current)) + pdf.get_y() - top
        height = used + self._estimate_blocks_height(rest, col_w_mm)
        if top + height / state.ncols > self._page_height - self._page_margin_bottom:
            return None
        return top, height

    def _start_continuous_columns(
        self,
        pdf: FPDF,
        state: _ColumnState,
        col_y: dict[int, float],
        children: list,
        col_w_mm: float,
    ) -> tuple[float, dict[int, float]]:
        """Start a continuous section inside the running column flow.

        Word begins it in column 0 with every column at one Y: just below
        the lowest text any column of the previous section reached (images
        pre-drawn at a column's bottom don't count; text wraps below them).
        A column whose room starts below where the whole section would
        end in the next column stays empty (approximation of Word's
        balanced layout, observed on two_columns.docx; Word's balancing
        algorithm is not documented). Returns that common Y.
        """
        col_y[state.current] = pdf.get_y()
        y0 = max(col_y.get(c, pdf.get_y()) for c in range(state.ncols))
        starts: dict[int, float] = {}
        for col_idx in range(state.ncols):
            col_y[col_idx] = y0
            starts[col_idx] = self._skip_column_obstacles(pdf, (col_idx,), y0, children)
        section_h = self._estimate_blocks_height(children, col_w_mm)
        col_idx = 0
        while (
            col_idx + 1 < state.ncols
            and starts[col_idx] >= starts[col_idx + 1] + section_h
        ):
            col_idx += 1
        self._apply_column(pdf, state, col_idx)
        pdf.set_y(starts[col_idx])
        return y0

    def _balanced_bottom(
        self, pdf: FPDF, state: _ColumnState, start_y: float, total_h: float,
    ) -> float:
        """Bottom Y (mm) of the current column of a balanced section that
        starts at *start_y* on this page.

        Word's balancing algorithm is not documented. Approximation that
        reproduces Word's output (ideal two_columns.docx, sections 1 and 3):
        every column takes an equal share of the section's content height
        *total_h* (floating tables included: they push the text of their
        column down), measured from where its text can start - below the
        obstacles at the section's start (images pre-drawn there by an
        earlier section, ``_col_obstacles``). At most the page bottom."""
        y = start_y
        page = pdf.page_no()
        for _ in range(len(self._col_obstacles)):  # obstacles can be stacked
            hit = [bottom for o_page, o_col, top, bottom in self._col_obstacles
                   if o_page == page and o_col == state.current and top <= y < bottom]
            if not hit:
                break
            y = max(hit)
        return min(y + total_h / state.ncols, self._page_height - self._page_margin_bottom)

    def _skip_column_obstacles(self, pdf: FPDF, cols, y: float, children: list) -> float:
        """Move *y* below the column obstacles of *cols* that the first line
        of *children* (the content to come) hits."""
        first = children[0] if children else None
        if isinstance(first, ldm.FossParagraph):
            line_h = self._paragraph_lines(pdf, first)[1]
        else:
            line_h = DEFAULT_FONT_SIZE_PT * PT_TO_MM
        page = pdf.page_no()
        moved = True
        while moved:
            moved = False
            for o_page, o_col, top, bottom in self._col_obstacles:
                if o_page == page and o_col in cols and y < bottom and y + line_h > top:
                    y = bottom
                    moved = True
        return y

    def _force_next_column(
        self,
        pdf: FPDF,
        state: _ColumnState,
        col_y: dict[int, float],
    ) -> None:
        next_col = state.current + 1
        if next_col >= state.ncols:
            return
        if state.line_between:
            mid_x = (
                state.col_x[state.current]
                + state.col_w[state.current]
                + state.col_x[next_col]
            ) / 2
            pdf.line(mid_x, state.margin_top, mid_x, self._page_height - self._page_margin_bottom)
        self._apply_column(pdf, state, next_col)
        pdf.set_y(col_y.get(next_col, state.margin_top))

    def _start_section_page(self, pdf: FPDF, section_start: int, layout: PageLayout) -> None:
        """Begin a section with *layout* on a new page per its ``section_start``.

        NewColumn/NextPage (1/2) take the next page; EvenPage/OddPage (3/4)
        want a first page with an even / odd printed number. Continuing the
        numbering, one blank page is added first when the next number has the
        wrong parity (still a page of the previous section, as in Word). A
        section restarting the numbering at a number of the wrong parity
        starts at the next number instead, with no blank page (the number the
        blank page would take; Aspose.Words 26.4 numbers it so). The section's
        page size, orientation, margins, header / footer and numbering apply
        from its first page on (``_apply_pending_layout``).
        """
        number = layout.starting_number if layout.restart_numbering else None
        if section_start in (FossSectionStart.EVEN_PAGE, FossSectionStart.ODD_PAGE):
            want_even = section_start == FossSectionStart.EVEN_PAGE
            if number is not None:
                if (number % 2 == 0) != want_even:
                    number += 1
            elif ((self.page_number(pdf) + 1) % 2 == 0) != want_even:
                pdf.add_page(same=True)
        self._pending_layout = layout
        self._pending_number = number
        # fpdf2 formats are portrait; the layout's width / height are oriented.
        landscape = layout.width > layout.height
        pdf.add_page(
            orientation="L" if landscape else "P",
            format=(min(layout.width, layout.height), max(layout.width, layout.height)),
        )

    def _continue_page_with(self, pdf: FPDF, layout: PageLayout) -> None:
        """Continue the current page with a section of *layout* (continuous
        or new-column break): the page keeps its size, top / bottom margins
        and header / footer; the section's ones (and a restarted numbering)
        apply from the next page."""
        layout.first_page = pdf.page_no()
        self._pending_layout = layout
        self._pending_number = layout.starting_number if layout.restart_numbering else None

    def _set_side_margins(self, pdf: FPDF, left: float, right: float) -> None:
        """Page-wide left / right margins (mm) of the text."""
        self._restore_full_width(pdf, left, right)
        # Full-page margins persist while ``_page_margin_left`` /
        # ``_page_margin_right`` shrink to the active column edges in
        # multi-column flows. Floating tables / shapes need the
        # original page margins to compute their position.
        self._page_full_margin_left = left
        self._page_full_margin_right = right

    def _apply_page_layout(self, pdf: FPDF, layout: PageLayout) -> None:
        """Make *layout* the current page's: margins, page break margin and the
        writer's page geometry (the page size itself is set by ``add_page``)."""
        self._layout = layout
        self._page_width = layout.width
        self._page_height = layout.height
        self._page_margin_bottom = layout.margin_bottom
        pdf.set_margins(layout.margin_left, layout.margin_top, layout.margin_right)
        pdf.set_auto_page_break(auto=True, margin=layout.margin_bottom)
        self._set_side_margins(pdf, layout.margin_left, layout.margin_right)

    def _apply_pending_layout(self, pdf: FPDF) -> None:
        """On a new page: switch to the layout of the section that started
        before it (``_start_section_page`` / ``_continue_page_with``). The
        cursor goes to the new top-left margin corner."""
        layout = self._pending_layout
        if layout is None:
            return
        self._pending_layout = None
        if layout.first_page is None:
            layout.first_page = pdf.page_no()
        if self._pending_number is not None:
            self._page_number_offset = self._pending_number - pdf.page_no()
            self._pending_number = None
        self._apply_page_layout(pdf, layout)
        pdf.set_xy(layout.margin_left, layout.margin_top)

    def page_number(self, pdf: FPDF) -> int:
        """Printed number of the current page (what a PAGE field shows)."""
        return pdf.page_no() + self._page_number_offset

    def column_left_mm(self) -> float:
        """Left edge (mm) of the text column the body flow is in: the current
        column of a multi-column section, else the page's left margin
        (``relativeFrom="column"`` positions are measured from it)."""
        state = self._active_col_state
        if state is not None:
            return state.col_x[state.current]
        return getattr(self, "_page_full_margin_left", self._page_margin_left)

    def wrap_obstacle(self, pdf: FPDF, x0: float, x1: float, top: float, bottom: float) -> None:
        """Register an object drawn out of the text flow at x *x0*..*x1*,
        y *top*..*bottom* (mm) as a top-and-bottom wrap obstacle: body lines
        of the text column(s) it lands in that would cut into it restart below
        it (``ShapeRenderer.wrap_bands_scope``), and in a multi-column flow
        it is an obstacle of those columns (``_col_obstacles``)."""
        state = self._active_col_state
        if state is None:
            left, right = self._page_margin_left, self._page_width - self._page_margin_right
        else:
            cols = [
                c for c in range(state.ncols)
                if x0 < state.col_x[c] + state.col_w[c] and x1 > state.col_x[c]
            ] or [state.current]
            left = min(state.col_x[c] for c in cols)
            right = max(state.col_x[c] + state.col_w[c] for c in cols)
            for c in cols:
                self._col_obstacles.append((pdf.page_no(), c, top, bottom))
        self._shape_renderer._wrap_bands.append(
            (id(pdf), pdf.page, min(left, x0), max(right, x1), top, bottom)
        )

    def break_flow(self, pdf: FPDF) -> None:
        """Continue in the next column when the cursor is in a multi-column
        flow with a column left; otherwise start a new page.

        For content that breaks explicitly (table rows) instead of through
        fpdf2's ``accept_page_break``, which the column hook overrides.
        """
        state = self._active_col_state
        if (
            state is not None
            and state.current + 1 < state.ncols
            # Only from the column itself, not from a cell / floating box.
            and abs(pdf.l_margin - state.col_x[state.current]) < _EPS_MM
        ):
            self._active_col_y[state.current] = pdf.get_y()
            self._force_next_column(pdf, state, self._active_col_y)
            return
        pdf.add_page(same=True)  # a page of the same section: same paper

    def manual_break(self, pdf: FPDF, brk: str) -> None:
        """A break in a body paragraph's text (``text.FLOW_BREAKS``): a page
        break ("\\f") continues on the next page; a column break ("\\v") in the
        next column of a multi-column section, from its last column or in a
        one-column section on the next page (Word).

        Unlike ``break_flow`` it does not compare the left margin with the
        column's: a body paragraph's indents move it."""
        state = self._active_col_state
        if brk == "\v" and state is not None:
            # The page holding a column break is not balanced (see ``write``).
            self._col_break_page = pdf.page_no()
        if brk == "\v" and state is not None and state.current + 1 < state.ncols:
            self._active_col_y[state.current] = pdf.get_y()
            self._force_next_column(pdf, state, self._active_col_y)
            return
        pdf.add_page(same=True)  # a page of the same section: same paper

    def _pre_draw_anchored_wrapped(self, pdf: FPDF, para: ldm.FossParagraph) -> None:
        """Render a paragraph's anchored-wrapped images at the cursor.

        Used right before a balanced column break so each image stays
        in the prior column, like Word's column-balanced output. Their
        ids land in ``_pre_rendered_shapes`` so the paragraph renderer
        doesn't draw them a second time.
        """
        from aspose.words_foss.model.wrap_type import FossWrapType

        anchored = [
            item for item in para._children
            if isinstance(item, ldm.FossShape)
            and not item._is_positioned
            and item.is_inline is False
            and item.wrap_type != FossWrapType.NONE
            and item.has_image and item.image_data is not None
        ]
        if not anchored:
            return
        for item in anchored:
            self._pre_rendered_shapes.add(id(item))
        self._shape_renderer.render_anchored_wrapped_shapes(pdf, para)
        # The shape renderer skipped them because of the id() guard, so
        # draw them here directly.
        from io import BytesIO
        paragraph_top_y = pdf.get_y()
        for item in anchored:
            img_bytes = item.image_data.image_bytes
            if not img_bytes:
                continue
            w_pt = item.width or 0.0
            h_pt = item.height or 0.0
            w_mm = w_pt * PT_TO_MM
            h_mm = h_pt * PT_TO_MM
            saved_x, saved_y = pdf.get_x(), pdf.get_y()
            if item.relative_horizontal_position == REL_H_COLUMN:
                # Column-relative: ``left`` (pt) from the column's left edge.
                x = self.column_left_mm() + item.left * PT_TO_MM
            else:
                x = item._page_left_mm if item._page_left_mm > 0 else saved_x
            if item.relative_vertical_position in (REL_V_PARAGRAPH, REL_V_LINE):
                # Relative to the paragraph / line: ``top`` below the anchor
                # paragraph's top, kept on the page - as in the body flow
                # (ShapeRenderer.render_anchored_wrapped_shapes).
                x, y = keep_on_page(self, x, paragraph_top_y + item.top * PT_TO_MM, w_mm, h_mm)
            else:
                x = max(x, self._page_margin_left)
                y = saved_y
            img_bytes = self._shape_renderer.compress_image_bytes(img_bytes)
            pdf.image(BytesIO(img_bytes), x=x, y=y, w=w_mm, h=h_mm)
            pdf.set_xy(saved_x, max(saved_y, y + h_mm))
            state = self._active_col_state
            if state is not None:
                self._col_obstacles.append(
                    (pdf.page_no(), state.current, y, y + h_mm)
                )

    def _estimate_child_height(
        self, child: Union[ldm.FossParagraph, ldm.FossTable], col_w_mm: float,
        prev: Union[ldm.FossParagraph, ldm.FossTable, None] = None,
    ) -> float:
        """Approximate inline-flow height the child consumes (mm); *prev* is
        the block before it in the same story (``None`` at its start)."""
        if isinstance(child, ldm.FossParagraph):
            return self._estimate_paragraph_height(child, col_w_mm, prev)
        if isinstance(child, ldm.FossTable):
            return self._estimate_table_height(child, col_w_mm)
        return 0.0

    def _estimate_blocks_height(self, children: list, col_w_mm: float) -> float:
        """Approximate inline-flow height (mm) of the consecutive *children*."""
        return sum(
            self._estimate_child_height(child, col_w_mm, children[i - 1] if i else None)
            for i, child in enumerate(children)
        )

    def _space_before_mm(
        self, para: ldm.FossParagraph, prev: Union[ldm.FossParagraph, ldm.FossTable, None]
    ) -> float:
        """Space (mm) *para* adds above its first line once *prev* added its
        whole space after: Word's gap between them minus that space after
        (negative when contextual spacing drops it). After a table or at the
        start of a story: the paragraph's own space before."""
        pf = para.paragraph_format
        if not isinstance(prev, ldm.FossParagraph):
            return pf.space_before * PT_TO_MM
        prev_pf = prev.paragraph_format
        add_up = self._paragraph_renderer.compat().do_not_use_html_paragraph_auto_spacing
        gap = paragraph_gap_pt(prev_pf, pf, add_up)
        return (gap - prev_pf.space_after) * PT_TO_MM

    def _estimate_paragraph_height(
        self, para: ldm.FossParagraph, col_w_mm: float,
        prev: Union[ldm.FossParagraph, ldm.FossTable, None] = None,
    ) -> float:
        from aspose.words_foss.pdf_writer.text import get_dominant_font_name, get_dominant_font_size
        from aspose.words_foss.model.wrap_type import FossWrapType

        pf = para.paragraph_format
        space = self._space_before_mm(para, prev) + pf.space_after * PT_TO_MM
        runs = self._paragraph_renderer.measured_runs(para)
        fs = get_dominant_font_size(runs) or DEFAULT_FONT_SIZE_PT
        line_h = self._paragraph_renderer.line_height_mm(fs, pf, get_dominant_font_name(runs))

        wrap_h = 0.0  # anchored, treated as floating (no inline cost)
        inline_shape_h = 0.0
        for item in with_picture_text(para)._children:
            if not isinstance(item, ldm.FossShape):
                continue
            if item._is_positioned or item.wrap_type == FossWrapType.NONE:
                continue
            if not item.has_image:
                continue
            h_mm = (item.height or 0.0) * PT_TO_MM
            if item.is_inline is False:
                wrap_h = max(wrap_h, h_mm)
            else:
                w_mm = (item.width or 0.0) * PT_TO_MM
                if w_mm > col_w_mm > 0:  # why: drawn scaled to the column width (render_image_shape)
                    h_mm *= col_w_mm / w_mm
                inline_shape_h = max(inline_shape_h, h_mm)

        if not shows_text(runs) and inline_shape_h == 0 and wrap_h == 0:
            # Empty para: one line of its paragraph mark plus its spacing.
            return self._paragraph_renderer.empty_line_height_mm(pf, runs) + space

        # Lines measured as the paginator does, at the current column width
        # (a character count overestimated short lines).
        text_h = self._paragraph_lines(self._measurer(), para)[0] * line_h if shows_text(runs) else 0.0
        # Anchored-wrapped images take their height in the column they land
        # in (wrap band; at a balancing column break they are pre-drawn in
        # the column the paragraph leaves), so count them here.
        return wrap_h + text_h + inline_shape_h + space

    def _estimate_table_height(self, table: ldm.FossTable, col_w_mm: float) -> float:
        if not table.rows:
            return 0.0
        # A floating table (out of the flow, see TableRenderer) counts with
        # its full height: it pushes the text of its column down by that much
        # (see ``_balanced_bottom``).
        # The row heights the table renderer will give it, measured on the
        # scratch FPDF (the document's font state is untouched).
        from aspose.words_foss.pdf_writer.font import reset_font

        m = self._measurer()
        reset_font(m)
        return self._table_renderer.table_height_mm(m, table, col_w_mm)

    # ------------------------------------------------------------------
    # Pagination controls (Word's "Line and Page Breaks" options)
    # ------------------------------------------------------------------

    def _install_flow_top_tracking(self, pdf: FPDF) -> None:
        """Remember where body text starts on each new page (below the header).

        ``_at_flow_top`` uses it so a paragraph that already starts a page is
        never pushed further. The new page also ends an early widow break
        (see ``_apply_pagination_controls``).
        """
        band_header = pdf.header
        writer = self

        def _header_then_mark_top() -> None:
            writer._restore_page_break_trigger(pdf)
            writer._apply_pending_layout(pdf)
            # The section the new page belongs to (SECTIONPAGES counts them: ``_counted_pages``).
            writer._page_sections[pdf.page_no()] = writer._section_index()
            band_header()
            writer._flow_top_y = pdf.get_y()

        self._flow_top_y = pdf.t_margin
        self._saved_page_break_trigger = None
        pdf.header = _header_then_mark_top  # type: ignore[method-assign]

    def _soft_page_break(self, pdf: FPDF, pf: ldm.FossParagraphFormat) -> None:
        """Move the paragraph with format *pf* to the next page (column).

        Like a natural page break, it drops the paragraph's space before at
        the top of the new page (as after a page break ending the previous
        paragraph, see the body loop).
        """
        self.break_flow(pdf)
        self._space_before_dropped_pf = pf

    def _restore_page_break_trigger(self, pdf: FPDF) -> None:
        if self._saved_page_break_trigger is not None:
            pdf.page_break_trigger = self._saved_page_break_trigger
            self._saved_page_break_trigger = None

    def _at_flow_top(self, pdf: FPDF) -> bool:
        """True when nothing of the body is above the cursor on this page
        (or in this column: a next column starts at or above the page's top)."""
        return pdf.get_y() <= self._flow_top_y + _EPS_MM

    def _apply_pagination_controls(
        self, pdf: FPDF, children: list, idx: int
    ) -> bool:
        """Apply Word's pagination options of the body paragraph
        ``children[idx]`` before it is rendered.

        * page break before: the paragraph starts a new page (column);
        * keep with next: the paragraph, with any further keep-with-next
          paragraphs, stays on the page of the first lines of the paragraph
          that follows the chain;
        * keep together: all lines on one page;
        * widow control: never the first line alone at the bottom of a page
          nor the last line alone at the top of the next one.

        Moving means ``break_flow`` (next column or page). Nothing moves when
        the paragraph already starts a page or the block is taller than a
        page. Line counts are estimates (``_paragraph_lines``). Returns True
        when the page break trigger was raised by one line so that a widow
        line takes a second line with it; the caller restores it.
        """
        para = children[idx]
        pf = para.paragraph_format
        if is_pure_page_break(para) or self._at_flow_top(pdf):
            return False
        if pf.page_break_before:
            self.break_flow(pdf)
            return False

        bottom = self._page_height - self._page_margin_bottom
        room = bottom - pdf.get_y()
        page_room = bottom - self._flow_top_y
        needed = 0.0
        j = idx
        while j < len(children):
            child = children[j]
            if isinstance(child, ldm.FossTable):
                # The table's first row must come along (as it would the
                # first lines of a paragraph): its height as rendered.
                if child.rows:
                    needed += self._estimate_table_height(
                        child.model_copy(update={"rows": child.rows[:1]}),
                        self._page_width - self._page_margin_left - self._page_margin_right,
                    )
                break
            cpf = child.paragraph_format
            if j > idx and (cpf.page_break_before or is_pure_page_break(child)):
                break  # the next paragraph starts a new page anyway
            lines, line_h = self._paragraph_lines(pdf, child)
            before = self._space_before_mm(child, children[j - 1] if j else None) \
                + self._inline_images_height(child)
            if cpf.keep_with_next and j + 1 < len(children):
                needed += before + lines * line_h + cpf.space_after * PT_TO_MM
                j += 1
                continue
            if cpf.keep_together:
                keep = lines
            else:
                keep = min(lines, 2) if cpf.widow_control else 1
            needed += before + keep * line_h
            break
        if j == idx and keep <= 1 and not (self._is_empty_line(para) and idx + 1 < len(children)):
            # A lone first line of text moves by itself (fpdf2's page break).
            # The line of an empty paragraph is drawn without one: like any
            # line that does not fit, it moves here to the next column / page
            # (ideal AllStyles2007 p. 8: the empty paragraph between two
            # tables starts the column, the second table below it), unless it
            # is the trailing empty paragraph of the section (avoiding a blank
            # last page, e.g. two_columns.docx).
            return False
        if needed > page_room:
            return False
        if needed > room + _EPS_MM:
            self._soft_page_break(pdf, pf)
            return False

        # Widow: exactly one line would spill over to the next page.
        if (
            j != idx or not pf.widow_control or self._active_col_state is not None
            or any(isinstance(item, ldm.FossShape) for item in with_picture_text(para)._children)
        ):
            return False
        lines, line_h = self._paragraph_lines(pdf, para)
        before = self._space_before_mm(para, children[idx - 1] if idx else None)
        fit = int((room - before + _EPS_MM) // line_h)
        if lines - fit != 1:
            return False
        if fit - 1 < 2:
            # Moving one more line would leave the first line alone.
            self._soft_page_break(pdf, pf)
            return False
        self._saved_page_break_trigger = pdf.page_break_trigger
        pdf.page_break_trigger -= line_h
        return True

    def _skip_wrap_bands_before(self, pdf: FPDF, children: list, idx: int) -> None:
        """Start body paragraph ``children[idx]`` below the wrap bands
        (floating tables, wrapped shapes) its first line would cut into, as
        Word moves such a line below the obstacle - before the paragraph is
        laid out, so its pagination sees the real start (and an empty
        paragraph, which draws no text for ``wrap_bands_scope`` to move, is
        moved too). Its space before is then added below the obstacle: its
        own share of the gap to the previous paragraph, whose space after lies
        beside the obstacle - as for a line ``wrap_bands_scope`` moves (ideal
        PDF TestPrivateFile.docx p. 3: the paragraph below the picture starts
        its space before minus the previous space after below it)."""
        para = children[idx]
        before = max(0.0, self._space_before_mm(para, children[idx - 1] if idx else None))
        line_h = self._paragraph_lines(pdf, para)[1]
        y = pdf.get_y()
        pdf.set_y(y + before)
        self._shape_renderer.skip_wrap_bands(pdf, line_h)
        if pdf.get_y() == y + before:
            pdf.set_y(y)
        else:
            self._paragraph_renderer.move_spacing_mark(pdf, y)

    @staticmethod
    def _inline_images_height(para: ldm.FossParagraph) -> float:
        """Height (mm) of the paragraph's inline images, stacked in the flow."""
        from aspose.words_foss.model.wrap_type import FossWrapType

        return sum(
            (item.height or 0.0) * PT_TO_MM
            for item in with_picture_text(para)._children
            if isinstance(item, ldm.FossShape)
            and item.has_image and item.is_inline is not False
            and not item._is_positioned and item.wrap_type != FossWrapType.NONE
        )

    def _measurer(self) -> FPDF:
        """Scratch FPDF for measuring text widths (the document's font state is untouched)."""
        if self._measure_pdf is None:
            self._measure_pdf = AwFPDF(unit="mm", font_context=self._font_context)
            self._apply_text_inset(self._measure_pdf)
        return self._measure_pdf

    @staticmethod
    def _is_empty_line(para: ldm.FossParagraph) -> bool:
        """Whether *para* is one line of its paragraph mark: no text, no
        list label, no shape (drawn as a plain line feed, see
        ``ParagraphRenderer``)."""
        if para.list_format and para.list_format.is_list_item:
            return False
        if any(isinstance(item, ldm.FossShape) for item in para._children):
            return False
        return not shows_text(visible_runs(para))

    def _paragraph_lines(self, pdf: FPDF, para: ldm.FossParagraph) -> tuple[int, float]:
        """Estimated (number of lines, line height in mm) of a body paragraph.

        Greedy word wrap with the core-font widths the run renderer uses
        (it too moves a word that does not fit to the next line), measured on
        a scratch FPDF so the document's font state is untouched.
        """
        from aspose.words_foss.pdf_writer.font import apply_run_font
        from aspose.words_foss.pdf_writer.text import get_dominant_font_name, get_dominant_font_size

        pf = para.paragraph_format
        runs = self._paragraph_renderer.measured_runs(para)
        fs = get_dominant_font_size(runs) or DEFAULT_FONT_SIZE_PT
        line_h = self._paragraph_renderer.line_height_mm(fs, pf, get_dominant_font_name(runs))
        if not shows_text(runs):
            return 1, self._paragraph_renderer.empty_line_height_mm(pf, runs)
        m = self._measurer()
        indent = max(0.0, pf.left_indent) * PT_TO_MM
        right = (
            self._page_width - self._page_margin_left - self._page_margin_right
            - max(0.0, pf.right_indent) * PT_TO_MM - 2 * pdf.c_margin
        )
        is_list = bool(para.list_format and para.list_format.is_list_item)
        first = indent if is_list else max(0.0, (pf.left_indent + pf.first_line_indent) * PT_TO_MM)
        stops = sorted(
            (t.position * PT_TO_MM, t.alignment)
            for t in (pf.tab_stops.tab_stops if pf.tab_stops is not None else [])
            if not t.is_clear
        )
        default_tab = (self._default_tab_stop or WORD_DEFAULT_TAB_STOP_PT) * PT_TO_MM
        lines, x, aligned_tab = 1, first, False
        # Aligned text breaks as ``RunRenderer._wrap_segments``; fpdf2 breaks a heading and left-aligned text.
        aligned = not pf.is_heading and (paragraph_align(pf) != "L" or bool(pf.bidi))
        line_start, after_space = first, False
        # A page / column break inside the text ends its line (in a header /
        # footer or a text box too: ``story_breaks``); one ending the
        # paragraph adds none.
        for run in drop_trailing_flow_break(runs):
            apply_run_font(m, run.font)
            text = "".join(
                apply_caps(chunk, run.font) for chunk, _ in extract_link_segments(run.text or "")
            )
            for word in re.findall(r"[\n\r\v\f]|\t|[^\s]+ *| +|\s", safe_text(text)):
                if word in "\n\r\v\f":
                    lines, x, aligned_tab = lines + 1, indent, False
                    line_start = indent
                elif word == "\t":
                    stop = next(((p, a) for p, a in stops if p > x + _EPS_MM), None)
                    if stop is None:
                        x = (int(x / default_tab) + 1) * default_tab
                    else:
                        # Text after a right/center/decimal stop ends near
                        # the stop: it does not move the line on.
                        x, aligned_tab = stop[0], stop[1] in (
                            FossTabAlignment.CENTER, FossTabAlignment.RIGHT, FossTabAlignment.DECIMAL,
                        )
                elif not aligned_tab:
                    text = word.rstrip()
                    w = m.get_string_width(text)
                    if x + w > right and (w > right - indent or aligned and has_east_asian(text)):
                        ends = word_line_ends(
                            text, [m.get_string_width(ch) for ch in text], right - x, right - indent,
                            x > line_start + _EPS_MM and (aligned or after_space), aligned,
                        )
                        if ends:
                            lines, x, line_start = lines + len(ends), indent, indent
                            word = word[ends[-1]:]
                    elif x + w > right and x > indent + _EPS_MM:
                        lines, x = lines + 1, indent
                    x += m.get_string_width(word)
                after_space = word[-1:].isspace()
        return lines, line_h

    # ------------------------------------------------------------------
    # Multi-column layout helpers
    # ------------------------------------------------------------------

    @staticmethod
    def _column_layouts_match(
        prev: Optional[ldm.FossSection], curr: ldm.FossSection
    ) -> bool:
        """Return True when two sections share the same column geometry."""
        if prev is None:
            return False
        # Other side margins give other columns.
        for side in ("left_margin", "right_margin"):
            if abs(getattr(prev.page_setup, side) - getattr(curr.page_setup, side)) > _EPS_MM:
                return False
        prev_tc = prev.page_setup.text_columns
        curr_tc = curr.page_setup.text_columns
        if prev_tc is None or curr_tc is None:
            return prev_tc is None and curr_tc is None
        if prev_tc.count != curr_tc.count:
            return False
        if abs(prev_tc.spacing - curr_tc.spacing) > _EPS_MM:
            return False
        if prev_tc.evenly_spaced != curr_tc.evenly_spaced:
            return False
        return True

    @staticmethod
    def _init_column_state(
        section: ldm.FossSection,
        margin_left: float,
        margin_right: float,
        margin_top: float,
    ) -> Optional[_ColumnState]:
        """Build column geometry from a section's ``text_columns``."""
        tc = section.page_setup.text_columns
        if tc is None or tc.count <= 1:
            return None
        usable_w = section.page_setup.page_width * PT_TO_MM - margin_left - margin_right
        if usable_w <= 0:
            usable_w = A4_WIDTH_MM - margin_left - margin_right
        gutter_mm = tc.spacing * PT_TO_MM if tc.spacing > 0 else 10.0
        if tc.columns and not tc.evenly_spaced:
            col_x: list[float] = []
            col_w: list[float] = []
            x = margin_left
            for col in tc.columns:
                w = col.width * PT_TO_MM if col.width > 0 else usable_w / tc.count
                col_x.append(x)
                col_w.append(w)
                x += w + (col.space_after * PT_TO_MM if col.space_after > 0 else gutter_mm)
        else:
            total_gutter = gutter_mm * (tc.count - 1)
            cw = (usable_w - total_gutter) / tc.count
            col_x = [margin_left + i * (cw + gutter_mm) for i in range(tc.count)]
            col_w = [cw] * tc.count
        return _ColumnState(
            ncols=tc.count,
            col_x=col_x,
            col_w=col_w,
            line_between=tc.line_between,
            current=0,
            margin_top=margin_top,
            margin_left=margin_left,
            margin_right=margin_right,
        )

    def _apply_column(self, pdf: FPDF, state: _ColumnState, col_idx: int) -> None:
        """Set margins and cursor so rendering flows into column *col_idx*."""
        state.current = col_idx
        left = state.col_x[col_idx]
        right = self._page_width - left - state.col_w[col_idx]
        pdf.set_left_margin(left)
        pdf.set_right_margin(right)
        self._page_margin_left = left
        self._page_margin_right = right
        pdf.set_x(left)

    def _install_column_hook(
        self,
        pdf: FPDF,
        state: _ColumnState,
        col_y: dict[int, float],
    ) -> None:
        """Override ``accept_page_break`` so fpdf2 flows to the next column
        instead of adding a new page when content overflows."""
        writer = self

        @property  # type: ignore[misc]
        def _col_accept_page_break(self_pdf: FPDF) -> bool:
            # fpdf2 asks only for a line that does not fit above the bottom
            # margin; like a page, a column takes only lines that fit (Word).
            col_y[state.current] = pdf.get_y()
            next_col = state.current + 1
            page_bottom = writer._page_height - writer._page_margin_bottom
            if next_col < state.ncols:
                if state.line_between:
                    mid_x = (
                        state.col_x[state.current]
                        + state.col_w[state.current]
                        + state.col_x[next_col]
                    ) / 2
                    pdf.line(mid_x, state.margin_top, mid_x, page_bottom)
                writer._apply_column(pdf, state, next_col)
                pdf.set_y(col_y.get(next_col, state.margin_top))
                return False  # don't let fpdf2 add a page
            # All columns exhausted — restore full-width margins so the
            # header/footer callbacks render at the correct position.
            writer._restore_full_width(pdf, state.margin_left, state.margin_right)
            return True  # let fpdf2 add the page

        # Subclass the pdf's own class (``AwFPDF``: installed fonts), not FPDF.
        base = pdf.__dict__.setdefault("_column_base_class", type(pdf))
        pdf.__class__ = type(
            "_ColumnPDF", (base,),
            {"accept_page_break": _col_accept_page_break},
        )
        # After fpdf2 adds a page, reset to column 0
        orig_add_page = pdf.add_page.__func__  # type: ignore[attr-defined]

        def _add_page_then_col0(*args, **kwargs):  # type: ignore[no-untyped-def]
            orig_add_page(pdf, *args, **kwargs)
            # Resume points belong to the previous page: on a fresh page
            # every column starts at the top, otherwise overflowing column 0
            # lands at a stale near-bottom Y in column 1 and skips the page.
            col_y.clear()
            writer._apply_column(pdf, state, 0)

        pdf.add_page = _add_page_then_col0  # type: ignore[method-assign]

    @staticmethod
    def _remove_column_hook(pdf: FPDF) -> None:
        """Remove the column accept_page_break override."""
        pdf.__class__ = pdf.__dict__.pop("_column_base_class", type(pdf))
        pdf.__dict__.pop("add_page", None)

    def _restore_full_width(
        self, pdf: FPDF, margin_left: float, margin_right: float
    ) -> None:
        """Restore page-wide margins after a multi-column section."""
        pdf.set_left_margin(margin_left)
        pdf.set_right_margin(margin_right)
        self._page_margin_left = margin_left
        self._page_margin_right = margin_right

    # ------------------------------------------------------------------
    # Tagged-PDF helpers
    # ------------------------------------------------------------------

    @contextmanager
    def _tag(self, pdf: FPDF, struct_type: str, title: Optional[str] = None) -> Iterator[None]:
        """Wrap content in a PDF structure element when tagging is on."""
        if not self.options.export_document_structure:
            yield
            return
        mcid = pdf.struct_builder.next_mcid_for_page(pdf.page)
        kwargs: dict = {"struct_type": struct_type, "mcid": mcid}
        if title:
            kwargs["title"] = title
        pdf._add_marked_content(**kwargs)
        pdf._out(f"/P <</MCID {mcid}>> BDC")
        yield
        pdf._out("EMC")

    # ------------------------------------------------------------------
    # Link helpers
    # ------------------------------------------------------------------

    def _link_target_for(self, pdf: FPDF, url: Optional[str]) -> Union[int, str]:
        """Return the fpdf2 ``link`` value for a Markdown hyperlink target."""
        if not url:
            return ""
        if url.startswith("#"):
            name = url[1:]
            if not name:
                return ""
            # A link to a bookmark the document does not define leads nowhere:
            # Word shows the field error text and exports no link annotation.
            if self._bookmark_names is not None and name not in self._bookmark_names:
                return ""
            link_id = self._anchor_links.get(name)
            if link_id is None:
                link_id = pdf.add_link()
                self._anchor_links[name] = link_id
            return link_id
        return url

    # ------------------------------------------------------------------
    # Backward-compatible instance method aliases
    # ------------------------------------------------------------------

    # ------------------------------------------------------------------
    # Backward-compatible static/class method aliases
    # ------------------------------------------------------------------

    _plain_text = staticmethod(plain_text)
    _cell_text = staticmethod(cell_text)
    _safe_text = staticmethod(safe_text)
    _extract_link_segments = staticmethod(extract_link_segments)
    _apply_caps = staticmethod(apply_caps)
    _is_pure_page_break = staticmethod(is_pure_page_break)
    _is_toc_style = staticmethod(is_toc_style)
    _cell_has_borders = staticmethod(TableRenderer._cell_has_borders)
    _line_height_mm = staticmethod(ParagraphRenderer.line_height_mm)
