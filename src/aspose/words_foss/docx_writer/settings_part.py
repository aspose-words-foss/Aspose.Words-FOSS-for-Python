"""Generates ``word/settings.xml``.

Always emitted: the Aspose blank baseline carries a ``<w:compat>``
block that Word2010+ expects on every package.  LDM-tracked values
(currently :attr:`Document.default_tab_stop`) are added when they
differ from Word's compiled-in default.
"""


from aspose.words_foss import light_document_model as ldm
from aspose.words_foss.docx_writer.blank_template import settings_compat_flags
from aspose.words_foss.docx_writer.constants import W_URI, pt_to_twips
from aspose.words_foss.docx_writer.xml_utils import XML_DECL, el


_DEFAULT_TAB_STOP_PT = 36.0

# Flags of the blank template that the LDM does not carry and that change the table layout: a document has
# them only when its own settings say so, so they are not written as defaults.
_NOT_DEFAULT_COMPAT = frozenset({"w:useWord2002TableStyleRules", "w:growAutofit"})


def _compat(options: ldm.FossCompatibilityOptions) -> str:
    """``<w:compat>``: the document's own value for the options the LDM has, the blank template's for the rest."""
    flags = [name for name in settings_compat_flags() if name not in _NOT_DEFAULT_COMPAT]
    if not options.split_pg_break_and_para_mark:
        flags = [name for name in flags if name != "w:splitPgBreakAndParaMark"]
    if options.do_not_use_html_paragraph_auto_spacing:
        # CT_Compat order: before every flag of the template.
        flags.insert(0, "w:doNotUseHTMLParagraphAutoSpacing")
    return el("w:compat", None, [el(name) for name in flags])


def needs_settings(doc: ldm.FossDocument) -> bool:
    """Always True — the compat block belongs in every package."""
    return True


def render_settings_xml(doc: ldm.FossDocument) -> str:
    """Build ``word/settings.xml`` payload."""
    children: list[str] = []
    if abs(doc.default_tab_stop - _DEFAULT_TAB_STOP_PT) > 0.01:
        children.append(
            el("w:defaultTabStop", {"w:val": pt_to_twips(doc.default_tab_stop)})
        )
    # Odd / even page headers are a document setting in OOXML; the LDM has the flag on every section.
    # CT_Settings order: defaultTabStop ... evenAndOddHeaders ... compat.
    if any(sec.page_setup.odd_and_even_pages_header_footer for sec in doc.sections):
        children.append(el("w:evenAndOddHeaders"))
    children.append(_compat(doc.compatibility_options))
    root = el("w:settings", {"xmlns:w": W_URI}, children)
    return XML_DECL + root
