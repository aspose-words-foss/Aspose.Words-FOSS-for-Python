from __future__ import annotations
from aspose.words_foss.model.styles import styleconvertutil
from aspose.words_foss.model.text.baselinealignment import BaselineAlignment
from aspose.words_foss.model.drawing.horizontalalignment import HorizontalAlignment
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from aspose.words_foss.model.drawing.relativehorizontalposition import RelativeHorizontalPosition
from aspose.words_foss.model.drawing.relativeverticalposition import RelativeVerticalPosition
from aspose.words_foss.model.styles.styletype import StyleType
from aspose.words_foss.model.text.textboxtightwrap import TextboxTightWrap
from aspose.words_foss.model.drawing.verticalalignment import VerticalAlignment
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.rw.nrx import nrxparaenum
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.formatting import revisionattr
    from aspose.words_foss.model.document import wordutil
    from aspose.words_foss.model.text.dropcapposition import DropCapPosition
    from aspose.words_foss.rw.nrx.writer.inrxwritercontext import INrxWriterContext
    from aspose.words_foss.model.text.paragraphalignment import ParagraphAlignment
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.text.tabstopcollection import TabStopCollection
    from aspose.words_foss.model.text.textorientation import TextOrientation
    from aspose.words_foss.model.document.warningtype import WarningType
    from aspose.words_foss.model.formatting.wordattrcollection import WordAttrCollection
    from aspose.words_foss.model.drawing.wraptype import WrapType
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    nrxparaenum = _lazy_import(globals(), 'nrxparaenum', 'aspose.words_foss.rw.nrx', 'nrxparaenum')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    revisionattr = _lazy_import(globals(), 'revisionattr', 'aspose.words_foss.model.formatting', 'revisionattr')
    wordutil = _lazy_import(globals(), 'wordutil', 'aspose.words_foss.model.document', 'wordutil')
    DropCapPosition = _lazy_import(globals(), 'DropCapPosition', 'aspose.words_foss.model.text.dropcapposition', 'DropCapPosition')
    ParagraphAlignment = _lazy_import(globals(), 'ParagraphAlignment', 'aspose.words_foss.model.text.paragraphalignment', 'ParagraphAlignment')
    TextOrientation = _lazy_import(globals(), 'TextOrientation', 'aspose.words_foss.model.text.textorientation', 'TextOrientation')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')
    WrapType = _lazy_import(globals(), 'WrapType', 'aspose.words_foss.model.drawing.wraptype', 'WrapType')

__frame_pr_attributes_except_wrap: list[int] = [1440, 1450, 1310, 1430, 1430, 1500, 1490, 1330, 1320, 1292, 1290, 1302, 1300, 1520]
__min_tab: int = -31680


def clear_frame_properties_if_not_framed(attrs: WordAttrCollection) -> None:
    # If the ParaAttr.FrameWrapType attribute has the 'auto' value and the other frame attributes are null,
    # the frame is not applied and the ParaAttr.FrameWrapType attribute can be cleared.

    frame_wrap_type = attrs[paraattr.FrameWrapType]
    if frame_wrap_type is None or WrapType(frame_wrap_type) != WrapType.Inline:
        return

    for key in __frame_pr_attributes_except_wrap:
        if attrs[key] is not None:
            return

    attrs.remove(paraattr.FrameWrapType)


def write(paraPr: ParaPr, writer: INrxWriterContext) -> None:
    if write_start(paraPr, writer):
        writer.builder.end_element()  # w:pPr


def write_props(attrs: WordAttrCollection, doWriteParaPrStart: bool, writer: INrxWriterContext, isFormattingRevision: bool) -> bool:
    # WORDSNET-27683 The customer asked not to write a framePr element, if it can be omitted, i.e. if a frame is
    # not applied.
    clear_frame_properties_if_not_framed(attrs)

    isDocx = writer.is_docx
    isIsoStrict = isDocx and (writer.compliance == OoxmlComplianceCore.IsoStrict)
    builder = writer.builder

    # Use counter to determine if there are any properties that need to be written in w:pPr declaration.
    # That is used to avoid writing empty w:pPr declarations.
    # Checking paraPr.Count does not help here because there can be attributes that should not be written in WordML.
    writableAttributesCounter = 0

    styleId = None
    keepNext = None
    keepLines = None
    pageBreakBefore = None

    frameDropCap = None
    frameLines = None
    frameW = None
    frameH = None
    frameVSpace = None
    frameHSpace = None
    frameWrap = None
    frameHAnchor = None
    frameVAnchor = None
    frameX = None
    frameXAlign = None
    frameY = None
    frameYAlign = None
    frameHRule = None
    frameAnchorLock = None

    widowControl = None

    listId = None
    listLevel = None

    supressLineNumbers = None

    bdrTop = None
    bdrLeft = None
    bdrBottom = None
    bdrRight = None
    bdrBetween = None
    bdrBar = None

    shading = None

    tabStops = None

    suppressAutoHyphens = None
    kinsoku = None
    wordWrap = None
    overflowPunct = None
    topLinePunct = None
    autoSpaceDE = None
    autoSpaceDN = None
    bidi = None
    adjustRightInd = None
    snapToGrid = None

    spacingBefore = None
    spacingBeforeLines = None
    spacingBeforeAutospacing = None
    spacingAfter = None
    spacingAfterLines = None
    spacingAfterAutospacing = None
    spacingLine = None
    spacingLineRule = None

    mirrorIndents = None
    indLeft = None
    indRight = None
    indHanging = None
    indFirstLine = None

    indLeftChars = None
    indRightChars = None
    indHangingChars = None
    indFirstLineChars = None

    contextualSpacing = None
    suppressOverlap = None
    jc = None
    textDirection = None
    textAlignment = None
    outlineLvl = None

    divId = None
    tightWrap = None
    collapsed = None

    numberRevision = None

    # This is the main loop to collect the properties.
    for k in range(attrs.count):
        key = attrs.get_key(k)
        value = attrs.get_by_index(k)
        writableAttributesCounter += 1

        if key == paraattr.Istd:
            istd = int(value)
            # pStyle
            if istd != 0 and wordutil.is_valid_istd(istd):
                styleId = writer.get_style_id(istd)
            else:
                # We need to set it explicitly here to combine paraPr revisions correctly.
                styleId = None
                writableAttributesCounter -= 1

            if styleId is not None:
                style = writer.document.styles.get_by_istd(istd, False)

                # List style references are not written.
                # Also style references are not written inside numbering and style definitions.
                if style.type_ == StyleType.List or builder.is_styles_builder:
                    styleId = None
                    writableAttributesCounter -= 1
        elif key == paraattr.TextboxTightWrap:
            tightWrap = nrxparaenum.textbox_tight_wrap_to_xml(TextboxTightWrap(value))
        elif key == paraattr.HtmlBlockId:
            divId = value
        elif key == paraattr.KeepWithNext:
            keepNext = value
        elif key == paraattr.KeepTogether:
            keepLines = value
        elif key == paraattr.PageBreakBefore:
            pageBreakBefore = value
        elif key == paraattr.DropCapPosition:
            frameDropCap = nrxparaenum.drop_cap_position_to_xml(DropCapPosition(value))
        elif key == paraattr.DropCapLinesToDrop:
            frameLines = value
        elif key == paraattr.FrameWidth:
            frameW = value
        elif key == paraattr.FrameHorizontalDistanceFromText:
            frameHSpace = value
        elif key == paraattr.FrameVerticalDistanceFromText:
            frameVSpace = value
        elif key == paraattr.FrameWrapType:
            frameWrap = nrxparaenum.text_frame_wrap_type_to_xml(WrapType(value), isDocx)
        elif key == paraattr.FrameRelativeHorizontalPosition:
            frameHAnchor = nrxparaenum.relative_horizontal_position_to_xml(RelativeHorizontalPosition(value))
        elif key == paraattr.FrameRelativeVerticalPosition:
            frameVAnchor = nrxparaenum.relative_vertical_position_to_xml(RelativeVerticalPosition(value))
        elif key == paraattr.FrameLeft:
            frameX = None if (value is not None and int(value) == 0) else value
        elif key == paraattr.FrameHorizontalAlignment:
            frameXAlign = nrxparaenum.horizontal_alignment_to_xml(HorizontalAlignment(value))
        elif key == paraattr.FrameTop:
            frameY = None if (value is not None and int(value) == 0) else value
        elif key == paraattr.FrameVerticalAlignment:
            frameYAlign = nrxparaenum.vertical_alignment_to_xml(VerticalAlignment(value))
        elif key == paraattr.FrameHeight:
            height = value
            frameHRule = nrxparaenum.height_rule_to_xml(height.rule, isDocx)
            frameH = height.value
        elif key == paraattr.FrameLockAnchor:
            frameAnchorLock = value
        elif key == paraattr.WidowControl:
            widowControl = value
        elif key == paraattr.ListId:
            listId = value
        elif key == paraattr.ListLevel:
            listLevel = value
        elif key == paraattr.SuppressLineNumbers:
            supressLineNumbers = value
        elif key == paraattr.BorderBar:
            bdrBar = value
            if bdrBar.is_inherited:
                writableAttributesCounter -= 1
        elif key == paraattr.BorderBetween:
            bdrBetween = value
            if bdrBetween.is_inherited:
                writableAttributesCounter -= 1
        elif key == paraattr.BorderBottom:
            bdrBottom = value
            if bdrBottom.is_inherited:
                writableAttributesCounter -= 1
        elif key == paraattr.BorderLeft:
            bdrLeft = value
            if bdrLeft.is_inherited:
                writableAttributesCounter -= 1
        elif key == paraattr.BorderRight:
            bdrRight = value
            if bdrRight.is_inherited:
                writableAttributesCounter -= 1
        elif key == paraattr.BorderTop:
            bdrTop = value
            if bdrTop.is_inherited:
                writableAttributesCounter -= 1
        elif key == paraattr.Shading:
            shading = value
            if shading.is_inherited:
                writableAttributesCounter -= 1
        elif key == paraattr.TabStops:
            tabStops = value
        elif key == paraattr.SuppressAutoHyphens:
            suppressAutoHyphens = value
        elif key == paraattr.FarEastLineBreakControl:
            kinsoku = value
        elif key == paraattr.WordWrap:
            wordWrap = value
        elif key == paraattr.HangingPunctuation:
            overflowPunct = value
        elif key == paraattr.TopLinePunctuation:
            topLinePunct = value
        elif key == paraattr.AddSpaceBetweenFarEastAndAlpha:
            autoSpaceDE = value
        elif key == paraattr.AddSpaceBetweenFarEastAndDigit:
            autoSpaceDN = value
        elif key == paraattr.Bidi:
            bidi = value
        elif key == paraattr.AutoAdjustRightIndent:
            adjustRightInd = value
        elif key == paraattr.SnapToGrid:
            snapToGrid = value
        elif key == paraattr.SpaceAfter:
            spacingAfter = value
        elif key == paraattr.SpaceAfterUnits:
            spacingAfterLines = value
        elif key == paraattr.SpaceAfterAuto:
            spacingAfterAutospacing = value
        elif key == paraattr.SpaceBefore:
            spacingBefore = value
        elif key == paraattr.SpaceBeforeUnits:
            spacingBeforeLines = value
        elif key == paraattr.SpaceBeforeAuto:
            spacingBeforeAutospacing = value
        elif key == paraattr.LineSpacing:
            lineSpacing = value
            spacingLine = lineSpacing.value
            spacingLineRule = nrxparaenum.line_spacing_rule_to_xml(lineSpacing.rule, isDocx)
        elif key == paraattr.MirrorIndents:
            mirrorIndents = value
        elif key == paraattr.FirstLineIndent:
            # if this attribute is negative then it shall be written as "w:hanging",
            # otherwise as "w:first-line"
            if int(value) < 0:
                indHanging = -int(value)
            else:
                indFirstLine = value
        elif key == paraattr.LeftIndent:
            indLeft = value
        elif key == paraattr.RightIndent:
            indRight = value
        elif key == paraattr.FirstLineIndentUnits:
            # if this attribute is negative then it shall be written as "w:hanging",
            # otherwise as "w:first-line"
            if int(value) < 0:
                indHangingChars = -int(value)
            else:
                indFirstLineChars = value
        elif key == paraattr.LeftIndentUnits:
            indLeftChars = value
        elif key == paraattr.RightIndentUnits:
            indRightChars = value
        elif key == paraattr.NoSpaceBetweenSameStyle:
            contextualSpacing = value
        elif key == paraattr.FrameSuppressOverlap:
            suppressOverlap = value
        elif key == paraattr.Alignment:
            jc = nrxparaenum.paragraph_alignment_to_xml(ParagraphAlignment(value), isDocx, writer.compliance)
        elif key == paraattr.FrameTextOrientation:
            textDirection = styleconvertutil.text_orientation_to_xml(TextOrientation(value), isDocx, writer.compliance)
        elif key == paraattr.BaselineAlignment:
            textAlignment = nrxparaenum.baseline_alignment_to_xml(BaselineAlignment(value))
        elif key == paraattr.OutlineLevel:
            outlineLvl = int(value)
        elif key == paraattr.Collapsed:
            collapsed = bool(value)
        elif key == revisionattr.NumberRevision:
            # Write number revision only if we are not writing a formatting revision right now.
            if not isFormattingRevision:
                numberRevision = value
                if not numberRevision.is_active:
                    numberRevision = None
                    writableAttributesCounter -= 1
        else:
            # RevisionAttr.FormatRevision is written elsewhere; any other key is not written in WordML.
            writableAttributesCounter -= 1

    if writableAttributesCounter == 0:
        return False

    if doWriteParaPrStart:
        builder.start_element("w:pPr")

    builder.write_val("w:pStyle", styleId)
    builder.write_val("w:textboxTightWrap", tightWrap)
    builder.write_val("w:divId", divId)
    builder.write_val("w:keepNext", keepNext)
    builder.write_val("w:keepLines", keepLines)
    builder.write_val("w:pageBreakBefore", pageBreakBefore)

    builder.write_element_with_attributes(
        "w:framePr",
        "w:dropCap" if isDocx else "w:drop-cap", frameDropCap,
        "w:lines", frameLines,
        "w:w", frameW,
        "w:h", frameH,
        "w:hRule" if isDocx else "w:h-rule", frameHRule,
        "w:hSpace" if isDocx else "w:hspace", frameHSpace,
        "w:vSpace" if isDocx else "w:vspace", frameVSpace,
        "w:wrap", frameWrap,
        "w:vAnchor" if isDocx else "w:vanchor", frameVAnchor,
        "w:hAnchor" if isDocx else "w:hanchor", frameHAnchor,
        "w:x", frameX,
        "w:xAlign" if isDocx else "w:x-align", frameXAlign,
        "w:y", frameY,
        "w:yAlign" if isDocx else "w:y-align", frameYAlign,
        "w:anchorLock" if isDocx else "w:anchor-lock", frameAnchorLock)

    builder.write_val("w:widowControl", widowControl)

    hasListLevel = listLevel is not None
    hasListId = listId is not None
    # AS ListLabelString and ListLabelFontName are not used for DOCX as list properties.
    listLabelString = None if isDocx else writer.current_paragraph_list_label_string
    listLabelFontName = None if isDocx else writer.current_paragraph_list_label_font_name
    hasNumberRevision = (numberRevision is not None) and (numberRevision.is_active)

    # We write w:listPr element if we are going to write at least one of these.
    # AS The case is possible when (hasListId == false) but (listLabelString != null) or (listLabelFontName != null)
    # if the paragraph inherits list item property.
    if hasListLevel or hasListId or hasNumberRevision or (listLabelString is not None) or (listLabelFontName is not None):
        builder.start_element("w:numPr" if isDocx else "w:listPr")

        if hasListLevel:
            builder.write_val("w:ilvl", listLevel)

        if hasListId:
            builder.write_val("w:numId" if isDocx else "w:ilfo", listId)

        if listLabelString is not None:
            builder.write_val("wx:t", listLabelString)

        if listLabelFontName is not None:
            builder.write_val("wx:font", listLabelFontName)

        if hasNumberRevision:
            builder.write_revision(numberRevision, writer.get_next_annotation_id())

        builder.end_element()  # w:listPr

    # Funny that in WordML it was called "supressLineNumbers" (with one p).
    # "Suppress" is actually the right spelling for this word.
    builder.write_val("w:suppressLineNumbers" if isDocx else "w:supressLineNumbers", supressLineNumbers)

    builder.write_borders(
        "w:pBdr",
        "w:top", bdrTop,
        "w:left", bdrLeft,
        "w:bottom", bdrBottom,
        "w:right", bdrRight,
        "w:between", bdrBetween,
        "w:bar", bdrBar)

    builder.write_shd(shading)

    write_tabs(tabStops, writer)

    builder.write_val("w:suppressAutoHyphens", suppressAutoHyphens)
    builder.write_val("w:kinsoku", kinsoku)
    builder.write_val("w:wordWrap", wordWrap)
    builder.write_val("w:overflowPunct", overflowPunct)
    builder.write_val("w:topLinePunct", topLinePunct)
    builder.write_val("w:autoSpaceDE", autoSpaceDE)
    builder.write_val("w:autoSpaceDN", autoSpaceDN)
    builder.write_val("w:bidi", bidi)
    builder.write_val("w:adjustRightInd", adjustRightInd)
    builder.write_val("w:snapToGrid", snapToGrid)

    # Word writes either "w:before", "w:after" or "w:before-lines", "w:after-lines" attributes.
    # I don't know how to decide which one should be written, so I will always write "w:before", "w:after".
    builder.write_element_with_attributes(
        "w:spacing",
        "w:before", spacingBefore,
        "w:beforeLines" if isDocx else "w:before-lines", spacingBeforeLines,
        "w:beforeAutospacing" if isDocx else "w:before-autospacing", spacingBeforeAutospacing,
        "w:after", spacingAfter,
        "w:afterLines" if isDocx else "w:after-lines", spacingAfterLines,
        "w:afterAutospacing" if isDocx else "w:after-autospacing", spacingAfterAutospacing,
        "w:line", spacingLine,
        "w:lineRule" if isDocx else "w:line-rule", spacingLineRule)

    # Word writes either "w:left", "w:right", "w:hanging", "w:first-line" or "w:left-chars", "w:right-chars", "w:hanging-chars", "w:first-line-chars" attributes.
    # I don't know how to decide which one should be written, so I will always write "w:left", "w:right", "w:hanging", "w:first-line".
    builder.write_element_with_attributes(
        "w:ind",
        "w:start" if isIsoStrict else "w:left", indLeft,
        "w:end" if isIsoStrict else "w:right", indRight,
        "w:hanging", indHanging,
        "w:firstLine" if isDocx else "w:first-line", indFirstLine,
        # line/char
        "w:leftChars" if isDocx else "w:left-chars", indLeftChars,
        "w:rightChars" if isDocx else "w:right-chars", indRightChars,
        "w:hangingChars" if isDocx else "w:hanging-chars", indHangingChars,
        "w:firstLineChars" if isDocx else "w:first-line-chars", indFirstLineChars)

    builder.write_val("w:contextualSpacing", contextualSpacing)
    builder.write_val("w:suppressOverlap", suppressOverlap)
    builder.write_val("w:jc", jc)
    builder.write_val("w:textDirection", textDirection)
    builder.write_val("w:textAlignment", textAlignment)
    builder.write_val("w:outlineLvl", outlineLvl)

    # andrnosk: MirrorIndents is not supported in WordML.
    if isDocx:
        builder.write_val("w:mirrorIndents", mirrorIndents)
    elif mirrorIndents is not None:
        writer.warn(WarningType.MinorFormattingLoss, "MirrorIndents is not supported in WordML.")

    # Collapsed is not supported in WordML.
    if collapsed is not None and collapsed and isDocx and (writer.compliance != OoxmlComplianceCore.Ecma376):
        builder.write_empty_element("w15:collapsed")

    return True


def write_start(paraPr: ParaPr, writer: INrxWriterContext) -> bool:
    if paraPr is None or paraPr.count == 0:
        return False

    builder = writer.builder

    if paraPr.format_revision is not None:
        # "w:pPr" is written because format revision is present in paragraph properties.
        builder.start_element("w:pPr")

        # Calculate and write the AfterChanges attribute collection.
        afterChanges = attrcollectionextension.clone(paraPr)
        afterChanges.accept_format_revision()
        write_props(afterChanges, False, writer, False)

        # Write the BeforeChanges attribute collection.
        builder.write_revision_start(paraPr.format_revision, "w:pPrChange", writer.get_next_annotation_id())
        builder.start_element("w:pPr")
        write_props(paraPr, False, writer, True)
        builder.end_element("w:pPr")
        builder.write_revision_end()  # w:pPrChange

        # If format revision is present in paragraph properties then for sure "w:pPr" was written.
        return True
    else:
        # This is normal course, no revisions.
        return write_props(paraPr, True, writer, False)


def write_tabs(tabs: TabStopCollection, writer: INrxWriterContext) -> None:
    if tabs is None or tabs.count == 0:
        return

    builder = writer.builder
    builder.start_element("w:tabs")

    for i in range(tabs.count):
        tabStop = tabs[i]
        leader = nrxparaenum.tab_leader_to_xml(tabStop.leader, writer.is_docx)
        pos = max(tabStop.position_twips, __min_tab)

        builder.write_element_with_attributes(
            "w:tab",
            "w:val", nrxparaenum.tab_alignment_to_xml(
                tabStop.alignment, writer.is_docx,
                writer.compliance == OoxmlComplianceCore.IsoStrict),
            # do not write w:leader if its value is 'none'
            "w:leader", (leader if leader != "none" else None),
            "w:pos", pos)

    builder.end_element()  # w:tabs