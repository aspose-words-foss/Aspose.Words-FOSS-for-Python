"""Shape and image rendering for the PDF writer."""


from contextlib import contextmanager
from io import BytesIO
from typing import Iterator, Optional

from fpdf import FPDF

from aspose.words_foss import light_document_model as ldm
from aspose.words_foss._visible_runs import is_horizontal_rule_shape
from aspose.words_foss.model.wrap_type import FossWrapType
from aspose.words_foss.model.enums import FossCellVerticalAlignment
from aspose.words_foss.pdf_writer.color import parse_color
from aspose.words_foss.pdf_writer.constants import (
    DEFAULT_FONT_SIZE_PT,
    DEFAULT_LINE_WIDTH_MM,
    DEFAULT_SHAPE_DIM_PT,
    HORIZONTAL_RULE_RGB,
    MIN_LINE_WIDTH_MM,
    POST_IMAGE_SPACING_MM,
    PT_TO_MM,
    TEXTBOX_INNER_PAD_MM,
)
from aspose.words_foss.pdf_writer._context import PDFWriterContext
from aspose.words_foss.pdf_writer.font import natural_line_height_mm
from aspose.words_foss.pdf_writer.linked_pictures import visible_runs
from aspose.words_foss.foss_saving import PdfImageCompression

try:
    from PIL import Image as _PILImage
except ImportError:  # pragma: no cover
    _PILImage = None  # type: ignore[assignment,misc]

# ``RelativeHorizontalPosition`` / ``RelativeVerticalPosition`` values the LDM
# carries (AW enums; OOXML ``wp:positionH`` / ``wp:positionV`` ``relativeFrom``,
# see docx_reader/shapes.py ``_H_REL_FROM`` / ``_V_REL_FROM``).
REL_H_COLUMN = 2
REL_V_PARAGRAPH, REL_V_LINE = 2, 3


def keep_on_page(
    writer: PDFWriterContext, x: float, y: float, w_mm: float, h_mm: float,
) -> tuple[float, float]:
    """Position (mm) of a paragraph- / line-relative object of *w_mm* x
    *h_mm* placed at (*x*, *y*), kept on the page: inside the page edges
    horizontally, above the bottom margin vertically.

    ECMA-376 (20.4.3.5 ``positionV``) only defines the offset; that Word
    pulls such an object back onto the page instead of letting it run off
    (or carrying it to the next page) is observed Word behaviour - a known
    approximation of Word's layout, not a documented rule."""
    x = min(max(x, 0.0), writer._page_width - w_mm)
    page_bottom = writer._page_height - writer._page_margin_bottom
    return x, max(0.0, min(y, page_bottom - h_mm))



def text_box_blocks(shape: ldm.FossShape) -> list:
    """The blocks of a shape's text box story - paragraphs and tables in
    document order - or ``[]`` (LDM ``text_box["paragraphs"]``)."""
    return (shape.text_box or {}).get("paragraphs", []) or []


def _box_style(shape: ldm.FossShape) -> tuple:
    """(fill RGB or None, stroke, outline RGB or None, outline drawn) of a shape."""
    border = shape.stroke
    line_rgb = parse_color(border.color) if border else None
    return parse_color(shape.fill_color), border, line_rgb, bool(line_rgb) and bool(border) and border.line_width > 0


class ShapeRenderer:
    """Renders shapes, images, and positioned elements."""

    def __init__(self, writer: PDFWriterContext) -> None:
        self._writer = writer
        # Areas text must not enter: anchored shapes that wrap text, as
        # (pdf id, page, x0, x1, y0, y1) in mm.  See ``wrap_bands_scope``.
        self._wrap_bands: list[tuple[int, int, float, float, float, float]] = []
        # Space before (mm) the paragraph being written added above its first
        # line (``ParagraphRenderer._apply_space_before``), until that line is drawn.
        self.first_line_space_mm: Optional[float] = None

    # ------------------------------------------------------------------
    # Text wrap around anchored shapes
    # ------------------------------------------------------------------

    def _band_bottom_hit(self, pdf: FPDF, line_h: float) -> Optional[float]:
        """Bottom of the wrap band a line of *line_h* at the cursor would cut
        into on this page (within the text column), or ``None``."""
        y0, y1 = pdf.get_y(), pdf.get_y() + line_h
        x0, x1 = pdf.l_margin, pdf.w - pdf.r_margin
        hit = None
        for pdf_id, page, bx0, bx1, by0, by1 in self._wrap_bands:
            if pdf_id != id(pdf) or page != pdf.page:
                continue
            if y0 < by1 and y1 > by0 and x0 < bx1 and x1 > bx0:
                hit = by1 if hit is None else max(hit, by1)
        return hit

    def skip_wrap_bands(self, pdf: FPDF, line_h: Optional[float] = None) -> None:
        """Move the cursor below any wrap band the next line would overlap.

        Word lays out no text beside a top-and-bottom shape: a line that
        would intersect it restarts below the shape.  Known limitation: a
        side (square / tight / through) wrap is treated the same way, as the
        line breaker can not shorten single lines; Word would put text
        beside the shape.  Only ``y`` moves: the line keeps its indent.
        """
        h = line_h if line_h else (pdf._lasth or pdf.font_size)  # type: ignore[attr-defined]
        for _ in range(len(self._wrap_bands)):  # bands can be stacked
            bottom = self._band_bottom_hit(pdf, h)
            if bottom is None:
                return
            pdf.y = bottom

    @contextmanager
    def wrap_bands_scope(self, pdf: FPDF) -> Iterator[None]:
        """While body text is written, push every text line below the wrap
        bands it would overlap.

        The check runs when a line is drawn (fpdf2 draws every line of
        ``write`` / ``cell`` / ``multi_cell`` through
        ``_render_styled_text_line``), not at the line feed: a paragraph's
        space after that falls beside the shape is absorbed by it, as in
        Word, where the next line simply starts below the shape.
        """
        hook = "_render_styled_text_line"
        if hook in pdf.__dict__:  # already active (nested paragraph)
            yield
            return
        orig = getattr(pdf, hook)

        def _render_line(text_line, h=None, *args, **kwargs):  # type: ignore[no-untyped-def]
            space, self.first_line_space_mm = self.first_line_space_mm, None
            if self._wrap_bands:
                y = pdf.get_y()
                self.skip_wrap_bands(pdf, h)
                if space and pdf.get_y() != y:
                    # Word's first line carries the paragraph's space before:
                    # pushed below a shape, it starts that much below it
                    # (approximation: observed in Word output, not specified).
                    pdf.y += space
                    self.skip_wrap_bands(pdf, h)
            return orig(text_line, h, *args, **kwargs)

        setattr(pdf, hook, _render_line)
        try:
            yield
        finally:
            pdf.__dict__.pop(hook, None)

    def compress_image_bytes(self, image_bytes: bytes) -> bytes:
        """Apply image_compression and jpeg_quality options to raw image bytes."""
        options = self._writer.options
        compression = options.image_compression
        quality = options.jpeg_quality

        if compression == PdfImageCompression.AUTO and quality >= 100:
            return image_bytes

        if _PILImage is None:
            return image_bytes

        try:
            pil_img = _PILImage.open(BytesIO(image_bytes))
        except Exception:
            return image_bytes

        if compression == PdfImageCompression.JPEG or (
            compression == PdfImageCompression.AUTO and quality < 100
        ):
            if pil_img.mode in ("RGBA", "P", "LA"):
                pil_img = pil_img.convert("RGB")
            buf = BytesIO()
            pil_img.save(buf, format="JPEG", quality=max(1, min(quality, 100)))
            return buf.getvalue()

        return image_bytes

    def render_shape(
        self, pdf: FPDF, shape: ldm.FossShape, line: Optional[tuple[float, float]] = None,
    ) -> None:
        """Render an inline Shape: image first (if any), then the text box.

        An inline text box with a size is a box of that size on the
        paragraph's line, its content inside (``_draw_box``): Word places an
        inline object on the line like a character, its bottom on the line's
        baseline. *line*: (the box's left from the left margin, baseline
        below the line top) in mm (``ParagraphRenderer._inline_box_line``;
        default: at the margin, 0).
        The cursor is left so that the line that follows has its baseline at
        the box bottom: a paragraph of just the box is the box plus the
        descent of its mark's line. Otherwise (a picture with text, no size)
        the text box blocks follow in the flow."""
        if is_horizontal_rule_shape(shape):
            self.render_horizontal_rule(pdf, shape)
            return
        if shape.has_image and shape.image_data is not None:
            self.render_image_shape(pdf, shape)

        blocks = text_box_blocks(shape)
        if not blocks:
            return
        if shape.has_image or not shape.width or not shape.height:
            self.render_blocks(pdf, blocks)
            return
        # Inline shapes carry their size in points (only positioned ones in mm).
        w_mm, h_mm = shape.width * PT_TO_MM, shape.height * PT_TO_MM
        if pdf.auto_page_break:  # (body flow) a line that does not fit starts the next page / column
            pdf._perform_page_break_if_need_be(h_mm)
        offset, baseline = line if line is not None else (0.0, 0.0)
        y = pdf.get_y()
        self._draw_box(pdf, shape, self._writer._page_margin_left + offset, y, w_mm, h_mm)
        pdf.set_xy(self._writer._page_margin_left, y + max(0.0, h_mm - baseline))

    def render_blocks(self, pdf: FPDF, blocks: list) -> None:
        """Draw text box blocks (paragraphs and tables) one below the other."""
        w = self._writer
        for block in blocks:
            if isinstance(block, ldm.FossTable):
                w._table_renderer.render_table(pdf, block)
            else:
                w._paragraph_renderer.render_paragraph(pdf, block)

    def render_horizontal_rule(self, pdf: FPDF, shape: ldm.FossShape) -> None:
        """Draw the rule the shape stands for across the content width."""
        w = self._writer
        y = pdf.get_y() + DEFAULT_FONT_SIZE_PT * PT_TO_MM / 2
        pdf.set_line_width((shape.height or 1.5) * PT_TO_MM)
        pdf.set_draw_color(*HORIZONTAL_RULE_RGB)
        pdf.line(w._page_margin_left, y, w._page_width - w._page_margin_right, y)
        pdf.set_y(y)

    def render_image_shape(self, pdf: FPDF, shape: ldm.FossShape) -> None:
        """Embed an image from a Shape into the PDF, scaling to fit page width."""
        img = shape.image_data
        if img is None or not img.image_bytes:
            return

        image_bytes = self.compress_image_bytes(img.image_bytes)

        w = self._writer
        w_pt = shape.width or DEFAULT_SHAPE_DIM_PT
        h_pt = shape.height or DEFAULT_SHAPE_DIM_PT
        w_mm = w_pt * PT_TO_MM
        h_mm = h_pt * PT_TO_MM

        usable_w = w._page_width - w._page_margin_left - w._page_margin_right
        if w_mm > usable_w:
            scale = usable_w / w_mm
            w_mm = usable_w
            h_mm = h_mm * scale

        if shape._page_left_mm > 0:
            pdf.image(BytesIO(image_bytes), x=shape._page_left_mm, w=w_mm, h=h_mm)
        else:
            pdf.image(BytesIO(image_bytes), w=w_mm, h=h_mm)
        pdf.ln(POST_IMAGE_SPACING_MM)

    def render_floating_images(self, pdf: FPDF, para: ldm.FossParagraph) -> None:
        """Draw ``wrapNone`` images at their anchor coordinates."""
        for extra in para._children:
            if not isinstance(extra, ldm.FossShape):
                continue
            if not extra.has_image or extra.image_data is None:
                continue
            if extra._is_positioned or extra.wrap_type != FossWrapType.NONE:
                continue
            img_bytes = extra.image_data.image_bytes
            if not img_bytes:
                continue
            saved_x, saved_y = pdf.get_x(), pdf.get_y()
            w_pt = extra.width or DEFAULT_SHAPE_DIM_PT
            h_pt = extra.height or DEFAULT_SHAPE_DIM_PT
            w_mm = w_pt * PT_TO_MM
            h_mm = h_pt * PT_TO_MM
            img_bytes = self.compress_image_bytes(img_bytes)
            x = extra._page_left_mm if extra._page_left_mm > 0 else pdf.get_x()
            para_offset = extra._page_top_mm - (pdf.t_margin if extra._page_top_mm > pdf.t_margin else 0)
            y = saved_y + max(para_offset, 0)
            pdf.image(BytesIO(img_bytes), x=x, y=y, w=w_mm, h=h_mm)
            pdf.set_xy(saved_x, saved_y)

    def render_anchored_wrapped_shapes(
        self, pdf: FPDF, para: ldm.FossParagraph, paragraph_top_y: Optional[float] = None
    ) -> None:
        """Draw anchored (non-inline) shapes that wrap text around them.

        *paragraph_top_y* (body paragraphs only, rendered inside
        ``wrap_bands_scope``) enables Word's placement relative to the
        anchor paragraph with text flowing around the shape.
        """
        writer = self._writer
        for extra in para._children:
            if not isinstance(extra, ldm.FossShape):
                continue
            if extra._is_positioned:
                continue
            if extra.is_inline is not False or extra.wrap_type == FossWrapType.NONE:
                continue
            if not extra.has_image or extra.image_data is None:
                continue
            if id(extra) in writer._pre_rendered_shapes:
                continue  # balancer drew this one out-of-band
            img_bytes = extra.image_data.image_bytes
            if not img_bytes:
                continue
            saved_x, saved_y = pdf.get_x(), pdf.get_y()
            w_pt = extra.width or DEFAULT_SHAPE_DIM_PT
            h_pt = extra.height or DEFAULT_SHAPE_DIM_PT
            w_mm = w_pt * PT_TO_MM
            h_mm = h_pt * PT_TO_MM

            # positionH/@relativeFrom="column" is relative to the live column's
            # left edge (``left`` is in points, not relative to the cursor).
            if extra.relative_horizontal_position == REL_H_COLUMN:
                x = writer.column_left_mm() + extra.left * PT_TO_MM
            else:
                x = extra._page_left_mm if extra._page_left_mm > 0 else saved_x
            img_bytes = self.compress_image_bytes(img_bytes)
            # positionV relative to the paragraph / line: Word puts the shape
            # ``top`` below the paragraph's top and lets the text flow around
            # it (lines that would cut into it restart below it), so text
            # before the shape stays above it.
            if paragraph_top_y is not None and extra.relative_vertical_position in (
                REL_V_PARAGRAPH, REL_V_LINE,
            ):
                x, y = keep_on_page(writer, x, paragraph_top_y + extra.top * PT_TO_MM, w_mm, h_mm)
                pdf.image(BytesIO(img_bytes), x=x, y=y, w=w_mm, h=h_mm)
                # Top-and-bottom: the band spans the text column it lands in.
                writer.wrap_obstacle(pdf, x, x + w_mm, y, y + h_mm)
                pdf.set_xy(saved_x, saved_y)
                continue
            # Elsewhere (table cells, text boxes, other anchors) the shape
            # takes the room at the paragraph's top.
            x = max(x, writer._page_margin_left)
            y = saved_y
            pdf.image(BytesIO(img_bytes), x=x, y=y, w=w_mm, h=h_mm)
            pdf.set_xy(saved_x, saved_y + h_mm)

    def render_positioned_shapes(self, pdf: FPDF, doc: ldm.FossDocument) -> None:
        """Draw every absolutely-positioned shape on the current (first) page."""
        if not doc.sections:
            return
        body_paragraphs = [
            child
            for section in doc.sections
            for child in section.body.children
            if isinstance(child, ldm.FossParagraph)
        ]
        self.render_positioned_shapes_in(pdf, body_paragraphs)

    def render_positioned_shapes_in(
        self,
        pdf: FPDF,
        paragraphs: list[ldm.FossParagraph],
        *,
        line_y_override: Optional[float] = None,
    ) -> None:
        """Draw positioned shapes carried by *paragraphs* without moving cursor.

        Skips shapes anchored ``relative_vertical_position == Paragraph``
        (= 2): those need the host paragraph's actual Y at render time,
        and are drawn by :meth:`ParagraphRenderer.render_paragraph`
        right after the paragraph body is laid out.
        """
        if not paragraphs:
            return
        saved_x, saved_y = pdf.get_x(), pdf.get_y()
        for para in paragraphs:
            for extra in para._children:
                if not isinstance(extra, ldm.FossShape) or not extra._is_positioned:
                    continue
                if extra.relative_vertical_position == REL_V_PARAGRAPH:
                    continue
                self.render_positioned_shape(pdf, extra, line_y_override=line_y_override)
        pdf.set_xy(saved_x, saved_y)

    def render_positioned_shape(
        self,
        pdf: FPDF,
        shape: ldm.FossShape,
        *,
        line_y_override: Optional[float] = None,
        y_override: Optional[float] = None,
    ) -> None:
        """Draw a positioned shape at its absolute page coordinates.

        When *y_override* is supplied it replaces ``shape._page_top_mm`` — used by
        the paragraph renderer to position shapes whose
        ``relative_vertical_position`` is *Paragraph* (the anchor Y
        depends on where the host paragraph lands at render time).
        """
        x = shape._page_left_mm
        y = shape._page_top_mm if y_override is None else y_override
        w = shape.width or 0.0
        h = shape.height or 0.0

        # Word stores group-relative offsets in EMU; nested ``wpg:wgp``
        # transforms accumulate sub-point rounding (e.g. 9525 EMU ≈ 0.265
        # mm) that leaves a hairline white strip when a cover-page band is
        # supposed to flush against the page edge.  When a fill is nominally
        # page-spanning (within 0.5 mm on the trailing edge) snap BOTH the
        # leading and trailing edges to the page boundary so neither side
        # leaves a strip.
        page_w = self._writer._page_width
        page_h = self._writer._page_height
        edge_eps_mm = 0.5
        if 0.0 < x < edge_eps_mm and x + w >= page_w - edge_eps_mm:
            right = max(x + w, page_w)
            x = 0.0
            w = right
        if 0.0 < y < edge_eps_mm and y + h >= page_h - edge_eps_mm:
            bottom = max(y + h, page_h)
            y = 0.0
            h = bottom

        fill_rgb, border, line_rgb, draw_border = _box_style(shape)

        # Anchored picture
        if shape.has_image and shape.image_data is not None:
            img_bytes = shape.image_data.image_bytes
            if img_bytes and w > 0 and h > 0:
                pdf.image(
                    BytesIO(self.compress_image_bytes(img_bytes)),
                    x=x,
                    y=y,
                    w=w,
                    h=h,
                )
            return

        # Degenerate connector lines
        is_line = draw_border and (w <= 0 or h <= 0) and (w > 0 or h > 0)
        if is_line:
            if line_y_override is not None and h == 0:
                y = line_y_override
            pdf.set_draw_color(*line_rgb)
            pdf.set_line_width(max(border.line_width * PT_TO_MM, MIN_LINE_WIDTH_MM))
            pdf.line(x, y, x + w, y + h)
            pdf.set_draw_color(0, 0, 0)
            pdf.set_line_width(DEFAULT_LINE_WIDTH_MM)
            return

        self._draw_box(pdf, shape, x, y, w, h)

    def _draw_box(self, pdf: FPDF, shape: ldm.FossShape, x: float, y: float, w: float, h: float) -> None:
        """Draw a shape's box at (*x*, *y*), *w* x *h* mm: its fill and
        outline, then its text box blocks inside the insets, anchored at the
        top, centre or bottom of the box."""
        fill_rgb, border, line_rgb, draw_border = _box_style(shape)
        if (fill_rgb or draw_border) and w > 0 and h > 0:
            style = ""
            if fill_rgb:
                pdf.set_fill_color(*fill_rgb)
                style += "F"
            if draw_border:
                pdf.set_draw_color(*line_rgb)
                pdf.set_line_width(max(border.line_width * PT_TO_MM, MIN_LINE_WIDTH_MM))
                style = "D" + style  # "DF" if both, "D" if border only
            pdf.rect(x, y, w, h, style)
            pdf.set_fill_color(255, 255, 255)
            pdf.set_draw_color(0, 0, 0)
            pdf.set_line_width(DEFAULT_LINE_WIDTH_MM)

        # Overlaid text box
        text_box = shape.text_box or {}
        blocks = text_box_blocks(shape)
        if blocks and w > 0:
            writer = self._writer
            saved_margin_left = writer._page_margin_left
            saved_margin_right = writer._page_margin_right
            saved_width = writer._page_width
            saved_margin_top = pdf.t_margin  # restored below; frames/floating tables read t_margin
            # Per-shape body insets from ``wps:bodyPr/@lIns…bIns`` if the
            # reader captured them; otherwise fall back to the uniform
            # constant so older shape data still renders.
            insets = text_box.get("insets_mm")
            if insets and len(insets) == 4:
                pad_l, pad_t, pad_r, pad_b = insets
            else:
                pad_l = pad_t = pad_r = pad_b = TEXTBOX_INNER_PAD_MM
            pdf.set_margins(
                x + pad_l, y + pad_t, max(0.0, writer._page_width - (x + w - pad_r))
            )
            writer._page_margin_left = x + pad_l
            writer._page_margin_right = max(0.0, writer._page_width - (x + w - pad_r))
            prev_auto = pdf.auto_page_break
            prev_bottom = pdf.b_margin
            pdf.set_auto_page_break(auto=False, margin=0)

            inner_h = max(0.0, h - pad_t - pad_b)
            v_offset = 0.0
            if shape.text_box_anchor in (FossCellVerticalAlignment.CENTER, FossCellVerticalAlignment.BOTTOM):
                content_h = self._text_box_content_height(pdf, blocks, x + pad_l, y + pad_t)
                if content_h < inner_h:
                    v_offset = inner_h - content_h
                    if shape.text_box_anchor == FossCellVerticalAlignment.CENTER:
                        v_offset /= 2.0

            pdf.set_xy(x + pad_l, y + pad_t + v_offset)
            # A box narrower than a character: one character a line, clipped by the box, as in Word.
            runs = [run for block in blocks if isinstance(block, ldm.FossParagraph) for run in visible_runs(block)]
            narrow = h > 0 and writer._run_renderer.too_narrow(pdf, runs)
            if narrow:
                with pdf.local_context(), pdf.rect_clip(x, y, w, h):  # why: the clip's end takes back the font set inside
                    self.render_blocks(pdf, blocks)
            else:
                self.render_blocks(pdf, blocks)
            pdf.set_auto_page_break(auto=prev_auto, margin=prev_bottom)
            pdf.set_margins(saved_margin_left, saved_margin_top, saved_margin_right)
            writer._page_margin_left = saved_margin_left
            writer._page_margin_right = saved_margin_right
            writer._page_width = saved_width

    def _text_box_content_height(self, pdf: FPDF, blocks: list, x: float, y: float) -> float:
        """Height (mm) the text box blocks really take, for centre / bottom
        anchoring: laid out once at (*x*, *y*) and rolled back (fpdf
        ``offset_rendering``, as the footer band is measured), so the line
        boxes, paragraph spacing and empty paragraphs are those of the real
        rendering.  The paragraphs are drawn on *pdf* itself - the rewind
        restores its whole state - since some renderer state is set as plain
        attributes (margins, sub/superscript) that a recorder proxy would
        not pass on.  Writer-side state the layout advances (list numbers,
        bookmark links, spacing between paragraphs) is restored too.  Falls
        back to the estimate when the layout fails."""
        writer = self._writer
        renderer = writer._paragraph_renderer
        saved = (
            dict(writer._list_counters), dict(writer._anchor_links), writer._last_outline_level,
            renderer._spacing_mark, renderer._prev_frame, self.first_line_space_mm,
        )
        height: Optional[float] = None
        try:
            # fpdf2 rolls back only when the block ends normally: catch inside.
            with pdf.offset_rendering():
                try:
                    pdf.set_xy(x, y)
                    self.render_blocks(pdf, blocks)
                    height = max(pdf.get_y() - y, 0.0)
                except Exception:  # noqa: BLE001 - measuring must never break the page
                    pass
            if height is None:
                width = writer._page_width - writer._page_margin_left - writer._page_margin_right
                height = self.estimate_text_box_height(blocks, width)
            return height
        finally:
            (
                writer._list_counters, writer._anchor_links, writer._last_outline_level,
                renderer._spacing_mark, renderer._prev_frame, self.first_line_space_mm,
            ) = saved

    def estimate_text_box_height(self, blocks: list, width: float) -> float:
        """Approximate the laid-out height (mm) of text box blocks *width* mm wide."""
        total = 0.0
        for p in blocks:
            if isinstance(p, ldm.FossTable):
                total += self._writer._estimate_child_height(p, width)
                continue
            size_pt = DEFAULT_FONT_SIZE_PT
            font_name = ""
            for run in p.runs:
                if run.font.size > 0:
                    size_pt = run.font.size
                    font_name = run.font.name
                    break
            line_h_mm = natural_line_height_mm(size_pt, font_name)
            text = "".join(run.text or "" for run in p.runs)
            lines = max(1, text.count("\n") + 1)
            total += lines * line_h_mm
        return total
