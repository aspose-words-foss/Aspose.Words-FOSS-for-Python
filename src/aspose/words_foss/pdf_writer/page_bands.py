"""Page layout of each section, header/footer callback installation and
bookmark registration."""


from typing import Optional, Union

from fpdf import FPDF

from aspose.words_foss import light_document_model as ldm
from aspose.words_foss.pdf_writer._context import PDFWriterContext
from aspose.words_foss.pdf_writer.constants import (
    A4_HEIGHT_MM,
    A4_WIDTH_MM,
    DEFAULT_MARGIN_MM,
    MIN_HEADER_FOOTER_Y_MM,
    PT_TO_MM,
)

# LDM ``FossHeaderFooter.header_footer_type`` values of each story kind (primary, first page, even pages).
_HEADER_TYPES = (ldm.HF_HEADER_PRIMARY, ldm.HF_HEADER_FIRST, ldm.HF_HEADER_EVEN)
_FOOTER_TYPES = (ldm.HF_FOOTER_PRIMARY, ldm.HF_FOOTER_FIRST, ldm.HF_FOOTER_EVEN)


class PageLayout:
    """Page geometry (mm), page numbering and header / footer stories of one
    section: what Word gives every page the section starts (or fills, after a
    continuous break: ``LdmPdfWriter._start_section``).

    ``stories`` maps an ``ldm.HF_*`` type to its story (list of blocks); a
    type the section and the sections before it do not have is absent.
    """

    __slots__ = (
        "width", "height", "margin_top", "margin_bottom", "margin_left", "margin_right",
        "header_distance", "footer_distance", "title_page", "odd_and_even", "stories", "first_page",
        "restart_numbering", "starting_number", "number_style",
    )

    def __init__(self, ps: Optional[ldm.FossPageSetup], stories: Optional[dict] = None) -> None:
        def mm(value: float, default: float) -> float:
            return value * PT_TO_MM if value > 0 else default

        ps = ps or ldm.FossPageSetup()
        self.width = mm(ps.page_width, A4_WIDTH_MM)
        self.height = mm(ps.page_height, A4_HEIGHT_MM)
        self.margin_top = mm(ps.top_margin, DEFAULT_MARGIN_MM)
        self.margin_bottom = mm(ps.bottom_margin, DEFAULT_MARGIN_MM)
        self.margin_left = mm(ps.left_margin, DEFAULT_MARGIN_MM)
        self.margin_right = mm(ps.right_margin, DEFAULT_MARGIN_MM)
        self.header_distance = mm(ps.header_distance, 0.0)
        self.footer_distance = mm(ps.footer_distance, 0.0)
        self.title_page = ps.different_first_page_header_footer
        self.odd_and_even = ps.odd_and_even_pages_header_footer
        self.stories = stories or {}
        self.restart_numbering = ps.restart_page_numbering
        self.starting_number = ps.page_starting_number
        self.number_style = ps.page_number_style
        # Page number (fpdf2) of the section's first page, once it is known.
        self.first_page: Optional[int] = None

    def same_paper(self, other: "PageLayout") -> bool:
        """Same page size and orientation (``width`` / ``height`` are oriented;
        compared up to float rounding, 0.01 mm)."""
        return abs(self.width - other.width) < 0.01 and abs(self.height - other.height) < 0.01

    @property
    def has_header(self) -> bool:
        return any(self.stories.get(t) for t in _HEADER_TYPES)

    @property
    def has_footer(self) -> bool:
        return any(self.stories.get(t) for t in _FOOTER_TYPES)

    def story(self, pdf: FPDF, page_number: int, header: bool) -> list:
        """The header (*header*) or footer story Word draws on the current page, *page_number* being its
        printed number: the first-page story on the section's first page when the section has a different
        first page, else the even-page story on even-numbered pages when odd and even pages differ, else the
        primary one. A first / even story the section does not have (nor a section before it) leaves the band
        blank - Word does not fall back to the primary story there."""
        primary, first, even = _HEADER_TYPES if header else _FOOTER_TYPES
        if self.title_page and pdf.page_no() == self.first_page:
            kind = first
        elif self.odd_and_even and page_number % 2 == 0:
            kind = even
        else:
            kind = primary
        return self.stories.get(kind, [])


def section_layouts(doc: ldm.FossDocument) -> list[PageLayout]:
    """One :class:`PageLayout` per section of *doc* (one default layout
    for a document without sections).

    A section without its own story of some type (primary / first / even
    header or footer) continues the previous section's story of that same
    type (Word's "Link to Previous": the story is then absent from the
    section).
    """
    layouts: list[PageLayout] = []
    stories: dict = {}
    for sec in doc.sections:
        stories = {**stories, **{hf.header_footer_type: list(hf.children) for hf in sec.headers_footers}}
        layouts.append(PageLayout(sec.page_setup, stories))
    return layouts or [PageLayout(None)]


def _hf_content_height(
    writer: PDFWriterContext, children: list[Union[ldm.FossParagraph, ldm.FossTable]]
) -> float:
    """Height in mm that *children* occupy once rendered in a band."""
    usable_w = writer._page_width - writer._page_margin_left - writer._page_margin_right
    return writer._estimate_blocks_height(children, usable_w)


def _render_hf_children(
    pdf: FPDF,
    writer: PDFWriterContext,
    children: list[Union[ldm.FossParagraph, ldm.FossTable]],
    *,
    render_positioned: bool = False,
) -> None:
    """Render an ordered list of paragraphs and tables in a header/footer band."""
    paras_for_shapes: list[ldm.FossParagraph] = []
    for child in children:
        if isinstance(child, ldm.FossParagraph):
            para_start_y = pdf.get_y()
            writer._paragraph_renderer.render_paragraph(pdf, child)
            if render_positioned:
                writer._shape_renderer.render_positioned_shapes_in(
                    pdf, [child], line_y_override=para_start_y
                )
            paras_for_shapes.append(child)
        elif isinstance(child, ldm.FossTable):
            writer._table_renderer.render_table(pdf, child)
    if not render_positioned and paras_for_shapes:
        writer._shape_renderer.render_positioned_shapes_in(pdf, paras_for_shapes)


def install_page_header(pdf: FPDF, writer: PDFWriterContext, layouts: list[PageLayout]) -> None:
    """Install a per-page header callback on *pdf*: the header story of the
    page's section layout (``writer._layout``)."""
    if not any(layout.has_header for layout in layouts):
        return

    def _header_callback() -> None:
        layout = writer._layout
        story = layout.story(pdf, writer.page_number(pdf), header=True)
        if not story:
            return
        if getattr(pdf, "_in_header_render", False):
            return
        pdf._in_header_render = True  # type: ignore[attr-defined]
        prev_auto = pdf.auto_page_break
        prev_bottom = pdf.b_margin
        body_start_y = pdf.t_margin
        try:
            pdf.set_auto_page_break(auto=False, margin=0)
            pdf.set_xy(writer._page_margin_left, max(layout.header_distance, MIN_HEADER_FOOTER_Y_MM))
            _render_hf_children(pdf, writer, story, render_positioned=True)
            final_y = max(pdf.get_y(), body_start_y)
            pdf.set_xy(writer._page_margin_left, final_y)
        finally:
            pdf.set_auto_page_break(auto=prev_auto, margin=prev_bottom)
            pdf._in_header_render = False  # type: ignore[attr-defined]

    pdf.header = _header_callback  # type: ignore[method-assign]


def install_page_footer(pdf: FPDF, writer: PDFWriterContext, layouts: list[PageLayout]) -> None:
    """Install a per-page footer callback on *pdf*: the footer story of the
    page's section layout (``writer._layout``; fpdf2 draws the footer before
    the next page begins, so it is still the ending page's layout)."""
    if not any(layout.has_footer for layout in layouts):
        return

    # Measured height per footer story (sections may share one).
    measured_h_mm: dict[int, float] = {}

    def _content_height(children: list) -> float:
        """Height the footer really takes: rendered once on a dummy page (fpdf ``offset_rendering``).

        The writer's estimate (``_estimate_blocks_height``) cannot know how lines full of spaces break - Word
        does not wrap on trailing spaces - and can lift the band a whole line too high. Falls back to the
        estimate when rendering fails.
        """
        key = id(children)
        if key not in measured_h_mm:
            # Drawn on *pdf* itself, not on the recorder proxy the context yields: the renderers set some state
            # as plain attributes (l_margin for indents, char_vpos for super/subscript) that a proxy would not
            # pass on. offset_rendering's rewind restores the whole pdf state, but only when the block ends
            # normally - so errors are caught inside it. Writer-side state the layout advances is restored too
            # (same approach as ShapeRenderer._text_box_content_height).
            renderer = writer._paragraph_renderer
            shapes = writer._shape_renderer
            saved = (
                dict(writer._list_counters), dict(writer._anchor_links), writer._last_outline_level,
                renderer._spacing_mark, renderer._prev_frame, shapes.first_line_space_mm,
            )
            height: Optional[float] = None
            try:
                with pdf.offset_rendering():
                    try:
                        pdf.set_xy(writer._page_margin_left, MIN_HEADER_FOOTER_Y_MM)
                        start_y = pdf.get_y()
                        _render_hf_children(pdf, writer, children)
                        height = max(pdf.get_y() - start_y, 0.0)
                    except Exception:  # noqa: BLE001 - measuring must never break the page
                        pass
            except Exception:  # noqa: BLE001 - the rewind itself failed: keep the page usable
                height = None
            finally:
                (
                    writer._list_counters, writer._anchor_links, writer._last_outline_level,
                    renderer._spacing_mark, renderer._prev_frame, shapes.first_line_space_mm,
                ) = saved
            measured_h_mm[key] = height if height is not None else _hf_content_height(writer, children)
        return measured_h_mm[key]

    def _footer_callback() -> None:
        layout = writer._layout
        story = layout.story(pdf, writer.page_number(pdf), header=False)
        if not story:
            return
        if getattr(pdf, "_in_footer_render", False):
            return
        pdf._in_footer_render = True  # type: ignore[attr-defined]
        prev_auto = pdf.auto_page_break
        prev_bottom = pdf.b_margin
        try:
            pdf.set_auto_page_break(auto=False, margin=0)
            band_bottom = max(
                writer._page_height - max(layout.footer_distance, MIN_HEADER_FOOTER_Y_MM),
                writer._page_height - writer._page_margin_bottom,
            )
            band_top = max(band_bottom - _content_height(story), MIN_HEADER_FOOTER_Y_MM)
            pdf.set_xy(writer._page_margin_left, band_top)
            _render_hf_children(pdf, writer, story)
        finally:
            pdf.set_auto_page_break(auto=prev_auto, margin=prev_bottom)
            pdf._in_footer_render = False  # type: ignore[attr-defined]

    pdf.footer = _footer_callback  # type: ignore[method-assign]


def register_bookmarks(
    pdf: FPDF,
    para: ldm.FossParagraph,
    anchor_links: dict[str, int],
    x: float = 0,
) -> None:
    """Point every :class:`BookmarkStart` in *para* at the current page and Y
    (the paragraph's top) and at *x*, the paragraph's left edge."""
    for extra in para._children:
        if not isinstance(extra, ldm.FossBookmarkStart) or not extra.name:
            continue
        link_id = anchor_links.get(extra.name)
        if link_id is None:
            link_id = pdf.add_link()
            anchor_links[extra.name] = link_id
        pdf.set_link(link_id, y=pdf.get_y(), x=x, page=pdf.page_no())
