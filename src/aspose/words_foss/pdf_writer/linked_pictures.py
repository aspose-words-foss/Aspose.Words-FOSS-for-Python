"""A picture stored only as an address (no bytes): the PDF shows its alternative text, else the address."""
from aspose.words_foss import _visible_runs
from aspose.words_foss import light_document_model as ldm
from aspose.words_foss.model.enums.font import FossUnderline
from aspose.words_foss.pdf_writer.constants import HYPERLINK_TEXT_RGB

_WEB_SCHEMES = ("http://", "https://")
_LINK_COLOR = "#{:02X}{:02X}{:02X}".format(*HYPERLINK_TEXT_RGB)


def _is_address_only(item) -> bool:
    """A picture with an address and no bytes (not the picture of a text box, whose text is drawn)."""
    if type(item) is not ldm.FossShape or not item.has_image or item.text_box:
        return False
    img = item.image_data
    return img is not None and not img.image_bytes and bool(img.source_full_name)


def _near_font(para: ldm.FossParagraph, runs: list[ldm.FossRun], i: int, own: dict[int, str]) -> ldm.FossFont:
    """Font of the text nearest before run *i*, else after it, else of the paragraph mark."""
    for run in runs[:i][::-1] + runs[i + 1:]:
        if run.text and id(run) not in own and not run._hyperlink:
            return run.font
    return para.paragraph_format.paragraph_break_font or ldm.FossFont()  # why: an empty font takes the style's


def _web_link(run: ldm.FossRun, address: str) -> list:
    """*run* as the result of a HYPERLINK field to *address*."""
    code = 'HYPERLINK "' + address.replace("\\", "\\\\").replace('"', "%22") + '"'
    return [ldm.FossFieldStart(), ldm.FossRun(text=code), ldm.FossFieldSeparator(), run,
            ldm.FossFieldEnd(has_separator=True)]


def with_picture_text(para: ldm.FossParagraph) -> ldm.FossParagraph:
    """*para*, or its copy with text runs in place of linked pictures."""
    if not any(_is_address_only(item) for item in para._children):
        return para
    out = para.model_copy()
    out._children = []
    own: dict[int, str] = {}  # id of a picture's run -> address
    for item in para._children:
        if _is_address_only(item):
            address = item.image_data.source_full_name
            item = ldm.FossRun(text=" ".join((item.alternative_text or address).split()))
            own[id(item)] = address
        out._children.append(item)
    runs = _visible_runs.visible_runs(out)  # why: tells which pictures are inside a hyperlink: they lead where it does
    children = {}
    for i, run in enumerate(runs):
        address = own.get(id(run))
        if address is None:
            continue
        run.font = _near_font(para, runs, i, own)
        is_web = not run._hyperlink and address.lower().startswith(_WEB_SCHEMES)
        if is_web or run._hyperlink:
            run.font = run.font.model_copy(update={"color": _LINK_COLOR, "underline": FossUnderline.SINGLE})
        if is_web:
            children[id(run)] = _web_link(run, address)
    out._children = [c for item in out._children for c in children.get(id(item), (item,))]
    return out


def visible_runs(para: ldm.FossParagraph) -> list[ldm.FossRun]:
    """``_visible_runs.visible_runs`` with the text of linked pictures."""
    return _visible_runs.visible_runs(with_picture_text(para))
