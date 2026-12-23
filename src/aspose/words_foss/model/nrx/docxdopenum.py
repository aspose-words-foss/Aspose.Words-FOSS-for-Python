from __future__ import annotations
from aspose.foundation.collections.bidirectionalmaps.stringtointbidirectionalmap import StringToIntBidirectionalMap
from aspose.words_foss.model.settings.stylepanesortmethod import StylePaneSortMethod
from aspose.words_foss.model.settings.webtarget import WebTarget
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.settings.autoformatdocumenttype import AutoFormatDocumentType
    from aspose.words_foss.model.revisions.displacedbytype import DisplacedByType
    from dotnet.exceptions import IndexOutOfRangeException
    from aspose.words_foss.model.editableranges.editortype import EditorType
    from aspose.words_foss.model.settings.justificationmode import JustificationMode
    from aspose.words_foss.model.math.mathbreakonbinary import MathBreakOnBinary
    from aspose.words_foss.model.math.mathbreakonbinarysubtraction import MathBreakOnBinarySubtraction
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.model.settings.proofstate import ProofState
    from aspose.words_foss.model.document.protectiontype import ProtectionType
    from aspose.words_foss.model.styles.styleconvertutil import int_to_style_pane_sort_method
    from aspose.words_foss.model.settings.viewtype import ViewType
    from aspose.words_foss.model.settings.zoomtype import ZoomType
else:
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    AutoFormatDocumentType = _lazy_import(globals(), 'AutoFormatDocumentType', 'aspose.words_foss.model.settings.autoformatdocumenttype', 'AutoFormatDocumentType')
    DisplacedByType = _lazy_import(globals(), 'DisplacedByType', 'aspose.words_foss.model.revisions.displacedbytype', 'DisplacedByType')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')
    EditorType = _lazy_import(globals(), 'EditorType', 'aspose.words_foss.model.editableranges.editortype', 'EditorType')
    JustificationMode = _lazy_import(globals(), 'JustificationMode', 'aspose.words_foss.model.settings.justificationmode', 'JustificationMode')
    MathBreakOnBinary = _lazy_import(globals(), 'MathBreakOnBinary', 'aspose.words_foss.model.math.mathbreakonbinary', 'MathBreakOnBinary')
    MathBreakOnBinarySubtraction = _lazy_import(globals(), 'MathBreakOnBinarySubtraction', 'aspose.words_foss.model.math.mathbreakonbinarysubtraction', 'MathBreakOnBinarySubtraction')
    ProofState = _lazy_import(globals(), 'ProofState', 'aspose.words_foss.model.settings.proofstate', 'ProofState')
    ProtectionType = _lazy_import(globals(), 'ProtectionType', 'aspose.words_foss.model.document.protectiontype', 'ProtectionType')
    int_to_style_pane_sort_method = _lazy_import(globals(), 'int_to_style_pane_sort_method', 'aspose.words_foss.model.styles.styleconvertutil', 'int_to_style_pane_sort_method')
    ViewType = _lazy_import(globals(), 'ViewType', 'aspose.words_foss.model.settings.viewtype', 'ViewType')
    ZoomType = _lazy_import(globals(), 'ZoomType', 'aspose.words_foss.model.settings.zoomtype', 'ZoomType')

__protection_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__kinsoku_justification_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__zoom_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__auto_format_document_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__web_target_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__style_pane_sort_method_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__math_break_on_binary_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__math_break_on_binary_subtraction_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__editor_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__displaced_by_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()


def _static_init() -> None:
    __zoom_type_map.add_entry("none", int(ZoomType.None_))
    __zoom_type_map.add_entry("fullPage", int(ZoomType.FullPage))
    __zoom_type_map.add_entry("bestFit", int(ZoomType.PageWidth))
    __zoom_type_map.add_entry("textFit", int(ZoomType.TextFit))

    __auto_format_document_type_map.add_entry("letter", int(AutoFormatDocumentType.Letter))
    __auto_format_document_type_map.add_entry("eMail", int(AutoFormatDocumentType.Email))

    __kinsoku_justification_map.add_entry("compressPunctuation", int(JustificationMode.Compress))
    __kinsoku_justification_map.add_entry("compressPunctuationAndJapaneseKana", int(JustificationMode.CompressKana))
    __kinsoku_justification_map.add_entry("doNotCompress", int(JustificationMode.Expand))

    __protection_type_map.add_entry("trackedChanges", int(ProtectionType.AllowOnlyRevisions))
    __protection_type_map.add_entry("comments", int(ProtectionType.AllowOnlyComments))
    __protection_type_map.add_entry("forms", int(ProtectionType.AllowOnlyFormFields))
    __protection_type_map.add_entry("readOnly", int(ProtectionType.ReadOnly))
    __protection_type_map.add_entry("none", int(ProtectionType.NoProtection))

    __web_target_map.add_entry("W3C XHTML+CSS1", int(WebTarget.XhtmlPlusCss1))
    __web_target_map.add_entry("W3C HTML4+CSS1", int(WebTarget.Html4PlusCss1))
    __web_target_map.add_entry("W3C XHTML+CSS2", int(WebTarget.XhtmlPlusCss2))
    __web_target_map.add_entry("W3C HTML4+CSS2", int(WebTarget.Html4PlusCss2))

    __style_pane_sort_method_map.add_entry("basedOn", int(StylePaneSortMethod.BasedOn))
    __style_pane_sort_method_map.add_entry("font", int(StylePaneSortMethod.Font))
    __style_pane_sort_method_map.add_entry("name", int(StylePaneSortMethod.Name))
    __style_pane_sort_method_map.add_entry("priority", int(StylePaneSortMethod.Priority))
    __style_pane_sort_method_map.add_entry("type", int(StylePaneSortMethod.StyleType))
    __style_pane_sort_method_map.add_entry("default", int(StylePaneSortMethod.Default))

    __math_break_on_binary_map.add_entry("after", int(MathBreakOnBinary.After))
    __math_break_on_binary_map.add_entry("before", int(MathBreakOnBinary.Before))
    __math_break_on_binary_map.add_entry("repeat", int(MathBreakOnBinary.Repeat))

    __math_break_on_binary_subtraction_map.add_entry("+-", int(MathBreakOnBinarySubtraction.PlusMinus))
    __math_break_on_binary_subtraction_map.add_entry("-+", int(MathBreakOnBinarySubtraction.MinusPlus))
    __math_break_on_binary_subtraction_map.add_entry("--", int(MathBreakOnBinarySubtraction.MinusMinus))

    __editor_type_map.add_entry("", int(EditorType.Unspecified))
    __editor_type_map.add_entry("administrators", int(EditorType.Administrators))
    __editor_type_map.add_entry("contributors", int(EditorType.Contributors))
    __editor_type_map.add_entry("current", int(EditorType.Current))
    __editor_type_map.add_entry("editors", int(EditorType.Editors))
    __editor_type_map.add_entry("everyone", int(EditorType.Everyone))
    __editor_type_map.add_entry("none", int(EditorType.None_))
    __editor_type_map.add_entry("owners", int(EditorType.Owners))

    __displaced_by_type_map.add_entry("next", int(DisplacedByType.Next))
    __displaced_by_type_map.add_entry("prev", int(DisplacedByType.Prev))
    __displaced_by_type_map.add_entry("", int(DisplacedByType.Unspecified))


def auto_format_document_type_to_docx(value: AutoFormatDocumentType) -> str:
    return __auto_format_document_type_map.get_value(int(value), "")


def displaced_by_type_to_docx(value: DisplacedByType) -> str:
    return __displaced_by_type_map.get_value(int(value), "")


def docx_to_auto_format_document_type(value: str) -> AutoFormatDocumentType:
    return AutoFormatDocumentType(
        __auto_format_document_type_map.get_value(value, int(AutoFormatDocumentType.Normal)))


def docx_to_displaced_by_type(value: str) -> DisplacedByType:
    return DisplacedByType(
        __displaced_by_type_map.get_value(value, int(DisplacedByType.Unspecified)))


def docx_to_editor_type(value: str) -> EditorType:
    # Fixed typo in default value: empty string -> EditorType.Unspecified.
    return EditorType(__editor_type_map.get_value(value, int(EditorType.Unspecified)))


def docx_to_kinsoku_justification(value: str) -> JustificationMode:
    return JustificationMode(
        __kinsoku_justification_map.get_value(value, int(JustificationMode.Expand)))


def docx_to_math_break_on_binary(value: str) -> MathBreakOnBinary:
    return MathBreakOnBinary(
        __math_break_on_binary_map.get_value(value, int(MathBreakOnBinary.Default)))


def docx_to_math_break_on_binary_subtraction(value: str) -> MathBreakOnBinarySubtraction:
    return MathBreakOnBinarySubtraction(
        __math_break_on_binary_subtraction_map.get_value(value, int(MathBreakOnBinarySubtraction.Default)))


def docx_to_proof_state(value: str) -> ProofState:
    if value == "clean":
        return ProofState.Clean
    return ProofState.None_


def docx_to_protection_type(value: str) -> ProtectionType:
    return ProtectionType(
        __protection_type_map.get_value(value, int(ProtectionType.NoProtection)))


def docx_to_style_pane_sort_method(value: str, ci: OoxmlComplianceInfo) -> StylePaneSortMethod:
    if len(value) == 0:
        raise IndexOutOfRangeException()
    first = value[0]
    if ord(first) <= 0xFFFF and first.isdecimal():
        # older pre ISO29500 way.
        return int_to_style_pane_sort_method(formatterpal.xml_to_int(value))
    # new ISO29500 and up.
    ci.mark_as_iso_transitional()
    return StylePaneSortMethod(
        __style_pane_sort_method_map.get_value(value, int(StylePaneSortMethod.Default)))


def docx_to_view_type(value: str) -> ViewType:
    if value == "normal":
        return ViewType.Normal
    elif value == "print":
        return ViewType.PageLayout
    elif value == "outline":
        return ViewType.Outline
    elif value == "masterPages":
        return ViewType.Outline
    elif value == "web":
        return ViewType.Web
    else:
        return ViewType.PageLayout


def docx_to_web_target(value: str) -> WebTarget:
    return WebTarget(__web_target_map.get_value(value, int(WebTarget.None_)))


def docx_to_zoom_type(value: str) -> ZoomType:
    return ZoomType(__zoom_type_map.get_value(value, int(ZoomType.None_)))


def editor_type_to_docx(value: EditorType) -> str:
    return __editor_type_map.get_value(int(value), "")


def kinsoku_justification_to_docx(value: JustificationMode) -> str:
    return __kinsoku_justification_map.get_value(int(value), "DontCompress")


def math_break_on_binary_subtraction_to_docx(value: MathBreakOnBinarySubtraction) -> str:
    return __math_break_on_binary_subtraction_map.get_value(int(value), "")


def math_break_on_bynary_to_docx(value: MathBreakOnBinary) -> str:
    return __math_break_on_binary_map.get_value(int(value), "")


def proof_state_to_docx(value: ProofState) -> str:
    if value == ProofState.Clean:
        return "clean"
    return ""


def protection_type_to_docx(value: ProtectionType) -> str:
    return __protection_type_map.get_value(int(value), "none")


def style_pane_sort_method_to_docx(value: StylePaneSortMethod) -> str:
    return __style_pane_sort_method_map.get_value(int(value), "default")


def view_type_to_docx(value: ViewType) -> str:
    # ViewType.Reading setting seems to be ignored by MS Word now.
    if value == ViewType.Normal:
        return "normal"
    if value == ViewType.Outline:
        return "masterPages"
    if value == ViewType.Web:
        return "web"
    return ""


def web_target_to_docx(value: WebTarget) -> str:
    return __web_target_map.get_value(int(value), "")


def zoom_type_to_docx(value: ZoomType) -> str:
    return __zoom_type_map.get_value(int(value), "none")


_static_init()