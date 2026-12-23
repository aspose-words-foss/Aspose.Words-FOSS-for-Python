"""Visible-run filter: drop instruction runs inside a field's code section.

Also the shared reading of HYPERLINK fields: :func:`visible_runs` tags every result run of a HYPERLINK field with
the field's target (``FossRun._hyperlink``), so writers that see only visible runs (PDF) can still make the result
a link, the same way the Markdown writer folds the field into ``[result](target)``.

A PAGE field shows the number of the page it is drawn on, not the result stored in the file (the number Word had
when it saved, the same on every page of a footer); so do NUMPAGES (the document's number of pages) and SECTIONPAGES
(the number of pages of the section): :func:`visible_runs` keeps only the first result run of such a field and tags
it with the field's name and number format (``FossRun._page_field``), so the PDF writer draws the live number in its
place (also for a field saved without a result: an empty result run, see :func:`shows_text`). Writers without pages
(Markdown) write the tagged run's text: the stored result.
"""

import re

from aspose.words_foss import light_document_model as ldm

HYPERLINK_FIELD_NAME = "HYPERLINK"
FIELD_SWITCH_LOCATION = "l"
FIELD_SWITCH_SCREEN_TIP = "o"
FIELD_ARGUMENT_RE = re.compile(r'\\+([a-zA-Z])|"([^"]*)"|(\S+)')
PAGE_FIELD_NAME = "PAGE"
NUMPAGES_FIELD_NAME = "NUMPAGES"
SECTIONPAGES_FIELD_NAME = "SECTIONPAGES"
# Fields whose result is a page number or a page count (ECMA-376 Part 1, 17.16.5: PAGE, NUMPAGES, SECTIONPAGES);
# all three are formatted by the general formatting switch ``\* <format>``.
PAGE_NUMBER_FIELD_NAMES = (PAGE_FIELD_NAME, NUMPAGES_FIELD_NAME, SECTIONPAGES_FIELD_NAME)
# General formatting switch ``\* <format>`` (ECMA-376 Part 1, 17.16.4.3); MERGEFORMAT / CHARFORMAT keep the
# result's formatting and are not number formats.
FIELD_FORMAT_SWITCH_RE = re.compile(r'\\\*\s*"?(\w+)')
NON_NUMBER_FORMATS = {"MERGEFORMAT", "CHARFORMAT"}

# ShapeType.RECTANGLE — Shape.CreateHorizontalRule builds a filled inline
# rectangle, and nothing else in the pipeline assigns this shape type.
HORIZONTAL_RULE_SHAPE_TYPE = 1


def is_horizontal_rule_shape(shape: ldm.FossShape) -> bool:
    """Whether *shape* is the rectangle a horizontal rule is drawn with."""
    return (
        shape.shape_type == HORIZONTAL_RULE_SHAPE_TYPE
        and not shape.has_image
        and shape.text_box is None
    )


def hyperlink_target(code_runs: list[ldm.FossRun]) -> tuple[str, str]:
    """The address and screen tip of a HYPERLINK field code.

    ``FieldCodeHyperlink``: the address is the first bare argument, ``\\l``
    names a location within it (``address#location``, or ``#location`` for a
    bookmark in this document) and ``\\o`` the screen tip.  Both come back
    empty for any other field.
    """
    code = "".join(run.text or "" for run in code_runs).strip()
    if not code.upper().startswith(HYPERLINK_FIELD_NAME):
        return "", ""
    address = sub_address = title = ""
    pending = ""
    for switch, quoted, bare in FIELD_ARGUMENT_RE.findall(code[len(HYPERLINK_FIELD_NAME):]):
        if switch:
            pending = switch
            continue
        value = (quoted or bare).replace("\\\\", "\\")
        if pending == FIELD_SWITCH_LOCATION:
            sub_address = value
        elif pending == FIELD_SWITCH_SCREEN_TIP:
            title = value
        elif not address:
            address = value
        pending = ""
    if sub_address:
        address = f"{address}#{sub_address}"
    return address, title


def page_number_field(code_runs: list[ldm.FossRun]) -> tuple[str, str] | None:
    """Name and number format of a PAGE / NUMPAGES / SECTIONPAGES field code (``FieldCodePage``:
    ``PAGE [\\* format]``, the same for the other two).

    The format is ``""`` for the default (Arabic), the ``\\*`` switch's format name (``roman``, ``ALPHABETIC``, ...)
    otherwise; ``None`` for any other field.
    """
    code = "".join(run.text or "" for run in code_runs).split(None, 1)
    if not code or code[0].upper() not in PAGE_NUMBER_FIELD_NAMES:
        return None
    switches = code[1] if len(code) > 1 else ""
    number_format = next(
        (f for f in FIELD_FORMAT_SWITCH_RE.findall(switches) if f.upper() not in NON_NUMBER_FORMATS), ""
    )
    return code[0].upper(), number_format


def shows_text(runs: list[ldm.FossRun]) -> bool:
    """Whether the runs (of :func:`visible_runs`) show any text on a page: a run with non-blank text, or the result
    of a PAGE / NUMPAGES / SECTIONPAGES field, which shows its number also when the file stores no result."""
    return any((run.text or "").strip() or getattr(run, "_page_field", None) is not None for run in runs)


def visible_runs(para: ldm.FossParagraph) -> list[ldm.FossRun]:
    """Return *para*'s runs minus the ones inside a field's code section.

    Result runs of a HYPERLINK field get ``_hyperlink`` set to the field's
    address (the innermost HYPERLINK wins); all other runs get ``None``.
    Of a PAGE / NUMPAGES / SECTIONPAGES field's result only the first run with
    text (an empty run if the result has no text) is kept, with ``_page_field``
    set to the field's name and number format (``page_number_field``); all other
    runs get ``None``.
    """
    # one entry per open field:
    # [code runs, in code section?, link of the result, (page number field, format), index in *out* of the run
    #  taken for its result or None]
    stack: list[list] = []
    out: list[ldm.FossRun] = []
    for child in para._children:
        if isinstance(child, ldm.FossFieldStart):
            stack.append([[], True, None, None, None])
        elif isinstance(child, ldm.FossFieldSeparator):
            if stack and stack[-1][1]:
                stack[-1][1] = False
                stack[-1][2] = hyperlink_target(stack[-1][0])[0] or None
                stack[-1][3] = page_number_field(stack[-1][0])
        elif isinstance(child, ldm.FossFieldEnd):
            if stack:
                stack.pop()
        elif isinstance(child, ldm.FossRun):
            if stack and stack[-1][1]:
                stack[-1][0].append(child)
            elif not any(entry[1] for entry in stack):
                page = next((e for e in reversed(stack) if e[3] is not None), None)
                child._hyperlink = next((e[2] for e in reversed(stack) if e[2]), None)
                child._page_field = page[3] if page is not None else None
                if page is None:
                    out.append(child)
                # The live number replaces the whole stored result: it takes the place and the formatting of the
                # first result run with text, or of an empty result run (a field saved without a result: Word
                # still shows the number) when the result has no text.
                elif page[4] is None:
                    page[4] = len(out)
                    out.append(child)
                elif child.text and not out[page[4]].text:
                    out[page[4]] = child
    return out


def cell_blocks(cell: ldm.FossCell) -> list:
    """The paragraphs and nested tables of a table *cell* in document order."""
    return [c for c in cell.children if isinstance(c, (ldm.FossParagraph, ldm.FossTable))]
