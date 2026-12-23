from __future__ import annotations
from aspose.words_foss.model.styles.styletype import StyleType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nrx import docxcontenttype
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.buildingblocks.buildingblockbehavior import BuildingBlockBehavior
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.model.fonts.fontfamily import FontFamily
    from aspose.words_foss.model.footnotes.footnoteseparatortype import FootnoteSeparatorType
    from aspose.words_foss.model.text.ligature import Ligature
    from aspose.words_foss.model.borders.linestyle import LineStyle
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
    from aspose.words_foss.model.text.numform import NumForm
    from aspose.words_foss.model.text.numspacing import NumSpacing
    from aspose.words_foss.model.text.stylisticsets import StylisticSets
    from aspose.words_foss.model.fields.formfields.textformfieldtype import TextFormFieldType
else:
    docxcontenttype = _lazy_import(globals(), 'docxcontenttype', 'aspose.words_foss.model.nrx', 'docxcontenttype')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    BuildingBlockBehavior = _lazy_import(globals(), 'BuildingBlockBehavior', 'aspose.words_foss.model.buildingblocks.buildingblockbehavior', 'BuildingBlockBehavior')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    FontFamily = _lazy_import(globals(), 'FontFamily', 'aspose.words_foss.model.fonts.fontfamily', 'FontFamily')
    FootnoteSeparatorType = _lazy_import(globals(), 'FootnoteSeparatorType', 'aspose.words_foss.model.footnotes.footnoteseparatortype', 'FootnoteSeparatorType')
    Ligature = _lazy_import(globals(), 'Ligature', 'aspose.words_foss.model.text.ligature', 'Ligature')
    LineStyle = _lazy_import(globals(), 'LineStyle', 'aspose.words_foss.model.borders.linestyle', 'LineStyle')
    NumberStyle = _lazy_import(globals(), 'NumberStyle', 'aspose.words_foss.model.numbering.numberstyle', 'NumberStyle')
    NumForm = _lazy_import(globals(), 'NumForm', 'aspose.words_foss.model.text.numform', 'NumForm')
    NumSpacing = _lazy_import(globals(), 'NumSpacing', 'aspose.words_foss.model.text.numspacing', 'NumSpacing')
    StylisticSets = _lazy_import(globals(), 'StylisticSets', 'aspose.words_foss.model.text.stylisticsets', 'StylisticSets')
    TextFormFieldType = _lazy_import(globals(), 'TextFormFieldType', 'aspose.words_foss.model.fields.formfields.textformfieldtype', 'TextFormFieldType')


def content_type_to_extension(contentType: str) -> str:
    if contentType == docxcontenttype.Doc:
        return ".doc"
    if contentType == docxcontenttype.Xls:
        return ".xls"
    if contentType == docxcontenttype.Ppt:
        return ".ppt"
    if contentType == docxcontenttype.Vsd:
        return ".vsd"
    if contentType == docxcontenttype.Docx:
        return ".docx"
    if contentType == docxcontenttype.Dotx:
        return ".dotx"
    if contentType == docxcontenttype.Docm:
        return ".docm"
    if contentType == docxcontenttype.Dotm:
        return ".dotm"
    if contentType == docxcontenttype.Xlsx:
        return ".xlsx"
    if contentType == docxcontenttype.Xlsm:
        return ".xlsm"
    if contentType == docxcontenttype.Xlsb:
        return ".xlsb"
    if contentType == docxcontenttype.Pptx:
        return ".pptx"
    if contentType == docxcontenttype.Pptm:
        return ".pptm"
    if contentType == docxcontenttype.Ppsx:
        return ".ppsx"
    if contentType == docxcontenttype.Ppsm:
        return ".ppsm"
    if contentType == docxcontenttype.Sldx:
        return ".sldx"
    if contentType == docxcontenttype.Sldm:
        return ".sldm"
    if contentType == docxcontenttype.Vsdx:
        return ".vsdx"
    return ".bin"


def doc_part_behavior_to_docx(value: BuildingBlockBehavior) -> str:
    from aspose.words_foss.model.nrx import docxenum
    return docxenum.__doc_part_behavior_map.get_value(int(value), "")


def docx_to_doc_part_behavior(value: str) -> BuildingBlockBehavior:
    from aspose.words_foss.model.nrx import docxenum
    return BuildingBlockBehavior(
        docxenum.__doc_part_behavior_map.get_value(value, int(BuildingBlockBehavior.Default))
    )


def docx_to_font_family(value: str) -> FontFamily:
    from aspose.words_foss.model.nrx import docxenum
    return FontFamily(docxenum.__font_family_map.get_value(value, int(FontFamily.Auto)))


def docx_to_footnote_separator_type(value: str, isEndnote: bool) -> FootnoteSeparatorType:
    from aspose.words_foss.model.nrx import docxenum
    mapping = (
        docxenum.__endnote_separator_type_map
        if isEndnote
        else docxenum.__footnote_separator_type_map
    )
    return FootnoteSeparatorType(mapping.get_value(value, -1))


def docx_to_line_style(value: str) -> LineStyle:
    from aspose.words_foss.model.nrx import docxenum
    return LineStyle(docxenum.__line_style_map.get_value(value, int(LineStyle.None_)))


def docx_to_number_style(value: str) -> NumberStyle:
    from aspose.words_foss.model.nrx import docxenum
    return NumberStyle(docxenum.__number_style_map.get_value(value, int(NumberStyle.Arabic)))


def docx_to_style_type(value: str) -> StyleType:
    from aspose.words_foss.model.nrx import docxenum
    return StyleType(docxenum.__style_type_map.get_value(value, int(StyleType.Paragraph)))


def docx_to_text_form_field_type(value: str) -> TextFormFieldType:
    if value == "calculated":
        return TextFormFieldType.Calculated
    if value == "currentDate":
        return TextFormFieldType.CurrentDate
    if value == "currentTime":
        return TextFormFieldType.CurrentTime
    if value == "date":
        return TextFormFieldType.Date
    if value == "number":
        return TextFormFieldType.Number
    if value == "":
        return TextFormFieldType.Regular
    if value == "regular":
        return TextFormFieldType.Regular
    return TextFormFieldType.Regular


def font_family_to_docx(value: FontFamily) -> str:
    from aspose.words_foss.model.nrx import docxenum
    return docxenum.__font_family_map.get_value(int(value), "")


def footnote_separator_type_to_docx(value: FootnoteSeparatorType, isEndnote: bool) -> str:
    from aspose.words_foss.model.nrx import docxenum
    mapping = (
        docxenum.__endnote_separator_type_map
        if isEndnote
        else docxenum.__footnote_separator_type_map
    )
    return mapping.get_value(int(value), "")


def ligature_to_xml(ligature: Ligature) -> str:
    if ligature == Ligature.None_:
        return "none"
    elif ligature == Ligature.All:
        return "all"

    sb = StringBuilder()

    if (ligature & Ligature.Standard) != 0:
        sb.append("Standard")

    if (ligature & Ligature.Contextual) != 0:
        sb.append("Contextual")

    if (ligature & Ligature.Historical) != 0:
        sb.append("Historical")

    if (ligature & Ligature.Discretional) != 0:
        sb.append("Discretional")

    value = sb.to_string()

    # Make first letter lower.
    return value[:1].lower() + value[1:]


def line_style_to_docx(value: LineStyle) -> str:
    from aspose.words_foss.model.nrx import docxenum
    # WORDSNET-7167: Hairline is not in spec and is made equivalent to Single,
    # as in WmlEnum.LineStyleToWml.
    if value == LineStyle.Hairline:
        return "single"
    return docxenum.__line_style_map.get_value(int(value), "none")


def num_form_to_xml(numForm: NumForm) -> str:
    if numForm == NumForm.Default:
        return "default"
    if numForm == NumForm.Lining:
        return "lining"
    if numForm == NumForm.OldStyle:
        return "oldStyle"
    return ""


def num_spacing_to_xml(numSpacing: NumSpacing) -> str:
    if numSpacing == NumSpacing.Default:
        return "default"
    if numSpacing == NumSpacing.Proportional:
        return "proportional"
    if numSpacing == NumSpacing.Tabular:
        return "tabular"
    return ""


def number_style_to_docx(value: NumberStyle) -> str:
    from aspose.words_foss.model.nrx import docxenum
    return docxenum.__number_style_map.get_value(int(value), "")


def style_type_to_docx(value: StyleType) -> str:
    from aspose.words_foss.model.nrx import docxenum
    return docxenum.__style_type_map.get_value(int(value), "paragraph")


def stylistic_sets_to_xml(stylisticSets: StylisticSets) -> str:
    if stylisticSets == StylisticSets.Set01:
        return "1"
    if stylisticSets == StylisticSets.Set02:
        return "2"
    if stylisticSets == StylisticSets.Set03:
        return "3"
    if stylisticSets == StylisticSets.Set04:
        return "4"
    if stylisticSets == StylisticSets.Set05:
        return "5"
    if stylisticSets == StylisticSets.Set06:
        return "6"
    if stylisticSets == StylisticSets.Set07:
        return "7"
    if stylisticSets == StylisticSets.Set08:
        return "8"
    if stylisticSets == StylisticSets.Set09:
        return "9"
    if stylisticSets == StylisticSets.Set10:
        return "10"
    if stylisticSets == StylisticSets.Set11:
        return "11"
    if stylisticSets == StylisticSets.Set12:
        return "12"
    if stylisticSets == StylisticSets.Set13:
        return "13"
    if stylisticSets == StylisticSets.Set14:
        return "14"
    if stylisticSets == StylisticSets.Set15:
        return "15"
    if stylisticSets == StylisticSets.Set16:
        return "16"
    if stylisticSets == StylisticSets.Set17:
        return "17"
    if stylisticSets == StylisticSets.Set18:
        return "18"
    if stylisticSets == StylisticSets.Set19:
        return "19"
    if stylisticSets == StylisticSets.Set20:
        return "20"
    return "0"


def text_form_field_type_to_docx(value: TextFormFieldType) -> str:
    if value == TextFormFieldType.Calculated:
        return "calculated"
    if value == TextFormFieldType.CurrentDate:
        return "currentDate"
    if value == TextFormFieldType.CurrentTime:
        return "currentTime"
    if value == TextFormFieldType.Date:
        return "date"
    if value == TextFormFieldType.Number:
        return "number"
    return ""


def xml_to_ligature(value: str) -> Ligature:
    if value == "none":
        return Ligature.None_
    elif value == "all":
        return Ligature.Standard | Ligature.Contextual | Ligature.Historical | Ligature.Discretional

    ligature = Ligature.None_

    if stringutil.contains(value, "standard", True):
        ligature |= Ligature.Standard

    if stringutil.contains(value, "contextual", True):
        ligature |= Ligature.Contextual

    if stringutil.contains(value, "historical", True):
        ligature |= Ligature.Historical

    if stringutil.contains(value, "discretional", True):
        ligature |= Ligature.Discretional

    return ligature


def xml_to_num_form(value: str) -> NumForm:
    if value == "default":
        return NumForm.Default
    if value == "lining":
        return NumForm.Lining
    if value == "oldStyle":
        return NumForm.OldStyle
    return NumForm.Default


def xml_to_num_spacing(value: str) -> NumSpacing:
    if value == "default":
        return NumSpacing.Default
    if value == "proportional":
        return NumSpacing.Proportional
    if value == "tabular":
        return NumSpacing.Tabular
    return NumSpacing.Default


def xml_to_stylistic_sets(value: str) -> StylisticSets:
    if value == "1":
        return StylisticSets.Set01
    if value == "2":
        return StylisticSets.Set02
    if value == "3":
        return StylisticSets.Set03
    if value == "4":
        return StylisticSets.Set04
    if value == "5":
        return StylisticSets.Set05
    if value == "6":
        return StylisticSets.Set06
    if value == "7":
        return StylisticSets.Set07
    if value == "8":
        return StylisticSets.Set08
    if value == "9":
        return StylisticSets.Set09
    if value == "10":
        return StylisticSets.Set10
    if value == "11":
        return StylisticSets.Set11
    if value == "12":
        return StylisticSets.Set12
    if value == "13":
        return StylisticSets.Set13
    if value == "14":
        return StylisticSets.Set14
    if value == "15":
        return StylisticSets.Set15
    if value == "16":
        return StylisticSets.Set16
    if value == "17":
        return StylisticSets.Set17
    if value == "18":
        return StylisticSets.Set18
    if value == "19":
        return StylisticSets.Set19
    if value == "20":
        return StylisticSets.Set20
    return StylisticSets.Default