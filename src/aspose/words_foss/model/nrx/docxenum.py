from __future__ import annotations
from aspose.words_foss.model.nrx.docxenum_partial_part_1 import content_type_to_extension, doc_part_behavior_to_docx, docx_to_doc_part_behavior, docx_to_font_family, docx_to_footnote_separator_type, docx_to_line_style, docx_to_number_style, docx_to_style_type, docx_to_text_form_field_type, font_family_to_docx, footnote_separator_type_to_docx, ligature_to_xml, line_style_to_docx, num_form_to_xml, num_spacing_to_xml, number_style_to_docx, style_type_to_docx, stylistic_sets_to_xml, text_form_field_type_to_docx, xml_to_ligature, xml_to_num_form, xml_to_num_spacing, xml_to_stylistic_sets
from aspose.words_foss.model.nrx.docxenum_partial_part_2 import absolute_position_tab_alignment_to_docx, absolute_position_tab_leader_char_to_docx, absolute_position_tab_positioning_base_to_docx, calendar_type_to_docx, contact_identity_provider_to_docx, doc_part_gallery_to_docx, doc_part_type_to_docx, docx_to_absolute_position_tab_alignment, docx_to_absolute_position_tab_leader_char, docx_to_absolute_position_tab_positioning_base, docx_to_caledar_type, docx_to_contact_identity_provider, docx_to_doc_part_gallery, docx_to_doc_part_type, docx_to_math_base_justification, docx_to_math_delimiter_shape, docx_to_math_fraction_type, docx_to_math_justification, docx_to_math_limit_location, docx_to_math_position_type, docx_to_math_script_type, docx_to_math_style_type, docx_to_math_vertical_justification_type, docx_to_sdt_appearance, docx_to_sdt_date_storage_format, docx_to_sdt_lock_type, docx_to_task_pane_dock_state, docx_to_web_extension_binding_type, docx_to_web_extension_store_type, math_base_justification_to_docx, math_delimiter_shape_to_docx, math_fraction_type_to_docx, math_justification_to_docx, math_limit_location_to_docx, math_position_type_to_docx, math_script_type_to_docx, math_style_type_to_docx, math_vertical_justification_type_to_docx, sdt_appearance_to_docx, sdt_date_storage_format_to_docx, sdt_lock_type_to_docx, task_pane_dock_state_to_docx, web_extension_binding_type_to_docx, web_extension_store_type_to_docx
from aspose.foundation.collections.bidirectionalmaps.stringtointbidirectionalmap import StringToIntBidirectionalMap
from aspose.words_foss.model.styles.styletype import StyleType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text.absolutepositiontabalignment import AbsolutePositionTabAlignment
    from aspose.words_foss.model.text.absolutepositiontableaderchar import AbsolutePositionTabLeaderChar
    from aspose.words_foss.model.text.absolutepositiontabpositioningbase import AbsolutePositionTabPositioningBase
    from aspose.words_foss.model.buildingblocks.buildingblockbehavior import BuildingBlockBehavior
    from aspose.words_foss.model.buildingblocks.buildingblocktype import BuildingBlockType
    from aspose.words_foss.model.document.contactidentityprovider import ContactIdentityProvider
    from aspose.words_foss.model.fonts.fontfamily import FontFamily
    from aspose.words_foss.model.footnotes.footnoteseparatortype import FootnoteSeparatorType
    from aspose.words_foss.model.math.mathdelimitershape import MathDelimiterShape
    from aspose.words_foss.model.math.mathfractiontype import MathFractionType
    from aspose.words_foss.model.math.mathlimitlocation import MathLimitLocation
    from aspose.words_foss.model.math.mathposition import MathPosition
    from aspose.words_foss.model.math.mathscript import MathScript
    from aspose.words_foss.model.math.mathstyle import MathStyle
    from aspose.words_foss.model.math.mathverticaljustification import MathVerticalJustification
    from aspose.words_foss.model.math.officemathjustification import OfficeMathJustification
    from aspose.words_foss.model.borders.pageborderart import PageBorderArt
    from aspose.words_foss.model.markup.sdt.sdtappearance import SdtAppearance
    from aspose.words_foss.model.markup.sdt.sdtcalendartype import SdtCalendarType
    from aspose.words_foss.model.markup.sdt.sdtdatestorageformat import SdtDateStorageFormat
    from aspose.words_foss.model.markup.sdt.sdtlocktype import SdtLockType
    from aspose.words_foss.model.webextensions.enums.taskpanedockstate import TaskPaneDockState
    from aspose.words_foss.model.webextensions.enums.webextensionbindingtype import WebExtensionBindingType
    from aspose.words_foss.model.webextensions.enums.webextensionstoretype import WebExtensionStoreType
else:
    AbsolutePositionTabAlignment = _lazy_import(globals(), 'AbsolutePositionTabAlignment', 'aspose.words_foss.model.text.absolutepositiontabalignment', 'AbsolutePositionTabAlignment')
    AbsolutePositionTabLeaderChar = _lazy_import(globals(), 'AbsolutePositionTabLeaderChar', 'aspose.words_foss.model.text.absolutepositiontableaderchar', 'AbsolutePositionTabLeaderChar')
    AbsolutePositionTabPositioningBase = _lazy_import(globals(), 'AbsolutePositionTabPositioningBase', 'aspose.words_foss.model.text.absolutepositiontabpositioningbase', 'AbsolutePositionTabPositioningBase')
    BuildingBlockBehavior = _lazy_import(globals(), 'BuildingBlockBehavior', 'aspose.words_foss.model.buildingblocks.buildingblockbehavior', 'BuildingBlockBehavior')
    BuildingBlockType = _lazy_import(globals(), 'BuildingBlockType', 'aspose.words_foss.model.buildingblocks.buildingblocktype', 'BuildingBlockType')
    ContactIdentityProvider = _lazy_import(globals(), 'ContactIdentityProvider', 'aspose.words_foss.model.document.contactidentityprovider', 'ContactIdentityProvider')
    FontFamily = _lazy_import(globals(), 'FontFamily', 'aspose.words_foss.model.fonts.fontfamily', 'FontFamily')
    FootnoteSeparatorType = _lazy_import(globals(), 'FootnoteSeparatorType', 'aspose.words_foss.model.footnotes.footnoteseparatortype', 'FootnoteSeparatorType')
    MathDelimiterShape = _lazy_import(globals(), 'MathDelimiterShape', 'aspose.words_foss.model.math.mathdelimitershape', 'MathDelimiterShape')
    MathFractionType = _lazy_import(globals(), 'MathFractionType', 'aspose.words_foss.model.math.mathfractiontype', 'MathFractionType')
    MathLimitLocation = _lazy_import(globals(), 'MathLimitLocation', 'aspose.words_foss.model.math.mathlimitlocation', 'MathLimitLocation')
    MathPosition = _lazy_import(globals(), 'MathPosition', 'aspose.words_foss.model.math.mathposition', 'MathPosition')
    MathScript = _lazy_import(globals(), 'MathScript', 'aspose.words_foss.model.math.mathscript', 'MathScript')
    MathStyle = _lazy_import(globals(), 'MathStyle', 'aspose.words_foss.model.math.mathstyle', 'MathStyle')
    MathVerticalJustification = _lazy_import(globals(), 'MathVerticalJustification', 'aspose.words_foss.model.math.mathverticaljustification', 'MathVerticalJustification')
    OfficeMathJustification = _lazy_import(globals(), 'OfficeMathJustification', 'aspose.words_foss.model.math.officemathjustification', 'OfficeMathJustification')
    PageBorderArt = _lazy_import(globals(), 'PageBorderArt', 'aspose.words_foss.model.borders.pageborderart', 'PageBorderArt')
    SdtAppearance = _lazy_import(globals(), 'SdtAppearance', 'aspose.words_foss.model.markup.sdt.sdtappearance', 'SdtAppearance')
    SdtCalendarType = _lazy_import(globals(), 'SdtCalendarType', 'aspose.words_foss.model.markup.sdt.sdtcalendartype', 'SdtCalendarType')
    SdtDateStorageFormat = _lazy_import(globals(), 'SdtDateStorageFormat', 'aspose.words_foss.model.markup.sdt.sdtdatestorageformat', 'SdtDateStorageFormat')
    SdtLockType = _lazy_import(globals(), 'SdtLockType', 'aspose.words_foss.model.markup.sdt.sdtlocktype', 'SdtLockType')
    TaskPaneDockState = _lazy_import(globals(), 'TaskPaneDockState', 'aspose.words_foss.model.webextensions.enums.taskpanedockstate', 'TaskPaneDockState')
    WebExtensionBindingType = _lazy_import(globals(), 'WebExtensionBindingType', 'aspose.words_foss.model.webextensions.enums.webextensionbindingtype', 'WebExtensionBindingType')
    WebExtensionStoreType = _lazy_import(globals(), 'WebExtensionStoreType', 'aspose.words_foss.model.webextensions.enums.webextensionstoretype', 'WebExtensionStoreType')

__static_init_1_arg_1: list[int] = [0, 1, 2, 3, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27]
__static_init_1_arg_0: list[str] = [
    'none', 'single', 'thick', 'double', 'dotted', 'dashed', 'dotDash', 'dotDotDash', 'triple',
    'thinThickSmallGap', 'thickThinSmallGap', 'thinThickThinSmallGap', 'thinThickMediumGap',
    'thickThinMediumGap', 'thinThickThinMediumGap', 'thinThickLargeGap', 'thickThinLargeGap',
    'thinThickThinLargeGap', 'wave', 'doubleWave', 'dashSmallGap', 'dashDotStroked', 'threeDEmboss',
    'threeDEngrave', 'outset', 'inset',
]
__static_init_2_arg_1: list[int] = [
    64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87,
    88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108,
    109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127,
    128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146,
    147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 157, 158, 159, 160, 161, 162, 163, 164, 165,
    166, 167, 168, 169, 170, 171, 172, 173, 174, 175, 176, 178, 177, 179, 180, 181, 182, 183, 184,
    185, 186, 187, 188, 189, 190, 191, 192, 193, 194, 195, 196, 197, 198, 199, 200, 201, 202, 203,
    204, 205, 206, 207, 208, 209, 210, 211, 212, 213, 214, 215, 216, 217, 218, 219, 220, 221, 222,
    223, 224, 225, 226, 227, 228, 229, 230, 231, 232, 233, 234,
]
__static_init_2_arg_0: list[str] = [
    'apples', 'archedScallops', 'babyPacifier', 'babyRattle', 'balloons3Colors', 'balloonsHotAir',
    'basicBlackDashes', 'basicBlackDots', 'basicBlackSquares', 'basicThinLines', 'basicWhiteDashes',
    'basicWhiteDots', 'basicWhiteSquares', 'basicWideInline', 'basicWideMidline',
    'basicWideOutline', 'bats', 'birds', 'birdsFlight', 'cabins', 'cakeSlice', 'candyCorn',
    'celticKnotwork', 'certificateBanner', 'chainLink', 'champagneBottle', 'checkedBarBlack',
    'checkedBarColor', 'checkered', 'christmasTree', 'circlesLines', 'circlesRectangles',
    'classicalWave', 'clocks', 'compass', 'confetti', 'confettiGrays', 'confettiOutline',
    'confettiStreamers', 'confettiWhite', 'cornerTriangles', 'couponCutoutDashes',
    'couponCutoutDots', 'crazyMaze', 'creaturesButterfly', 'creaturesFish', 'creaturesInsects',
    'creaturesLadyBug', 'crossStitch', 'cup', 'decoArch', 'decoArchColor', 'decoBlocks',
    'diamondsGray', 'doubleD', 'doubleDiamonds', 'earth1', 'earth2', 'eclipsingSquares1',
    'eclipsingSquares2', 'eggsBlack', 'fans', 'film', 'firecrackers', 'flowersBlockPrint',
    'flowersDaisies', 'flowersModern1', 'flowersModern2', 'flowersPansy', 'flowersRedRose',
    'flowersRoses', 'flowersTeacup', 'flowersTiny', 'gems', 'gingerbreadMan', 'gradient',
    'handmade1', 'handmade2', 'heartBalloon', 'heartGray', 'hearts', 'heebieJeebies', 'holly',
    'houseFunky', 'hypnotic', 'iceCreamCones', 'lightBulb', 'lightning1', 'lightning2', 'mapPins',
    'mapleLeaf', 'mapleMuffins', 'marquee', 'marqueeToothed', 'moons', 'mosaic', 'musicNotes',
    'northwest', 'ovals', 'packages', 'palmsBlack', 'palmsColor', 'paperClips', 'papyrus',
    'partyFavor', 'partyGlass', 'pencils', 'people', 'peopleWaving', 'peopleHats', 'poinsettias',
    'postageStamp', 'pumpkin1', 'pushPinNote1', 'pushPinNote2', 'pyramids', 'pyramidsAbove',
    'quadrants', 'rings', 'safari', 'sawtooth', 'sawtoothGray', 'scaredCat', 'seattle',
    'shadowedSquares', 'sharksTeeth', 'shorebirdTracks', 'skyrocket', 'snowflakeFancy',
    'snowflakes', 'sombrero', 'southwest', 'stars', 'starsTop', 'stars3d', 'starsBlack',
    'starsShadowed', 'sun', 'swirligig', 'tornPaper', 'tornPaperBlack', 'trees', 'triangleParty',
    'triangles', 'tribal1', 'tribal2', 'tribal3', 'tribal4', 'tribal5', 'tribal6', 'twistedLines1',
    'twistedLines2', 'vine', 'waveline', 'weavingAngles', 'weavingBraid', 'weavingRibbon',
    'weavingStrips', 'whiteFlowers', 'woodwork', 'xIllusions', 'zanyTriangles', 'zigZag',
    'zigZagStitch', 'earth3', 'triangle1', 'triangle2', 'triangleCircle1', 'triangleCircle2',
    'shapes1', 'shapes2',
]
__static_init_3_arg_1: list[int] = [
    0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25,
    26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 41, 42, 43, 44, 56, 58, 59, 255, 57, 45,
    47, 46, 48, 49, 50, 51, 52, 53, 54, 55, 65280,
]
__static_init_3_arg_0: list[str] = [
    'decimal', 'upperRoman', 'lowerRoman', 'upperLetter', 'lowerLetter', 'ordinal', 'cardinalText',
    'ordinalText', 'hex', 'chicago', 'ideographDigital', 'japaneseCounting', 'aiueo', 'iroha',
    'decimalFullWidth', 'decimalHalfWidth', 'japaneseLegal', 'japaneseDigitalTenThousand',
    'decimalEnclosedCircle', 'decimalFullWidth2', 'aiueoFullWidth', 'irohaFullWidth', 'decimalZero',
    'bullet', 'ganada', 'chosung', 'decimalEnclosedFullstop', 'decimalEnclosedParen',
    'decimalEnclosedCircleChinese', 'ideographEnclosedCircle', 'ideographTraditional',
    'ideographZodiac', 'ideographZodiacTraditional', 'taiwaneseCounting',
    'ideographLegalTraditional', 'taiwaneseCountingThousand', 'taiwaneseDigital', 'chineseCounting',
    'chineseLegalSimplified', 'chineseCountingThousand', 'koreanDigital', 'koreanCounting',
    'koreanLegal', 'koreanDigital2', 'vietnameseCounting', 'russianLower', 'russianUpper', 'none',
    'numberInDash', 'hebrew1', 'hebrew2', 'arabicAlpha', 'arabicAbjad', 'hindiVowels',
    'hindiConsonants', 'hindiNumbers', 'hindiCounting', 'thaiLetters', 'thaiNumbers',
    'thaiCounting', 'custom',
]
__static_init_4_arg_1: list[int] = [
    0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25,
    26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37,
]
__static_init_4_arg_0: list[str] = [
    'any', 'autoTxt', 'bib', 'coverPg', 'custAutoTxt', 'custBib', 'custCoverPg', 'custEq',
    'custFtrs', 'custHdrs', 'custom1', 'custom2', 'custom3', 'custom4', 'custom5', 'custPgNum',
    'custPgNumB', 'custPgNumMargins', 'custPgNumT', 'custQuickParts', 'custTblOfContents',
    'custTbls', 'custTxtBox', 'custWatermarks', 'default', 'docParts', 'eq', 'ftrs', 'hdrs',
    'pgNum', 'pgNumB', 'pgNumMargins', 'pgNumT', 'placeholder', 'tblOfContents', 'tbls', 'txtBox',
    'watermarks',
]
__number_style_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__font_family_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__line_style_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__style_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__footnote_separator_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__endnote_separator_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__doc_part_behavior_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__doc_part_gallery_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__doc_part_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__calendar_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__sdt_lock_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__sdt_date_storage_format_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__sdt_appearance_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__math_justification_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__math_script_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__math_style_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__math_position_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__math_delimiter_shape_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__math_vertical_justification_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__math_fraction_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__math_limit_location_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__absolute_position_tab_alignment_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__absolute_position_tab_relative_to_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__absolute_position_tab_leader_char_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__contact_identity_provider_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__task_pane_dock_state_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__web_extension_store_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__web_extension_binding_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()


def _static_init() -> None:
    # It seems that all border styles that are available via Borders and Shading menu in MS Word 2003 are here.
    for table_index in range(len(__static_init_1_arg_0)):
        __line_style_map.add_entry(__static_init_1_arg_0[table_index], __static_init_1_arg_1[table_index])
    # page border art
    for table_index in range(len(__static_init_2_arg_0)):
        __line_style_map.add_entry(__static_init_2_arg_0[table_index], __static_init_2_arg_1[table_index])
    __line_style_map.add_entry("custom", int(PageBorderArt.Custom))

    for table_index in range(len(__static_init_3_arg_0)):
        __number_style_map.add_entry(__static_init_3_arg_0[table_index], __static_init_3_arg_1[table_index])

    __style_type_map.add_entry("paragraph", int(StyleType.Paragraph))
    __style_type_map.add_entry("character", int(StyleType.Character))
    __style_type_map.add_entry("table", int(StyleType.Table))
    __style_type_map.add_entry("numbering", int(StyleType.List))

    __font_family_map.add_entry("auto", int(FontFamily.Auto))
    __font_family_map.add_entry("decorative", int(FontFamily.Decorative))
    __font_family_map.add_entry("modern", int(FontFamily.Modern))
    __font_family_map.add_entry("roman", int(FontFamily.Roman))
    __font_family_map.add_entry("script", int(FontFamily.Script))
    __font_family_map.add_entry("swiss", int(FontFamily.Swiss))

    __footnote_separator_type_map.add_entry("normal", -1)  # FootnoteSeparatorType.Normal.
    __footnote_separator_type_map.add_entry("separator", int(FootnoteSeparatorType.FootnoteSeparator))
    __footnote_separator_type_map.add_entry("continuationSeparator", int(FootnoteSeparatorType.FootnoteContinuationSeparator))
    __footnote_separator_type_map.add_entry("continuationNotice", int(FootnoteSeparatorType.FootnoteContinuationNotice))

    __endnote_separator_type_map.add_entry("normal", -1)  # FootnoteSeparatorType.Normal.
    __endnote_separator_type_map.add_entry("separator", int(FootnoteSeparatorType.EndnoteSeparator))
    __endnote_separator_type_map.add_entry("continuationSeparator", int(FootnoteSeparatorType.EndnoteContinuationSeparator))
    __endnote_separator_type_map.add_entry("continuationNotice", int(FootnoteSeparatorType.EndnoteContinuationNotice))

    __doc_part_behavior_map.add_entry("content", int(BuildingBlockBehavior.Content))
    __doc_part_behavior_map.add_entry("p", int(BuildingBlockBehavior.Paragraph))
    __doc_part_behavior_map.add_entry("pg", int(BuildingBlockBehavior.Page))

    for table_index in range(len(__static_init_4_arg_0)):
        __doc_part_gallery_map.add_entry(__static_init_4_arg_0[table_index], __static_init_4_arg_1[table_index])

    __doc_part_type_map.add_entry("autoExp", int(BuildingBlockType.AutomaticallyReplaceNameWithContent))
    __doc_part_type_map.add_entry("bbPlcHdr", int(BuildingBlockType.StructuredDocumentTagPlaceholderText))
    __doc_part_type_map.add_entry("formFld", int(BuildingBlockType.FormFieldHelpText))
    __doc_part_type_map.add_entry("none", int(BuildingBlockType.None_))
    __doc_part_type_map.add_entry("normal", int(BuildingBlockType.Normal))
    __doc_part_type_map.add_entry("speller", int(BuildingBlockType.AutoCorrect))
    __doc_part_type_map.add_entry("toolbar", int(BuildingBlockType.AutoText))

    __calendar_type_map.add_entry("gregorian", int(SdtCalendarType.Gregorian))
    __calendar_type_map.add_entry("gregorianArabic", int(SdtCalendarType.GregorianArabic))
    __calendar_type_map.add_entry("gregorianMeFrench", int(SdtCalendarType.GregorianMeFrench))
    __calendar_type_map.add_entry("gregorianUs", int(SdtCalendarType.GregorianUs))
    __calendar_type_map.add_entry("gregorianXlitEnglish", int(SdtCalendarType.GregorianXlitEnglish))
    __calendar_type_map.add_entry("gregorianXlitFrench", int(SdtCalendarType.GregorianXlitFrench))
    __calendar_type_map.add_entry("hebrew", int(SdtCalendarType.Hebrew))
    __calendar_type_map.add_entry("hijri", int(SdtCalendarType.Hijri))
    __calendar_type_map.add_entry("japan", int(SdtCalendarType.Japan))
    __calendar_type_map.add_entry("korea", int(SdtCalendarType.Korea))
    __calendar_type_map.add_entry("none", int(SdtCalendarType.None_))
    __calendar_type_map.add_entry("saka", int(SdtCalendarType.Saka))
    __calendar_type_map.add_entry("taiwan", int(SdtCalendarType.Taiwan))
    __calendar_type_map.add_entry("thai", int(SdtCalendarType.Thai))

    __sdt_lock_type_map.add_entry("contentLocked", int(SdtLockType.ContentLocked))
    __sdt_lock_type_map.add_entry("sdtContentLocked", int(SdtLockType.SdtAndContentLocked))
    __sdt_lock_type_map.add_entry("sdtLocked", int(SdtLockType.SdtLocked))
    __sdt_lock_type_map.add_entry("unlocked", int(SdtLockType.Unlocked))

    __sdt_date_storage_format_map.add_entry("date", int(SdtDateStorageFormat.Date))
    __sdt_date_storage_format_map.add_entry("dateTime", int(SdtDateStorageFormat.DateTime))
    __sdt_date_storage_format_map.add_entry("text", int(SdtDateStorageFormat.Text))

    __sdt_appearance_map.add_entry("boundingBox", int(SdtAppearance.BoundingBox))
    __sdt_appearance_map.add_entry("tags", int(SdtAppearance.Tags))
    __sdt_appearance_map.add_entry("hidden", int(SdtAppearance.Hidden))

    __math_justification_map.add_entry("center", int(OfficeMathJustification.Center))
    __math_justification_map.add_entry("centerGroup", int(OfficeMathJustification.CenterGroup))
    __math_justification_map.add_entry("left", int(OfficeMathJustification.Left))
    __math_justification_map.add_entry("right", int(OfficeMathJustification.Right))

    __math_script_map.add_entry("double-struck", int(MathScript.DoubleStruck))
    __math_script_map.add_entry("fraktur", int(MathScript.Fraktur))
    __math_script_map.add_entry("monospace", int(MathScript.Monospace))
    __math_script_map.add_entry("roman", int(MathScript.Roman))
    __math_script_map.add_entry("sans-serif", int(MathScript.SansSerif))
    __math_script_map.add_entry("script", int(MathScript.Script))

    __math_style_map.add_entry("p", int(MathStyle.Plain))
    __math_style_map.add_entry("b", int(MathStyle.Bold))
    __math_style_map.add_entry("i", int(MathStyle.Italic))
    __math_style_map.add_entry("bi", int(MathStyle.BoldItalic))

    __math_position_map.add_entry("top", int(MathPosition.Top))
    __math_position_map.add_entry("bot", int(MathPosition.Bottom))

    __math_delimiter_shape_map.add_entry("centered", int(MathDelimiterShape.Centered))
    __math_delimiter_shape_map.add_entry("match", int(MathDelimiterShape.Match))

    __math_vertical_justification_type_map.add_entry("top", int(MathVerticalJustification.Top))
    __math_vertical_justification_type_map.add_entry("bot", int(MathVerticalJustification.Bottom))

    __math_fraction_type_map.add_entry("bar", int(MathFractionType.Bar))
    __math_fraction_type_map.add_entry("lin", int(MathFractionType.Linear))
    __math_fraction_type_map.add_entry("noBar", int(MathFractionType.NoBar))
    __math_fraction_type_map.add_entry("skw", int(MathFractionType.Skewed))

    __math_limit_location_map.add_entry("subSup", int(MathLimitLocation.SubscriptSuperscript))
    __math_limit_location_map.add_entry("undOvr", int(MathLimitLocation.UnderOver))

    __absolute_position_tab_alignment_map.add_entry("center", int(AbsolutePositionTabAlignment.Center))
    __absolute_position_tab_alignment_map.add_entry("left", int(AbsolutePositionTabAlignment.Left))
    __absolute_position_tab_alignment_map.add_entry("right", int(AbsolutePositionTabAlignment.Right))

    __absolute_position_tab_leader_char_map.add_entry("dot", int(AbsolutePositionTabLeaderChar.Dot))
    __absolute_position_tab_leader_char_map.add_entry("hyphen", int(AbsolutePositionTabLeaderChar.Hyphen))
    __absolute_position_tab_leader_char_map.add_entry("middleDot", int(AbsolutePositionTabLeaderChar.MiddleDot))
    __absolute_position_tab_leader_char_map.add_entry("none", int(AbsolutePositionTabLeaderChar.None_))
    __absolute_position_tab_leader_char_map.add_entry("underscore", int(AbsolutePositionTabLeaderChar.Underscore))

    __absolute_position_tab_relative_to_map.add_entry("indent", int(AbsolutePositionTabPositioningBase.Indent))
    __absolute_position_tab_relative_to_map.add_entry("margin", int(AbsolutePositionTabPositioningBase.Margin))

    __contact_identity_provider_map.add_entry("None", int(ContactIdentityProvider.None_))
    __contact_identity_provider_map.add_entry("AD", int(ContactIdentityProvider.ActiveDirectory))
    __contact_identity_provider_map.add_entry("Windows Live", int(ContactIdentityProvider.WindowsLiveId))

    __task_pane_dock_state_map.add_entry("right", int(TaskPaneDockState.Right))
    __task_pane_dock_state_map.add_entry("left", int(TaskPaneDockState.Left))

    __web_extension_store_type_map.add_entry("omex", int(WebExtensionStoreType.OMEX))
    __web_extension_store_type_map.add_entry("spapp", int(WebExtensionStoreType.SPApp))
    __web_extension_store_type_map.add_entry("registry", int(WebExtensionStoreType.Registry))
    __web_extension_store_type_map.add_entry("exchange", int(WebExtensionStoreType.Exchange))
    __web_extension_store_type_map.add_entry("spcatalog", int(WebExtensionStoreType.SPCatalog))
    __web_extension_store_type_map.add_entry("excatalog", int(WebExtensionStoreType.ExCatalog))
    __web_extension_store_type_map.add_entry("filesystem", int(WebExtensionStoreType.FileSystem))

    __web_extension_binding_type_map.add_entry("text", int(WebExtensionBindingType.Text))
    __web_extension_binding_type_map.add_entry("table", int(WebExtensionBindingType.Table))
    __web_extension_binding_type_map.add_entry("matrix", int(WebExtensionBindingType.Matrix))


_static_init()