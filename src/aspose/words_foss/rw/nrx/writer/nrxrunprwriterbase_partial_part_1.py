from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.foundation.base.language import Language
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.text import complexfontname
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.nrx import nrxrunenum
    from aspose.words_foss.rw.nrx.writer import nrxxmlbuilder
    from aspose.words_foss.model.nrx import nrxxmlutil
    from aspose.words_foss.model.saving import ooxmlcompliancecore
    from aspose.words_foss.model.formatting import revisionattr
    from aspose.words_foss.model.document import wordutil
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    complexfontname = _lazy_import(globals(), 'complexfontname', 'aspose.words_foss.model.text', 'complexfontname')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    nrxrunenum = _lazy_import(globals(), 'nrxrunenum', 'aspose.words_foss.model.nrx', 'nrxrunenum')
    nrxxmlbuilder = _lazy_import(globals(), 'nrxxmlbuilder', 'aspose.words_foss.rw.nrx.writer', 'nrxxmlbuilder')
    nrxxmlutil = _lazy_import(globals(), 'nrxxmlutil', 'aspose.words_foss.model.nrx', 'nrxxmlutil')
    ooxmlcompliancecore = _lazy_import(globals(), 'ooxmlcompliancecore', 'aspose.words_foss.model.saving', 'ooxmlcompliancecore')
    revisionattr = _lazy_import(globals(), 'revisionattr', 'aspose.words_foss.model.formatting', 'revisionattr')
    wordutil = _lazy_import(globals(), 'wordutil', 'aspose.words_foss.model.document', 'wordutil')

if TYPE_CHECKING:
    from aspose.words_foss.rw.nrx.writer.inrxwritercontext import INrxWriterContext
    from aspose.words_foss.model.formatting.irunattrsource import IRunAttrSource
    from aspose.words_foss.model.text.runpr import RunPr


class NrxRunPrWriterBase_partial_part_1:
    @staticmethod
    def write_start(attrs: RunPr, attrSource: IRunAttrSource, isWriteStyleRef: bool, isWritePPrElementStart: bool, isForceWriteRPrElementStart: bool, writer: INrxWriterContext, isFormattingRevision: bool) -> bool:
        from aspose.words_foss.rw.nrx.writer.nrxrunprwriterbase import NrxRunPrWriterBase
        from aspose.words_foss.model.text.paragraph import Paragraph

        if attrs is None:
            return False

        isDocx = writer.is_docx
        isIsoStrict = isDocx and (writer.compliance == ooxmlcompliancecore.OoxmlComplianceCore.IsoStrict)

        # Counter is used to determine if there are any properties that need to be written in w:rPr declaration.
        # That is used to avoid writing empty w:rPr declarations.
        # Checking runPr.Count does not help here because there can be attributes that should not be written in WordML.
        writableAttributesCounter = 0

        styleId = None
        fontAscii = None
        fontHAnsi = None
        fontFarEast = None
        fontCs = None
        hint = None

        bold = None
        boldCs = None
        italic = None
        italicCs = None
        caps = None
        smallCaps = None
        strike = None
        doubleStrike = None
        outline = None
        shadow = None
        emboss = None
        imprint = None
        noProof = None
        snapToGrid = None
        vanish = None
        webHidden = None
        color = None
        themeColor = None
        themeShade = None
        themeTint = None

        spacing = None
        w = None
        kern = None
        position = None
        size = None
        sizeCs = None
        highlight = None

        underlineValue = None
        underlineColor = None

        effect = None
        border = None
        shading = None

        fitText = None

        vertAlign = None
        rtl = None
        cs = None
        em = None

        hyphen = None
        hyphenRule = None

        lang = None
        langFarEast = None
        langBidi = None

        feLayout = None

        specVanish = None

        wxFont = None
        wxSymFont = None
        wxSymChar = None

        oMath = False

        theme = writer.document.get_theme_internal()

        # Retrieves run attributes from the specified WordAttrCollection.

        # This is the main loop to collect the properties.
        for k in range(attrs.count):
            key = attrs.get_key(k)
            value = attrs.get_by_index(k)

            # RK By default, lets increment the number of properties collected so we don't
            # have to do it in every case statement.
            writableAttributesCounter += 1

            match key:
                case fontattr.Istd:
                    istd = int(value)

                    if isWriteStyleRef and wordutil.is_valid_istd(istd):
                        styleId = writer.get_style_id(istd)
                    else:
                        # We need to set it explicitly here to merge revised RunProps correctly.
                        styleId = None
                        writableAttributesCounter -= 1

                case fontattr.NameAscii:
                    fontAscii = value
                    if not isDocx and fontAscii.is_theme_font:
                        writableAttributesCounter -= 1

                case fontattr.NameFarEast:
                    fontFarEast = value
                    if not isDocx and fontFarEast.is_theme_font:
                        writableAttributesCounter -= 1

                case fontattr.NameOther:
                    fontHAnsi = value
                    if not isDocx and fontHAnsi.is_theme_font:
                        writableAttributesCounter -= 1

                case fontattr.NameBi:
                    fontCs = value
                    if not isDocx and fontCs.is_theme_font:
                        writableAttributesCounter -= 1

                case fontattr.CharacterCategoryHint:
                    hint = nrxrunenum.hint_to_xml(value, isDocx)

                case fontattr.Underline:
                    underlineValue = nrxrunenum.underline_to_xml(value, isDocx)

                case fontattr.UnderlineColor:
                    underlineColor = nrxxmlutil.color_to_xml(value)

                case fontattr.UnderlineThemeColor | fontattr.UnderlineThemeShade | fontattr.UnderlineThemeTint:
                    if not isDocx:
                        writableAttributesCounter -= 1

                case fontattr.HyphenChar:
                    # RK Do nothing. Seems not used in DOCX.
                    writableAttributesCounter -= 1

                case fontattr.HyphenRule:
                    if isDocx:
                        writableAttributesCounter -= 1    # RK Do nothing. Seems not used in DOCX.
                    else:
                        hyphenRule = nrxrunenum.hyphen_rule_to_xml(value)

                case fontattr.LocaleId:
                    lang = NrxRunPrWriterBase.get_lang(int(value), isDocx)
                    if not stringutil.has_chars(lang) and (int(value) != int(Language.InvariantCulture)):
                        writableAttributesCounter -= 1
                        lang = None

                case fontattr.LocaleIdFarEast:
                    langFarEast = NrxRunPrWriterBase.get_lang(int(value), isDocx)
                    if not stringutil.has_chars(langFarEast) and (int(value) != int(Language.InvariantCulture)):
                        writableAttributesCounter -= 1
                        langFarEast = None

                case fontattr.LocaleIdBi:
                    langBidi = NrxRunPrWriterBase.get_lang(int(value), isDocx)
                    if not stringutil.has_chars(langBidi) and (int(value) != int(Language.InvariantCulture)):
                        writableAttributesCounter -= 1
                        langBidi = None

                case fontattr.Bold:
                    bold = NrxRunPrWriterBase.bool_ex_to_bool(value, attrSource, key)

                case fontattr.BoldBi:
                    boldCs = NrxRunPrWriterBase.bool_ex_to_bool(value, attrSource, key)

                case fontattr.Italic:
                    italic = NrxRunPrWriterBase.bool_ex_to_bool(value, attrSource, key)

                case fontattr.ItalicBi:
                    italicCs = NrxRunPrWriterBase.bool_ex_to_bool(value, attrSource, key)

                case fontattr.AllCaps:
                    caps = NrxRunPrWriterBase.bool_ex_to_bool(value, attrSource, key)

                case fontattr.SmallCaps:
                    smallCaps = NrxRunPrWriterBase.bool_ex_to_bool(value, attrSource, key)

                case fontattr.StrikeThrough:
                    strike = NrxRunPrWriterBase.bool_ex_to_bool(value, attrSource, key)

                case fontattr.DoubleStrikeThrough:
                    doubleStrike = NrxRunPrWriterBase.bool_ex_to_bool(value, attrSource, key)

                case fontattr.Shadow:
                    shadow = NrxRunPrWriterBase.bool_ex_to_bool(value, attrSource, key)

                case fontattr.Emboss:
                    emboss = NrxRunPrWriterBase.bool_ex_to_bool(value, attrSource, key)

                case fontattr.Engrave:
                    imprint = NrxRunPrWriterBase.bool_ex_to_bool(value, attrSource, key)

                case fontattr.NoProofing:
                    noProof = NrxRunPrWriterBase.bool_ex_to_bool(value, attrSource, key)

                case fontattr.Outline:
                    outline = NrxRunPrWriterBase.bool_ex_to_bool(value, attrSource, key)

                case fontattr.Bidi:
                    rtl = NrxRunPrWriterBase.bool_ex_to_bool(value, attrSource, key)

                case fontattr.ComplexScript:
                    cs = NrxRunPrWriterBase.bool_ex_to_bool(value, attrSource, key)

                case fontattr.Hidden:
                    vanish = NrxRunPrWriterBase.bool_ex_to_bool(value, attrSource, key)

                case fontattr.SpecialHidden:
                    specVanish = NrxRunPrWriterBase.bool_ex_to_bool(value, attrSource, key)

                case fontattr.SnapToGrid:
                    snapToGrid = NrxRunPrWriterBase.bool_ex_to_bool(value, attrSource, key)

                case fontattr.WebHidden:
                    # TODO 2 Find where in DOC.
                    webHidden = NrxRunPrWriterBase.bool_ex_to_bool(value, attrSource, key)

                case fontattr.Size:
                    size = value

                case fontattr.SizeBi:
                    sizeCs = value

                case fontattr.Kerning:
                    kern = value

                case fontattr.Spacing:
                    spacing = value

                case fontattr.Position:
                    position = value

                case fontattr.Scaling:
                    w = value

                case fontattr.Border:
                    border = value
                    if border.is_inherited:
                        writableAttributesCounter -= 1

                case fontattr.Shading:
                    shading = value
                    if shading.is_inherited:
                        writableAttributesCounter -= 1

                case fontattr.Color:
                    color = value

                case fontattr.ThemeColor:
                    if isDocx:
                        themeColor = value
                    else:
                        writableAttributesCounter -= 1

                case fontattr.ThemeShade:
                    if isDocx:
                        themeShade = value
                    else:
                        writableAttributesCounter -= 1

                case fontattr.ThemeTint:
                    if isDocx:
                        themeTint = value
                    else:
                        writableAttributesCounter -= 1

                case fontattr.HighlightColor:
                    highlight = nrxrunenum.highlight_to_xml(value, isDocx)

                case fontattr.TextEffect:
                    effect = nrxrunenum.text_effect_to_xml(value, isDocx)

                case fontattr.VerticalAlignment:
                    vertAlign = nrxrunenum.run_vertical_alignment_to_xml(value)

                case revisionattr.InsertRevision | revisionattr.DeleteRevision | revisionattr.MoveFromRevision | revisionattr.MoveToRevision:
                    # Do not write insert/delete/move revision inside a format revision.
                    if not isFormattingRevision:
                        if not isinstance(attrSource, Paragraph):         # This code was not in WML, but okay for now.
                            writableAttributesCounter -= 1

                case revisionattr.FormatRevision:
                    pass

                case fontattr.LineBreakClear:
                    # not written in WordML
                    writableAttributesCounter -= 1

                case fontattr.MathIsOMath:
                    oMath = True

                case fontattr.EmphasisMark:
                    em = nrxrunenum.emphasis_mark_to_xml(value, isDocx)

                case fontattr.FarEastLayout:
                    feLayout = value

                case fontattr.EffectGlow | fontattr.EffectShadow | fontattr.EffectReflection | fontattr.EffectOutline | fontattr.EffectFill | fontattr.EffectScene3D | fontattr.EffectProps3D | fontattr.OpenTypeLigature | fontattr.OpenTypeNumForm | fontattr.OpenTypeNumSpacing | fontattr.OpenTypeStylisticSets | fontattr.OpenTypeContextualAlternates:
                    # Writable, written in WriteW14Attributes().
                    pass

                case fontattr.FitText:
                    fitText = value

                case _:
                    writableAttributesCounter -= 1

        # Write properties in proper order.
        # Although the order of elements is not important,
        # keeping the same order as in MS Word 2003 generated xml
        # makes comparison and analysis more convenient.

        # Attributes with null values are not written by DocxBuilder.WriteXXX methods.
        # Check is performed inside DocxBuilder methods.

        if (writableAttributesCounter == 0) and not isForceWriteRPrElementStart:
            return False

        builder = writer.builder

        if isWritePPrElementStart:
            builder.start_element("w:pPr")

        builder.start_element("w:rPr")

        # Write insert and delete revisions only if not writing a format revision.
        if not isFormattingRevision:
            # This is nasty, is there a better way?
            if isinstance(attrSource, Paragraph):
                if attrs.has_insert_revision:
                    builder.write_revision(attrs.insert_revision, writer.get_next_annotation_id())
                if attrs.has_delete_revision:
                    builder.write_revision(attrs.delete_revision, writer.get_next_annotation_id())
                if attrs.has_move_from_revision:
                    builder.write_revision(attrs.move_from_revision, writer.get_next_annotation_id())
                if attrs.has_move_to_revision:
                    builder.write_revision(attrs.move_to_revision, writer.get_next_annotation_id())

        # TODO 6139. See "[MS-OI29500] 2.1.243 Part 1 Section 17.7.5.4, rPr (Run Properties)".
        # The standard states that the cs, highlight, oMath, rPrChange, rStyle, and rtl elements are valid children of the rPr element.
        # Word does not allow these elements to be children of the rPr element.
        builder.write_val("w:rStyle", styleId)
        if isDocx:
            builder.write_val_if_true("w:oMath", oMath)

            builder.write_element_with_attributes(
                "w:rFonts",
                "w:ascii", NrxRunPrWriterBase.get_font_name_or_null(fontAscii),
                "w:eastAsia", NrxRunPrWriterBase.get_font_name_or_null(fontFarEast),
                "w:hAnsi", NrxRunPrWriterBase.get_font_name_or_null(fontHAnsi),
                "w:asciiTheme", NrxRunPrWriterBase.get_theme_name_or_null(fontAscii),
                "w:eastAsiaTheme", NrxRunPrWriterBase.get_theme_name_or_null(fontFarEast),
                "w:hAnsiTheme", NrxRunPrWriterBase.get_theme_name_or_null(fontHAnsi),
                "w:cs", NrxRunPrWriterBase.get_font_name_or_null(fontCs),
                "w:cstheme", NrxRunPrWriterBase.get_theme_name_or_null(fontCs),  # Yes, it is "cstheme", not "csTheme"!
                "w:hint", hint)
        else:
            builder.write_element_with_attributes(
                "w:rFonts",
                "w:ascii", complexfontname.ComplexFontName.resolve(fontAscii, theme),
                "w:fareast", complexfontname.ComplexFontName.resolve(fontFarEast, theme),
                "w:h-ansi", complexfontname.ComplexFontName.resolve(fontHAnsi, theme),
                "w:cs", complexfontname.ComplexFontName.resolve(fontCs, theme),
                "w:hint", hint)

        builder.write_val("w:b", bold)
        builder.write_val("w:bCs" if isDocx else "w:b-cs", boldCs)
        builder.write_val("w:i", italic)
        builder.write_val("w:iCs" if isDocx else "w:i-cs", italicCs)
        builder.write_val("w:caps", caps)
        builder.write_val("w:smallCaps", smallCaps)
        builder.write_val("w:strike", strike)
        builder.write_val("w:dstrike", doubleStrike)
        builder.write_val("w:outline", outline)
        builder.write_val("w:shadow", shadow)
        builder.write_val("w:emboss", emboss)
        builder.write_val("w:imprint", imprint)
        builder.write_val("w:noProof", noProof)
        builder.write_val("w:snapToGrid", snapToGrid)
        builder.write_val("w:vanish", vanish)
        builder.write_val("w:webHidden", webHidden)

        if isDocx:
            builder.write_element_with_attributes(
                "w:color",
                "w:val", color,
                "w:themeColor", themeColor,
                "w:themeShade", themeShade,
                "w:themeTint", themeTint)
        else:
            builder.write_val("w:color", color)

        builder.write_val("w:spacing", spacing)
        if (w is not None) and isIsoStrict:
            builder.write_val("w:w", nrxxmlbuilder.NrxXmlBuilder.percent_to_xml(int(w)))
        else:
            builder.write_val("w:w", w)
        builder.write_val("w:kern", kern)
        builder.write_val("w:position", position)
        builder.write_val("w:sz", size)
        builder.write_val("w:szCs" if isDocx else "w:sz-cs", sizeCs)
        builder.write_val("w:highlight", highlight)

        builder.write_element_with_attributes(
            "w:u",
            "w:val", underlineValue,
            "w:color", underlineColor)

        builder.write_val("w:effect", effect)
        builder.write_border("w:bdr", border)
        builder.write_shd(shading)

        if fitText is not None:
            builder.write_element_with_attributes(
                "w:fitText",
                "w:val", fitText.value,
                "w:id", fitText.id)

        builder.write_val("w:vertAlign", vertAlign)
        builder.write_val("w:rtl", rtl)
        builder.write_val("w:cs", cs)

        builder.write_val("w:em", em)

        if not isDocx:
            builder.write_element_with_attributes(
                "w:hyphen",
                "w:val", hyphen,
                "w:rule", hyphenRule)

        if (lang is not None) or (langFarEast is not None) or (langBidi is not None):
            builder.start_element("w:lang")

            if lang is not None:
                builder.write_attribute_string("w:val", lang)
            if langFarEast is not None:
                builder.write_attribute_string("w:eastAsia" if isDocx else "w:fareast", langFarEast)
            if langBidi is not None:
                builder.write_attribute_string("w:bidi", langBidi)

            builder.end_element()

        if feLayout is not None:
            NrxRunPrWriterBase.write_far_east_layout(builder, feLayout, isDocx)

        builder.write_val("w:specVanish", specVanish)

        writer.write_w_14_attributes(writer, attrs)

        if not isDocx:
            # TODO 3 Find data for wx.

            builder.write_val("wx:font", wxFont)

            builder.write_element_with_attributes(
                "wx:sym",
                "wx:font", wxSymFont,
                "wx:char", wxSymChar)

        return True