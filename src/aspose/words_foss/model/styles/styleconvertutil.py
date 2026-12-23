from __future__ import annotations
from aspose.words_foss.model.styles.styleconvertutil_partial_part_1 import font_pitch_to_xml, frame_layout_type_to_nrx, frameset_border_type_to_nrx, horizontal_alignment_to_xml, length_type_to_xml, nrx_to_frame_layout_type, nrx_to_frameset_border_type, relative_height_to_xml, relative_horizontal_position_to_xml, relative_width_to_xml, screen_size_to_xml, style_identifier_to_xml, style_name_to_xml, vertical_alignment_to_xml, xml_to_font_pitch, xml_to_horizontal_alignment, xml_to_length_type, xml_to_relative_height, xml_to_relative_horizontal_position, xml_to_relative_width, xml_to_screen_size, xml_to_style_identifier, xml_to_style_name, xml_to_table_relative_horizontal_position, xml_to_vertical_alignment
from aspose.words_foss.model.styles.styleconvertutil_partial_part_2 import int_to_style_pane_sort_method, relative_vertical_position_to_xml, style_pane_sort_method_to_int, table_style_override_type_to_xml, text_orientation_to_xml, texture_index_to_xml, xml_to_relative_vertical_position, xml_to_table_style_override_type, xml_to_text_orientation, xml_to_texture_index
from aspose.foundation.collections.bidirectionalmaps.stringtointbidirectionalmap import StringToIntBidirectionalMap
from aspose.foundation.collections.bidirectionalmaps.stringtoobjbidirectionalmap import StringToObjBidirectionalMap
from aspose.words_foss.model.drawing.horizontalalignment import HorizontalAlignment
from aspose.words_foss.model.drawing.relativehorizontalposition import RelativeHorizontalPosition
from aspose.words_foss.model.drawing.relativeverticalposition import RelativeVerticalPosition
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from aspose.words_foss.model.drawing.verticalalignment import VerticalAlignment
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.styles import styleconvertutil_partial_part_1
    from aspose.words_foss.model.styles import styleconvertutil_partial_part_2
    from aspose.words_foss.model.fonts.fontpitch import FontPitch
    from aspose.words_foss.model.drawing.relativehorizontalsize import RelativeHorizontalSize
    from aspose.words_foss.model.drawing.relativeverticalsize import RelativeVerticalSize
    from aspose.words_foss.model.settings.screensize import ScreenSize
else:
    FontPitch = _lazy_import(globals(), 'FontPitch', 'aspose.words_foss.model.fonts.fontpitch', 'FontPitch')
    RelativeHorizontalSize = _lazy_import(globals(), 'RelativeHorizontalSize', 'aspose.words_foss.model.drawing.relativehorizontalsize', 'RelativeHorizontalSize')
    RelativeVerticalSize = _lazy_import(globals(), 'RelativeVerticalSize', 'aspose.words_foss.model.drawing.relativeverticalsize', 'RelativeVerticalSize')
    ScreenSize = _lazy_import(globals(), 'ScreenSize', 'aspose.words_foss.model.settings.screensize', 'ScreenSize')

__font_pitch_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__relative_vertical_size_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__relative_horizontal_size_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__relative_vertical_position_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__relative_horizontal_position_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__horizontal_alignment_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__vertical_alignment_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__style_identifier_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__style_name_map: StringToObjBidirectionalMap[str] = StringToObjBidirectionalMap[str]()
__screen_size_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()


def _static_init() -> None:
    __font_pitch_map.add_entry("default", int(FontPitch.Default))
    __font_pitch_map.add_entry("fixed", int(FontPitch.Fixed))
    __font_pitch_map.add_entry("variable", int(FontPitch.Variable))

    __relative_vertical_size_map.add_entry("margin", int(RelativeVerticalSize.Margin))
    __relative_vertical_size_map.add_entry("page", int(RelativeVerticalSize.Page))
    __relative_vertical_size_map.add_entry("outer-margin-area", int(RelativeVerticalSize.OuterMargin))
    __relative_vertical_size_map.add_entry("inner-margin-area", int(RelativeVerticalSize.InnerMargin))
    __relative_vertical_size_map.add_entry("top-margin-area", int(RelativeVerticalSize.TopMargin))
    __relative_vertical_size_map.add_entry("bottom-margin-area", int(RelativeVerticalSize.BottomMargin))

    __relative_horizontal_size_map.add_entry("margin", int(RelativeHorizontalSize.Margin))
    __relative_horizontal_size_map.add_entry("page", int(RelativeHorizontalSize.Page))
    __relative_horizontal_size_map.add_entry("outer-margin-area", int(RelativeHorizontalSize.OuterMargin))
    __relative_horizontal_size_map.add_entry("inner-margin-area", int(RelativeHorizontalSize.InnerMargin))
    __relative_horizontal_size_map.add_entry("left-margin-area", int(RelativeHorizontalSize.LeftMargin))
    __relative_horizontal_size_map.add_entry("right-margin-area", int(RelativeHorizontalSize.RightMargin))

    __relative_vertical_position_map.add_entry("margin", int(RelativeVerticalPosition.Margin))
    __relative_vertical_position_map.add_entry("page", int(RelativeVerticalPosition.Page))
    __relative_vertical_position_map.add_entry("text", int(RelativeVerticalPosition.Paragraph))
    __relative_vertical_position_map.add_entry("line", int(RelativeVerticalPosition.Line))
    __relative_vertical_position_map.add_entry("outer-margin-area", int(RelativeVerticalPosition.OutsideMargin))
    __relative_vertical_position_map.add_entry("inner-margin-area", int(RelativeVerticalPosition.InsideMargin))
    __relative_vertical_position_map.add_entry("top-margin-area", int(RelativeVerticalPosition.TopMargin))
    __relative_vertical_position_map.add_entry("bottom-margin-area", int(RelativeVerticalPosition.BottomMargin))

    __relative_horizontal_position_map.add_entry("margin", int(RelativeHorizontalPosition.Margin))
    __relative_horizontal_position_map.add_entry("page", int(RelativeHorizontalPosition.Page))
    __relative_horizontal_position_map.add_entry("text", int(RelativeHorizontalPosition.Column))
    __relative_horizontal_position_map.add_entry("char", int(RelativeHorizontalPosition.Character))
    __relative_horizontal_position_map.add_entry("outer-margin-area", int(RelativeHorizontalPosition.OutsideMargin))
    __relative_horizontal_position_map.add_entry("inner-margin-area", int(RelativeHorizontalPosition.InsideMargin))
    __relative_horizontal_position_map.add_entry("left-margin-area", int(RelativeHorizontalPosition.LeftMargin))
    __relative_horizontal_position_map.add_entry("right-margin-area", int(RelativeHorizontalPosition.RightMargin))

    __horizontal_alignment_map.add_entry("absolute", int(HorizontalAlignment.None_))
    __horizontal_alignment_map.add_entry("left", int(HorizontalAlignment.Left))
    __horizontal_alignment_map.add_entry("center", int(HorizontalAlignment.Center))
    __horizontal_alignment_map.add_entry("right", int(HorizontalAlignment.Right))
    __horizontal_alignment_map.add_entry("inside", int(HorizontalAlignment.Inside))
    __horizontal_alignment_map.add_entry("outside", int(HorizontalAlignment.Outside))

    __vertical_alignment_map.add_entry("absolute", int(VerticalAlignment.None_))
    __vertical_alignment_map.add_entry("top", int(VerticalAlignment.Top))
    __vertical_alignment_map.add_entry("center", int(VerticalAlignment.Center))
    __vertical_alignment_map.add_entry("bottom", int(VerticalAlignment.Bottom))
    __vertical_alignment_map.add_entry("inside", int(VerticalAlignment.Inside))
    __vertical_alignment_map.add_entry("outside", int(VerticalAlignment.Outside))

    # This defines all built-in styles as per MS Word 2007.
    # Style names here are as they appear in the file.

    # Character styles.
    run_data0 = [
        "Book Title", "annotation reference", "Default Paragraph Font", "Emphasis", "endnote reference",
        "FollowedHyperlink", "footnote reference", "HTML Acronym", "HTML Cite", "HTML Code",
        "HTML Definition", "HTML Keyboard", "HTML Sample", "HTML Typewriter", "HTML Variable", "Hyperlink",
        "Intense Emphasis", "Intense Reference", "line number", "page number", "Placeholder Text",
    ]
    run_data1 = [
        int(StyleIdentifier.BookTitle), int(StyleIdentifier.CommentReference),
        int(StyleIdentifier.DefaultParagraphFont), int(StyleIdentifier.Emphasis),
        int(StyleIdentifier.EndnoteReference), int(StyleIdentifier.FollowedHyperlink),
        int(StyleIdentifier.FootnoteReference), int(StyleIdentifier.HtmlAcronym),
        int(StyleIdentifier.HtmlCite), int(StyleIdentifier.HtmlCode), int(StyleIdentifier.HtmlDefinition),
        int(StyleIdentifier.HtmlKeyboard), int(StyleIdentifier.HtmlSample),
        int(StyleIdentifier.HtmlTypewriter), int(StyleIdentifier.HtmlVariable),
        int(StyleIdentifier.Hyperlink), int(StyleIdentifier.IntenseEmphasis),
        int(StyleIdentifier.IntenseReference), int(StyleIdentifier.LineNumber),
        int(StyleIdentifier.PageNumber), int(StyleIdentifier.PlaceholderText),
    ]
    for run_index in range(len(run_data0)):
        __style_identifier_map.add_entry(run_data0[run_index], run_data1[run_index])

    __style_identifier_map.add_entry("Smart Link", int(StyleIdentifier.SmartLink))
    __style_identifier_map.add_entry("Strong", int(StyleIdentifier.Strong))
    __style_identifier_map.add_entry("Subtle Emphasis", int(StyleIdentifier.SubtleEmphasis))
    __style_identifier_map.add_entry("Subtle Reference", int(StyleIdentifier.SubtleReference))

    # Paragraph styles that have linked character styles.
    # RK I'm not really doing anything about linked styles yet.
    run_data0 = [
        "Balloon Text", "Body Text", "Body Text 2", "Body Text 3", "Body Text First Indent",
        "Body Text First Indent 2", "Body Text Indent", "Body Text Indent 2", "Body Text Indent 3",
        "Closing", "annotation subject", "annotation text", "Date", "Document Map", "E-mail Signature",
        "endnote text", "footer", "footnote text", "header", "heading 1", "heading 2", "heading 3",
        "heading 4", "heading 5", "heading 6", "heading 7", "heading 8", "heading 9", "HTML Address",
        "HTML Bottom of Form", "HTML Preformatted", "HTML Top of Form", "Intense Quote", "macro",
        "Message Header", "Note Heading", "Plain Text", "Quote", "Salutation", "Signature", "Subtitle",
        "Title",
    ]
    run_data1 = [
        int(StyleIdentifier.BalloonText), int(StyleIdentifier.BodyText), int(StyleIdentifier.BodyText2),
        int(StyleIdentifier.BodyText3), int(StyleIdentifier.BodyText1I), int(StyleIdentifier.BodyText1I2),
        int(StyleIdentifier.BodyTextInd), int(StyleIdentifier.BodyTextInd2),
        int(StyleIdentifier.BodyTextInd3), int(StyleIdentifier.Closing),
        int(StyleIdentifier.CommentSubject), int(StyleIdentifier.CommentText), int(StyleIdentifier.Date),
        int(StyleIdentifier.DocumentMap), int(StyleIdentifier.EmailSignature),
        int(StyleIdentifier.EndnoteText), int(StyleIdentifier.Footer), int(StyleIdentifier.FootnoteText),
        int(StyleIdentifier.Header), int(StyleIdentifier.Heading1), int(StyleIdentifier.Heading2),
        int(StyleIdentifier.Heading3), int(StyleIdentifier.Heading4), int(StyleIdentifier.Heading5),
        int(StyleIdentifier.Heading6), int(StyleIdentifier.Heading7), int(StyleIdentifier.Heading8),
        int(StyleIdentifier.Heading9), int(StyleIdentifier.HtmlAddress),
        int(StyleIdentifier.HtmlBottomOfForm), int(StyleIdentifier.HtmlPreformatted),
        int(StyleIdentifier.HtmlTopOfForm), int(StyleIdentifier.IntenseQuote), int(StyleIdentifier.Macro),
        int(StyleIdentifier.MessageHeader), int(StyleIdentifier.NoteHeading),
        int(StyleIdentifier.PlainText), int(StyleIdentifier.Quote), int(StyleIdentifier.Salutation),
        int(StyleIdentifier.Signature), int(StyleIdentifier.Subtitle), int(StyleIdentifier.Title),
    ]
    for run_index in range(len(run_data0)):
        __style_identifier_map.add_entry(run_data0[run_index], run_data1[run_index])

    # Paragraph styles.
    run_data0 = [
        "Bibliography", "Block Text", "caption", "envelope address", "envelope return", "index 1",
        "index 2", "index 3", "index 4", "index 5", "index 6", "index 7", "index 8", "index 9",
        "index heading", "List", "List 2", "List 3", "List 4", "List 5", "List Bullet", "List Bullet 2",
        "List Bullet 3", "List Bullet 4", "List Bullet 5", "List Continue", "List Continue 2",
        "List Continue 3", "List Continue 4", "List Continue 5", "List Number", "List Number 2",
        "List Number 3", "List Number 4", "List Number 5", "List Paragraph", "No Spacing", "Normal",
        "Normal (Web)", "Normal Indent", "Revision", "table of authorities", "table of figures",
        "toa heading", "toc 1", "toc 2", "toc 3", "toc 4", "toc 5", "toc 6", "toc 7", "toc 8", "toc 9",
        "TOC Heading",
    ]
    run_data1 = [
        int(StyleIdentifier.Bibliography), int(StyleIdentifier.BlockText), int(StyleIdentifier.Caption),
        int(StyleIdentifier.EnvelopeAddress), int(StyleIdentifier.EnvelopeReturn),
        int(StyleIdentifier.Index1), int(StyleIdentifier.Index2), int(StyleIdentifier.Index3),
        int(StyleIdentifier.Index4), int(StyleIdentifier.Index5), int(StyleIdentifier.Index6),
        int(StyleIdentifier.Index7), int(StyleIdentifier.Index8), int(StyleIdentifier.Index9),
        int(StyleIdentifier.IndexHeading), int(StyleIdentifier.List), int(StyleIdentifier.List2),
        int(StyleIdentifier.List3), int(StyleIdentifier.List4), int(StyleIdentifier.List5),
        int(StyleIdentifier.ListBullet), int(StyleIdentifier.ListBullet2),
        int(StyleIdentifier.ListBullet3), int(StyleIdentifier.ListBullet4),
        int(StyleIdentifier.ListBullet5), int(StyleIdentifier.ListContinue),
        int(StyleIdentifier.ListContinue2), int(StyleIdentifier.ListContinue3),
        int(StyleIdentifier.ListContinue4), int(StyleIdentifier.ListContinue5),
        int(StyleIdentifier.ListNumber), int(StyleIdentifier.ListNumber2),
        int(StyleIdentifier.ListNumber3), int(StyleIdentifier.ListNumber4),
        int(StyleIdentifier.ListNumber5), int(StyleIdentifier.ListParagraph),
        int(StyleIdentifier.NoSpacing), int(StyleIdentifier.Normal), int(StyleIdentifier.NormalWeb),
        int(StyleIdentifier.NormalIndent), int(StyleIdentifier.Revision),
        int(StyleIdentifier.TableOfAuthorities), int(StyleIdentifier.TableOfFigures),
        int(StyleIdentifier.ToaHeading), int(StyleIdentifier.Toc1), int(StyleIdentifier.Toc2),
        int(StyleIdentifier.Toc3), int(StyleIdentifier.Toc4), int(StyleIdentifier.Toc5),
        int(StyleIdentifier.Toc6), int(StyleIdentifier.Toc7), int(StyleIdentifier.Toc8),
        int(StyleIdentifier.Toc9), int(StyleIdentifier.TocHeading),
    ]
    for run_index in range(len(run_data0)):
        __style_identifier_map.add_entry(run_data0[run_index], run_data1[run_index])

    # List styles.
    __style_identifier_map.add_entry("Outline List 1", int(StyleIdentifier.OutlineList1))
    __style_identifier_map.add_entry("Outline List 2", int(StyleIdentifier.OutlineList2))
    __style_identifier_map.add_entry("Outline List 3", int(StyleIdentifier.OutlineList3))
    __style_identifier_map.add_entry("No List", int(StyleIdentifier.NoList))

    # Table styles.
    run_data0 = [
        "Colorful Grid", "Colorful Grid Accent 1", "Colorful Grid Accent 2", "Colorful Grid Accent 3",
        "Colorful Grid Accent 4", "Colorful Grid Accent 5", "Colorful Grid Accent 6", "Colorful List",
        "Colorful List Accent 1", "Colorful List Accent 2", "Colorful List Accent 3",
        "Colorful List Accent 4", "Colorful List Accent 5", "Colorful List Accent 6", "Colorful Shading",
        "Colorful Shading Accent 1", "Colorful Shading Accent 2", "Colorful Shading Accent 3",
        "Colorful Shading Accent 4", "Colorful Shading Accent 5", "Colorful Shading Accent 6", "Dark List",
        "Dark List Accent 1", "Dark List Accent 2", "Dark List Accent 3", "Dark List Accent 4",
        "Dark List Accent 5", "Dark List Accent 6", "Light Grid", "Light Grid Accent 1",
        "Light Grid Accent 2", "Light Grid Accent 3", "Light Grid Accent 4", "Light Grid Accent 5",
        "Light Grid Accent 6", "Light List", "Light List Accent 1", "Light List Accent 2",
        "Light List Accent 3", "Light List Accent 4", "Light List Accent 5", "Light List Accent 6",
        "Light Shading", "Light Shading Accent 1", "Light Shading Accent 2", "Light Shading Accent 3",
        "Light Shading Accent 4", "Light Shading Accent 5", "Light Shading Accent 6", "Medium Grid 1",
        "Medium Grid 1 Accent 1", "Medium Grid 1 Accent 2", "Medium Grid 1 Accent 3",
        "Medium Grid 1 Accent 4", "Medium Grid 1 Accent 5", "Medium Grid 1 Accent 6", "Medium Grid 2",
        "Medium Grid 2 Accent 1", "Medium Grid 2 Accent 2", "Medium Grid 2 Accent 3",
        "Medium Grid 2 Accent 4", "Medium Grid 2 Accent 5", "Medium Grid 2 Accent 6", "Medium Grid 3",
        "Medium Grid 3 Accent 1", "Medium Grid 3 Accent 2", "Medium Grid 3 Accent 3",
        "Medium Grid 3 Accent 4", "Medium Grid 3 Accent 5", "Medium Grid 3 Accent 6", "Medium List 1",
        "Medium List 1 Accent 1", "Medium List 1 Accent 2", "Medium List 1 Accent 3",
        "Medium List 1 Accent 4", "Medium List 1 Accent 5", "Medium List 1 Accent 6", "Medium List 2",
        "Medium List 2 Accent 1", "Medium List 2 Accent 2", "Medium List 2 Accent 3",
        "Medium List 2 Accent 4", "Medium List 2 Accent 5", "Medium List 2 Accent 6", "Medium Shading 1",
        "Medium Shading 1 Accent 1", "Medium Shading 1 Accent 2", "Medium Shading 1 Accent 3",
        "Medium Shading 1 Accent 4", "Medium Shading 1 Accent 5", "Medium Shading 1 Accent 6",
        "Medium Shading 2", "Medium Shading 2 Accent 1", "Medium Shading 2 Accent 2",
        "Medium Shading 2 Accent 3", "Medium Shading 2 Accent 4", "Medium Shading 2 Accent 5",
        "Medium Shading 2 Accent 6", "Table 3D effects 1", "Table 3D effects 2", "Table 3D effects 3",
        "Table Classic 1", "Table Classic 2", "Table Classic 3", "Table Classic 4", "Table Colorful 1",
        "Table Colorful 2", "Table Colorful 3", "Table Columns 1", "Table Columns 2", "Table Columns 3",
        "Table Columns 4", "Table Columns 5", "Table Contemporary", "Table Elegant", "Table Grid",
        "Table Grid 1", "Table Grid 2", "Table Grid 3", "Table Grid 4", "Table Grid 5", "Table Grid 6",
        "Table Grid 7", "Table Grid 8", "Table List 1", "Table List 2", "Table List 3", "Table List 4",
        "Table List 5", "Table List 6", "Table List 7", "Table List 8", "Normal Table",
        "Table Professional", "Table Simple 1", "Table Simple 2", "Table Simple 3", "Table Subtle 1",
        "Table Subtle 2", "Table Theme", "Table Web 1", "Table Web 2", "Table Web 3",
    ]
    run_data1 = [
        int(StyleIdentifier.ColorfulGrid), int(StyleIdentifier.ColorfulGridAccent1),
        int(StyleIdentifier.ColorfulGridAccent2), int(StyleIdentifier.ColorfulGridAccent3),
        int(StyleIdentifier.ColorfulGridAccent4), int(StyleIdentifier.ColorfulGridAccent5),
        int(StyleIdentifier.ColorfulGridAccent6), int(StyleIdentifier.ColorfulList),
        int(StyleIdentifier.ColorfulListAccent1), int(StyleIdentifier.ColorfulListAccent2),
        int(StyleIdentifier.ColorfulListAccent3), int(StyleIdentifier.ColorfulListAccent4),
        int(StyleIdentifier.ColorfulListAccent5), int(StyleIdentifier.ColorfulListAccent6),
        int(StyleIdentifier.ColorfulShading), int(StyleIdentifier.ColorfulShadingAccent1),
        int(StyleIdentifier.ColorfulShadingAccent2), int(StyleIdentifier.ColorfulShadingAccent3),
        int(StyleIdentifier.ColorfulShadingAccent4), int(StyleIdentifier.ColorfulShadingAccent5),
        int(StyleIdentifier.ColorfulShadingAccent6), int(StyleIdentifier.DarkList),
        int(StyleIdentifier.DarkListAccent1), int(StyleIdentifier.DarkListAccent2),
        int(StyleIdentifier.DarkListAccent3), int(StyleIdentifier.DarkListAccent4),
        int(StyleIdentifier.DarkListAccent5), int(StyleIdentifier.DarkListAccent6),
        int(StyleIdentifier.LightGrid), int(StyleIdentifier.LightGridAccent1),
        int(StyleIdentifier.LightGridAccent2), int(StyleIdentifier.LightGridAccent3),
        int(StyleIdentifier.LightGridAccent4), int(StyleIdentifier.LightGridAccent5),
        int(StyleIdentifier.LightGridAccent6), int(StyleIdentifier.LightList),
        int(StyleIdentifier.LightListAccent1), int(StyleIdentifier.LightListAccent2),
        int(StyleIdentifier.LightListAccent3), int(StyleIdentifier.LightListAccent4),
        int(StyleIdentifier.LightListAccent5), int(StyleIdentifier.LightListAccent6),
        int(StyleIdentifier.LightShading), int(StyleIdentifier.LightShadingAccent1),
        int(StyleIdentifier.LightShadingAccent2), int(StyleIdentifier.LightShadingAccent3),
        int(StyleIdentifier.LightShadingAccent4), int(StyleIdentifier.LightShadingAccent5),
        int(StyleIdentifier.LightShadingAccent6), int(StyleIdentifier.MediumGrid1),
        int(StyleIdentifier.MediumGrid1Accent1), int(StyleIdentifier.MediumGrid1Accent2),
        int(StyleIdentifier.MediumGrid1Accent3), int(StyleIdentifier.MediumGrid1Accent4),
        int(StyleIdentifier.MediumGrid1Accent5), int(StyleIdentifier.MediumGrid1Accent6),
        int(StyleIdentifier.MediumGrid2), int(StyleIdentifier.MediumGrid2Accent1),
        int(StyleIdentifier.MediumGrid2Accent2), int(StyleIdentifier.MediumGrid2Accent3),
        int(StyleIdentifier.MediumGrid2Accent4), int(StyleIdentifier.MediumGrid2Accent5),
        int(StyleIdentifier.MediumGrid2Accent6), int(StyleIdentifier.MediumGrid3),
        int(StyleIdentifier.MediumGrid3Accent1), int(StyleIdentifier.MediumGrid3Accent2),
        int(StyleIdentifier.MediumGrid3Accent3), int(StyleIdentifier.MediumGrid3Accent4),
        int(StyleIdentifier.MediumGrid3Accent5), int(StyleIdentifier.MediumGrid3Accent6),
        int(StyleIdentifier.MediumList1), int(StyleIdentifier.MediumList1Accent1),
        int(StyleIdentifier.MediumList1Accent2), int(StyleIdentifier.MediumList1Accent3),
        int(StyleIdentifier.MediumList1Accent4), int(StyleIdentifier.MediumList1Accent5),
        int(StyleIdentifier.MediumList1Accent6), int(StyleIdentifier.MediumList2),
        int(StyleIdentifier.MediumList2Accent1), int(StyleIdentifier.MediumList2Accent2),
        int(StyleIdentifier.MediumList2Accent3), int(StyleIdentifier.MediumList2Accent4),
        int(StyleIdentifier.MediumList2Accent5), int(StyleIdentifier.MediumList2Accent6),
        int(StyleIdentifier.MediumShading1), int(StyleIdentifier.MediumShading1Accent1),
        int(StyleIdentifier.MediumShading1Accent2), int(StyleIdentifier.MediumShading1Accent3),
        int(StyleIdentifier.MediumShading1Accent4), int(StyleIdentifier.MediumShading1Accent5),
        int(StyleIdentifier.MediumShading1Accent6), int(StyleIdentifier.MediumShading2),
        int(StyleIdentifier.MediumShading2Accent1), int(StyleIdentifier.MediumShading2Accent2),
        int(StyleIdentifier.MediumShading2Accent3), int(StyleIdentifier.MediumShading2Accent4),
        int(StyleIdentifier.MediumShading2Accent5), int(StyleIdentifier.MediumShading2Accent6),
        int(StyleIdentifier.Table3DEffects1), int(StyleIdentifier.Table3DEffects2),
        int(StyleIdentifier.Table3DEffects3), int(StyleIdentifier.TableClassic1),
        int(StyleIdentifier.TableClassic2), int(StyleIdentifier.TableClassic3),
        int(StyleIdentifier.TableClassic4), int(StyleIdentifier.TableColorful1),
        int(StyleIdentifier.TableColorful2), int(StyleIdentifier.TableColorful3),
        int(StyleIdentifier.TableColumns1), int(StyleIdentifier.TableColumns2),
        int(StyleIdentifier.TableColumns3), int(StyleIdentifier.TableColumns4),
        int(StyleIdentifier.TableColumns5), int(StyleIdentifier.TableContemporary),
        int(StyleIdentifier.TableElegant), int(StyleIdentifier.TableGrid), int(StyleIdentifier.TableGrid1),
        int(StyleIdentifier.TableGrid2), int(StyleIdentifier.TableGrid3), int(StyleIdentifier.TableGrid4),
        int(StyleIdentifier.TableGrid5), int(StyleIdentifier.TableGrid6), int(StyleIdentifier.TableGrid7),
        int(StyleIdentifier.TableGrid8), int(StyleIdentifier.TableList1), int(StyleIdentifier.TableList2),
        int(StyleIdentifier.TableList3), int(StyleIdentifier.TableList4), int(StyleIdentifier.TableList5),
        int(StyleIdentifier.TableList6), int(StyleIdentifier.TableList7), int(StyleIdentifier.TableList8),
        int(StyleIdentifier.TableNormal), int(StyleIdentifier.TableProfessional),
        int(StyleIdentifier.TableSimple1), int(StyleIdentifier.TableSimple2),
        int(StyleIdentifier.TableSimple3), int(StyleIdentifier.TableSubtle1),
        int(StyleIdentifier.TableSubtle2), int(StyleIdentifier.TableTheme), int(StyleIdentifier.TableWeb1),
        int(StyleIdentifier.TableWeb2), int(StyleIdentifier.TableWeb3),
    ]
    for run_index in range(len(run_data0)):
        __style_identifier_map.add_entry(run_data0[run_index], run_data1[run_index])

    # New table styles
    run_data0 = [
        "Plain Table 1", "Plain Table 2", "Plain Table 3", "Plain Table 4", "Plain Table 5",
        "Grid Table Light", "Grid Table 1 Light", "Grid Table 2", "Grid Table 3", "Grid Table 4",
        "Grid Table 5 Dark", "Grid Table 6 Colorful", "Grid Table 7 Colorful",
        "Grid Table 1 Light Accent 1", "Grid Table 2 Accent 1", "Grid Table 3 Accent 1",
        "Grid Table 4 Accent 1", "Grid Table 5 Dark Accent 1", "Grid Table 6 Colorful Accent 1",
        "Grid Table 7 Colorful Accent 1", "Grid Table 1 Light Accent 2", "Grid Table 2 Accent 2",
        "Grid Table 3 Accent 2", "Grid Table 4 Accent 2", "Grid Table 5 Dark Accent 2",
        "Grid Table 6 Colorful Accent 2", "Grid Table 7 Colorful Accent 2", "Grid Table 1 Light Accent 3",
        "Grid Table 2 Accent 3", "Grid Table 3 Accent 3", "Grid Table 4 Accent 3",
        "Grid Table 5 Dark Accent 3", "Grid Table 6 Colorful Accent 3", "Grid Table 7 Colorful Accent 3",
        "Grid Table 1 Light Accent 4", "Grid Table 2 Accent 4", "Grid Table 3 Accent 4",
        "Grid Table 4 Accent 4", "Grid Table 5 Dark Accent 4", "Grid Table 6 Colorful Accent 4",
        "Grid Table 7 Colorful Accent 4", "Grid Table 1 Light Accent 5", "Grid Table 2 Accent 5",
        "Grid Table 3 Accent 5", "Grid Table 4 Accent 5", "Grid Table 5 Dark Accent 5",
        "Grid Table 6 Colorful Accent 5", "Grid Table 7 Colorful Accent 5", "Grid Table 1 Light Accent 6",
        "Grid Table 2 Accent 6", "Grid Table 3 Accent 6", "Grid Table 4 Accent 6",
        "Grid Table 5 Dark Accent 6", "Grid Table 6 Colorful Accent 6", "Grid Table 7 Colorful Accent 6",
        "List Table 1 Light", "List Table 2", "List Table 3", "List Table 4", "List Table 5 Dark",
        "List Table 6 Colorful", "List Table 7 Colorful", "List Table 1 Light Accent 1",
        "List Table 2 Accent 1", "List Table 3 Accent 1", "List Table 4 Accent 1",
        "List Table 5 Dark Accent 1", "List Table 6 Colorful Accent 1", "List Table 7 Colorful Accent 1",
        "List Table 1 Light Accent 2", "List Table 2 Accent 2", "List Table 3 Accent 2",
        "List Table 4 Accent 2", "List Table 5 Dark Accent 2", "List Table 6 Colorful Accent 2",
        "List Table 7 Colorful Accent 2", "List Table 1 Light Accent 3", "List Table 2 Accent 3",
        "List Table 3 Accent 3", "List Table 4 Accent 3", "List Table 5 Dark Accent 3",
        "List Table 6 Colorful Accent 3", "List Table 7 Colorful Accent 3", "List Table 1 Light Accent 4",
        "List Table 2 Accent 4", "List Table 3 Accent 4", "List Table 4 Accent 4",
        "List Table 5 Dark Accent 4", "List Table 6 Colorful Accent 4", "List Table 7 Colorful Accent 4",
        "List Table 1 Light Accent 5", "List Table 2 Accent 5", "List Table 3 Accent 5",
        "List Table 4 Accent 5", "List Table 5 Dark Accent 5", "List Table 6 Colorful Accent 5",
        "List Table 7 Colorful Accent 5", "List Table 1 Light Accent 6", "List Table 2 Accent 6",
        "List Table 3 Accent 6", "List Table 4 Accent 6", "List Table 5 Dark Accent 6",
        "List Table 6 Colorful Accent 6", "List Table 7 Colorful Accent 6", "Mention", "Smart Hyperlink",
        "Hashtag", "Unresolved Mention",
    ]
    run_data1 = [
        int(StyleIdentifier.PlainTable1), int(StyleIdentifier.PlainTable2),
        int(StyleIdentifier.PlainTable3), int(StyleIdentifier.PlainTable4),
        int(StyleIdentifier.PlainTable5), int(StyleIdentifier.TableGridLight),
        int(StyleIdentifier.GridTable1Light), int(StyleIdentifier.GridTable2),
        int(StyleIdentifier.GridTable3), int(StyleIdentifier.GridTable4),
        int(StyleIdentifier.GridTable5Dark), int(StyleIdentifier.GridTable6Colorful),
        int(StyleIdentifier.GridTable7Colorful), int(StyleIdentifier.GridTable1LightAccent1),
        int(StyleIdentifier.GridTable2Accent1), int(StyleIdentifier.GridTable3Accent1),
        int(StyleIdentifier.GridTable4Accent1), int(StyleIdentifier.GridTable5DarkAccent1),
        int(StyleIdentifier.GridTable6ColorfulAccent1), int(StyleIdentifier.GridTable7ColorfulAccent1),
        int(StyleIdentifier.GridTable1LightAccent2), int(StyleIdentifier.GridTable2Accent2),
        int(StyleIdentifier.GridTable3Accent2), int(StyleIdentifier.GridTable4Accent2),
        int(StyleIdentifier.GridTable5DarkAccent2), int(StyleIdentifier.GridTable6ColorfulAccent2),
        int(StyleIdentifier.GridTable7ColorfulAccent2), int(StyleIdentifier.GridTable1LightAccent3),
        int(StyleIdentifier.GridTable2Accent3), int(StyleIdentifier.GridTable3Accent3),
        int(StyleIdentifier.GridTable4Accent3), int(StyleIdentifier.GridTable5DarkAccent3),
        int(StyleIdentifier.GridTable6ColorfulAccent3), int(StyleIdentifier.GridTable7ColorfulAccent3),
        int(StyleIdentifier.GridTable1LightAccent4), int(StyleIdentifier.GridTable2Accent4),
        int(StyleIdentifier.GridTable3Accent4), int(StyleIdentifier.GridTable4Accent4),
        int(StyleIdentifier.GridTable5DarkAccent4), int(StyleIdentifier.GridTable6ColorfulAccent4),
        int(StyleIdentifier.GridTable7ColorfulAccent4), int(StyleIdentifier.GridTable1LightAccent5),
        int(StyleIdentifier.GridTable2Accent5), int(StyleIdentifier.GridTable3Accent5),
        int(StyleIdentifier.GridTable4Accent5), int(StyleIdentifier.GridTable5DarkAccent5),
        int(StyleIdentifier.GridTable6ColorfulAccent5), int(StyleIdentifier.GridTable7ColorfulAccent5),
        int(StyleIdentifier.GridTable1LightAccent6), int(StyleIdentifier.GridTable2Accent6),
        int(StyleIdentifier.GridTable3Accent6), int(StyleIdentifier.GridTable4Accent6),
        int(StyleIdentifier.GridTable5DarkAccent6), int(StyleIdentifier.GridTable6ColorfulAccent6),
        int(StyleIdentifier.GridTable7ColorfulAccent6), int(StyleIdentifier.ListTable1Light),
        int(StyleIdentifier.ListTable2), int(StyleIdentifier.ListTable3), int(StyleIdentifier.ListTable4),
        int(StyleIdentifier.ListTable5Dark), int(StyleIdentifier.ListTable6Colorful),
        int(StyleIdentifier.ListTable7Colorful), int(StyleIdentifier.ListTable1LightAccent1),
        int(StyleIdentifier.ListTable2Accent1), int(StyleIdentifier.ListTable3Accent1),
        int(StyleIdentifier.ListTable4Accent1), int(StyleIdentifier.ListTable5DarkAccent1),
        int(StyleIdentifier.ListTable6ColorfulAccent1), int(StyleIdentifier.ListTable7ColorfulAccent1),
        int(StyleIdentifier.ListTable1LightAccent2), int(StyleIdentifier.ListTable2Accent2),
        int(StyleIdentifier.ListTable3Accent2), int(StyleIdentifier.ListTable4Accent2),
        int(StyleIdentifier.ListTable5DarkAccent2), int(StyleIdentifier.ListTable6ColorfulAccent2),
        int(StyleIdentifier.ListTable7ColorfulAccent2), int(StyleIdentifier.ListTable1LightAccent3),
        int(StyleIdentifier.ListTable2Accent3), int(StyleIdentifier.ListTable3Accent3),
        int(StyleIdentifier.ListTable4Accent3), int(StyleIdentifier.ListTable5DarkAccent3),
        int(StyleIdentifier.ListTable6ColorfulAccent3), int(StyleIdentifier.ListTable7ColorfulAccent3),
        int(StyleIdentifier.ListTable1LightAccent4), int(StyleIdentifier.ListTable2Accent4),
        int(StyleIdentifier.ListTable3Accent4), int(StyleIdentifier.ListTable4Accent4),
        int(StyleIdentifier.ListTable5DarkAccent4), int(StyleIdentifier.ListTable6ColorfulAccent4),
        int(StyleIdentifier.ListTable7ColorfulAccent4), int(StyleIdentifier.ListTable1LightAccent5),
        int(StyleIdentifier.ListTable2Accent5), int(StyleIdentifier.ListTable3Accent5),
        int(StyleIdentifier.ListTable4Accent5), int(StyleIdentifier.ListTable5DarkAccent5),
        int(StyleIdentifier.ListTable6ColorfulAccent5), int(StyleIdentifier.ListTable7ColorfulAccent5),
        int(StyleIdentifier.ListTable1LightAccent6), int(StyleIdentifier.ListTable2Accent6),
        int(StyleIdentifier.ListTable3Accent6), int(StyleIdentifier.ListTable4Accent6),
        int(StyleIdentifier.ListTable5DarkAccent6), int(StyleIdentifier.ListTable6ColorfulAccent6),
        int(StyleIdentifier.ListTable7ColorfulAccent6), int(StyleIdentifier.Mention),
        int(StyleIdentifier.SmartHyperlink), int(StyleIdentifier.Hashtag),
        int(StyleIdentifier.UnresolvedMention),
    ]
    for run_index in range(len(run_data0)):
        __style_identifier_map.add_entry(run_data0[run_index], run_data1[run_index])

    # This contains all style names that are different between DOCX/WordML and model/DOC/RTF.
    # First entry is name in DOCX/WordML, second entry is name in the Model/DOC/RTF.

    # Character styles.
    __style_name_map.add_entry("annotation reference", "Comment Reference")
    __style_name_map.add_entry("endnote reference", "Endnote Reference")
    __style_name_map.add_entry("footnote reference", "Footnote Reference")
    __style_name_map.add_entry("line number", "Line Number")
    __style_name_map.add_entry("page number", "Page Number")

    # Paragraph styles.
    run_data0 = [
    'annotation subject', 'annotation text', 'caption', 'endnote text', 'envelope address',
    'envelope return', 'footer', 'footnote text', 'header', 'heading 1', 'heading 2', 'heading 3',
    'heading 4', 'heading 5', 'heading 6', 'heading 7', 'heading 8', 'heading 9', 'index 1',
    'index 2', 'index 3', 'index 4', 'index 5', 'index 6', 'index 7', 'index 8', 'index 9',
    'index heading', 'macro', 'note heading', 'table of authorities', 'table of figures',
    'toa heading', 'toc 1', 'toc 2', 'toc 3', 'toc 4', 'toc 5', 'toc 6', 'toc 7', 'toc 8', 'toc 9',
]
    run_data1 = [
    'Comment Subject', 'Comment Text', 'Caption', 'Endnote Text', 'Envelope Address',
    'Envelope Return', 'Footer', 'Footnote Text', 'Header', 'Heading 1', 'Heading 2', 'Heading 3',
    'Heading 4', 'Heading 5', 'Heading 6', 'Heading 7', 'Heading 8', 'Heading 9', 'Index 1',
    'Index 2', 'Index 3', 'Index 4', 'Index 5', 'Index 6', 'Index 7', 'Index 8', 'Index 9',
    'Index Heading', 'Macro Text', 'Note Heading', 'Table of Authorities', 'Table of Figures',
    'TOA Heading', 'TOC 1', 'TOC 2', 'TOC 3', 'TOC 4', 'TOC 5', 'TOC 6', 'TOC 7', 'TOC 8', 'TOC 9',
]
    for run_index in range(len(run_data0)):
        __style_name_map.add_entry(run_data0[run_index], run_data1[run_index])

    # List styles.
    __style_name_map.add_entry("Outline List 1", "1 / a / i")
    __style_name_map.add_entry("Outline List 2", "1 / 1.1 / 1.1.1")
    __style_name_map.add_entry("Outline List 3", "Article / Section")

    # Table styles.
    __style_name_map.add_entry("Normal Table", "Table Normal")

    __screen_size_map.add_entry("1024x768", int(ScreenSize.Size1024x768))
    __screen_size_map.add_entry("1152x882", int(ScreenSize.Size1152x882))
    __screen_size_map.add_entry("1152x900", int(ScreenSize.Size1152x900))
    __screen_size_map.add_entry("1280x1024", int(ScreenSize.Size1280x1024))
    __screen_size_map.add_entry("1600x1200", int(ScreenSize.Size1600x1200))
    __screen_size_map.add_entry("1800x1440", int(ScreenSize.Size1800x1440))
    __screen_size_map.add_entry("1920x1200", int(ScreenSize.Size1920x1200))
    __screen_size_map.add_entry("544x376", int(ScreenSize.Size544x376))
    __screen_size_map.add_entry("640x480", int(ScreenSize.Size640x480))
    __screen_size_map.add_entry("720x512", int(ScreenSize.Size720x512))
    __screen_size_map.add_entry("800x600", int(ScreenSize.Size800x600))


_static_init()