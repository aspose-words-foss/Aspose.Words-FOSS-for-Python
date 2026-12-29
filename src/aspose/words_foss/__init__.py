"""Aspose.Words FOSS for Python: the API of Aspose.Words for Python via .NET under the name ``aspose.words_foss``."""
__version__ = "26.12.0"  # why: a frozen application has no package metadata; integrate_port checks it against pyproject.toml

try:
    import skia as _skia  # noqa: F401
except ImportError as _e:  # why: say what to install instead of failing on the first Document(...)
    if isinstance(_e, ModuleNotFoundError) and _e.name == "skia":
        _hint = "the skia-python package is not installed: pip install skia-python"
    else:
        _hint = ("on Linux skia-python needs the system libraries libEGL.so.1 and libGL.so.1 (no GPU or display "
                 "needed): apt-get install libegl1 libgl1 (Debian/Ubuntu) or dnf install libglvnd-egl libglvnd-glx "
                 "(Fedora/RHEL)")
    raise ImportError(f"aspose.words_foss cannot load skia-python ({_e}); {_hint}") from _e

from aspose.words_foss.model.bookmarks.bookmarkend import BookmarkEnd
from aspose.words_foss.model.bookmarks.bookmarkstart import BookmarkStart
from aspose.words_foss.model.borders.border import Border
from aspose.words_foss.model.borders.linestyle import LineStyle
from aspose.words_foss.model.borders.shading import Shading
from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.document.loadformat import LoadFormat
from aspose.words_foss.model.document.saveformat import SaveFormat
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.numbering.numberstyle import NumberStyle
from aspose.words_foss.model.sections.body import Body
from aspose.words_foss.model.sections.headerfooter import HeaderFooter
from aspose.words_foss.model.sections.orientation import Orientation
from aspose.words_foss.model.sections.pagesetup import PageSetup
from aspose.words_foss.model.sections.section import Section
from aspose.words_foss.model.sections.sectionstart import SectionStart
from aspose.words_foss.model.sections.textcolumn import TextColumn
from aspose.words_foss.model.styles.style import Style
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from aspose.words_foss.model.styles.styletype import StyleType
from aspose.words_foss.model.text.font import Font
from aspose.words_foss.model.text.frameformat import FrameFormat
from aspose.words_foss.model.text.heightrule import HeightRule
from aspose.words_foss.model.text.linespacingrule import LineSpacingRule
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.text.paragraphalignment import ParagraphAlignment
from aspose.words_foss.model.text.paragraphformat import ParagraphFormat
from aspose.words_foss.model.text.run import Run
from aspose.words_foss.model.text.tabalignment import TabAlignment
from aspose.words_foss.model.text.tableader import TabLeader
from aspose.words_foss.model.text.tabstop import TabStop
from aspose.words_foss.model.text.tabstopcollection import TabStopCollection
from aspose.words_foss.model.text.underline import Underline
from aspose.words_foss import drawing, fields, lists, loading, saving, tables

__all__ = [
    "Body", "BookmarkEnd", "BookmarkStart", "Border", "Document", "Font", "FrameFormat", "HeaderFooter", "HeightRule",
    "LineSpacingRule", "LineStyle", "LoadFormat", "NodeType", "NumberStyle", "Orientation", "PageSetup", "Paragraph",
    "ParagraphAlignment", "ParagraphFormat", "Run", "SaveFormat", "Section", "SectionStart", "Shading", "Style",
    "StyleIdentifier", "StyleType", "TabAlignment", "TabLeader", "TabStop", "TabStopCollection", "TextColumn",
    "Underline", "drawing", "fields", "lists", "loading", "saving", "tables",
]


def __dir__():  # why: dir(aw) lists the public API only
    return __all__
