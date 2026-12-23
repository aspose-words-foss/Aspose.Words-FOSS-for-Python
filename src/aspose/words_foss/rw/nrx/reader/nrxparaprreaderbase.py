from __future__ import annotations
from aspose.words_foss.model.text.linespacing import LineSpacing
from aspose.words_foss.rw.nrx.reader.nrxparaprreaderbase_partial_part_1 import NrxParaPrReaderBase_partial_part_1
from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_props
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.rw.nrx import nrxparaenum
    from aspose.words_foss.model.nrx import nrxxmlutil
    from aspose.words_foss.model.document import warningstrings
    from aspose.words_foss.model.text.height import Height
    from aspose.words_foss.model.text.heightrule import HeightRule
    from aspose.words_foss.model.text.linespacingrule import LineSpacingRule
    from aspose.words_foss.rw.nrx.reader.nrxrunprreaderbase import NrxRunPrReaderBase
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    nrxparaenum = _lazy_import(globals(), 'nrxparaenum', 'aspose.words_foss.rw.nrx', 'nrxparaenum')
    nrxxmlutil = _lazy_import(globals(), 'nrxxmlutil', 'aspose.words_foss.model.nrx', 'nrxxmlutil')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    Height = _lazy_import(globals(), 'Height', 'aspose.words_foss.model.text.height', 'Height')
    HeightRule = _lazy_import(globals(), 'HeightRule', 'aspose.words_foss.model.text.heightrule', 'HeightRule')
    LineSpacingRule = _lazy_import(globals(), 'LineSpacingRule', 'aspose.words_foss.model.text.linespacingrule', 'LineSpacingRule')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class NrxParaPrReaderBase(NrxParaPrReaderBase_partial_part_1):
    def __init__(self, runPrReader: NrxRunPrReaderBase, sectPrReader: "NrxSectPrReaderBase") -> None:
        self.__run_pr_reader: NrxRunPrReaderBase = runPrReader
        self.__sect_pr_reader: "NrxSectPrReaderBase" = sectPrReader

    def read_format_specific_num_pr(self, localName: str, xmlReader: NrxXmlReader, paraPr: ParaPr) -> bool:
        raise NotImplementedError

    @staticmethod
    def read_frame_pr(xmlReader: NrxXmlReader, paraPr: ParaPr, complianceInfo: OoxmlComplianceInfo) -> None:
        heightRead = False
        hRule = HeightRule.AtLeast
        val = 0

        while xmlReader.move_to_next_attribute():
            localName = xmlReader.local_name
            if localName in ("dropCap", "drop-cap"):
                paraPr.set_attr(paraattr.DropCapPosition,
                                nrxparaenum.xml_to_drop_cap_position(xmlReader.value))
            elif localName == "lines":
                paraPr.set_attr(paraattr.DropCapLinesToDrop, xmlReader.value_as_int)
            elif localName == "w":
                paraPr.set_attr(paraattr.FrameWidth, xmlReader.get_value_as_twips(complianceInfo))
            elif localName == "h":
                val = xmlReader.get_value_as_twips(complianceInfo)
                heightRead = True
            elif localName in ("vSpace", "vspace"):
                paraPr.set_attr(paraattr.FrameVerticalDistanceFromText,
                                xmlReader.get_value_as_twips(complianceInfo))
            elif localName in ("hSpace", "hspace"):
                paraPr.set_attr(paraattr.FrameHorizontalDistanceFromText,
                                xmlReader.get_value_as_twips(complianceInfo))
            elif localName == "wrap":
                paraPr.set_attr(paraattr.FrameWrapType,
                                nrxparaenum.xml_to_text_frame_wrap_type(xmlReader.value))
            elif localName in ("hAnchor", "hanchor"):
                paraPr.set_attr(paraattr.FrameRelativeHorizontalPosition,
                                nrxparaenum.xml_to_relative_horizontal_position(xmlReader.value))
            elif localName in ("vAnchor", "vanchor"):
                paraPr.set_attr(paraattr.FrameRelativeVerticalPosition,
                                nrxparaenum.xml_to_relative_vertical_position(xmlReader.value))
            elif localName == "x":
                paraPr.set_attr(paraattr.FrameLeft, xmlReader.get_value_as_twips(complianceInfo))
            elif localName == "y":
                paraPr.set_attr(paraattr.FrameTop, xmlReader.get_value_as_twips(complianceInfo))
            elif localName in ("xAlign", "x-align"):
                paraPr.set_attr(paraattr.FrameHorizontalAlignment,
                                nrxparaenum.xml_to_horizontal_alignment(xmlReader.value))
            elif localName in ("yAlign", "y-align"):
                paraPr.set_attr(paraattr.FrameVerticalAlignment,
                                nrxparaenum.xml_to_vertical_alignment(xmlReader.value))
            elif localName in ("hRule", "h-rule"):
                hRule = nrxparaenum.xml_to_height_rule(xmlReader.value)
                heightRead = True
            elif localName == "anchorLock":
                paraPr.set_attr(paraattr.FrameLockAnchor, xmlReader.value_as_bool)
            elif localName == "anchor-lock":
                paraPr.set_attr(paraattr.FrameLockAnchor, xmlReader.value_as_bool)

        if heightRead:
            paraPr.set_attr(paraattr.FrameHeight, Height(hRule, val))

    @staticmethod
    def read_indents(xmlReader: NrxXmlReader, paraPr: ParaPr, complianceInfo: OoxmlComplianceInfo) -> None:
        if _fast_paths.ENABLED:
            if _fast_props.read_indents(xmlReader, paraPr, complianceInfo) is not _fast_paths.DECLINED:
                return
        NrxParaPrReaderBase._read_indents_port(xmlReader, paraPr, complianceInfo)

    @staticmethod
    def _read_indents_port(xmlReader: NrxXmlReader, paraPr: ParaPr, complianceInfo: OoxmlComplianceInfo) -> None:
        while xmlReader.move_to_next_attribute():
            localName = xmlReader.local_name
            if localName == "left":
                paraPr.set_attr(paraattr.LeftIndent, xmlReader.get_value_as_twips(complianceInfo))
            elif localName == "start":
                complianceInfo.mark_as_iso_transitional()
                paraPr.set_attr(paraattr.LeftIndent, xmlReader.get_value_as_twips(complianceInfo))
            elif localName == "right":
                paraPr.set_attr(paraattr.RightIndent, xmlReader.get_value_as_twips(complianceInfo))
            elif localName == "end":
                complianceInfo.mark_as_iso_transitional()
                paraPr.set_attr(paraattr.RightIndent, xmlReader.get_value_as_twips(complianceInfo))
            elif localName in ("firstLine", "first-line"):
                paraPr.set_attr(paraattr.FirstLineIndent, xmlReader.get_value_as_twips(complianceInfo))
            elif localName == "hanging":
                paraPr.set_attr(paraattr.FirstLineIndent, -xmlReader.get_value_as_twips(complianceInfo))
            elif localName in ("leftChars", "left-chars"):
                paraPr.set_attr(paraattr.LeftIndentUnits, xmlReader.value_as_int)
            elif localName == "startChars":
                complianceInfo.mark_as_iso_transitional()
                paraPr.set_attr(paraattr.LeftIndentUnits, xmlReader.value_as_int)
            elif localName in ("rightChars", "right-chars"):
                paraPr.set_attr(paraattr.RightIndentUnits, xmlReader.value_as_int)
            elif localName == "endChars":
                complianceInfo.mark_as_iso_transitional()
                paraPr.set_attr(paraattr.RightIndentUnits, xmlReader.value_as_int)
            elif localName in ("firstLineChars", "first-line-chars"):
                paraPr.set_attr(paraattr.FirstLineIndentUnits, xmlReader.value_as_int)
            elif localName in ("hangingChars", "hanging-chars"):
                paraPr.set_attr(paraattr.FirstLineIndentUnits, -xmlReader.value_as_int)
            else:
                xmlReader.warn(WarningType.UnexpectedContent, WarningSource.Nrx, localName)

    def read_num_pr(self, xmlReader: NrxXmlReader, paraPr: ParaPr) -> None:
        elemName = xmlReader.local_name  # numPr in DOCX, listPr in WML.
        while xmlReader.read_child(elemName):
            localName = xmlReader.local_name
            if localName == "ilvl":
                intVal = xmlReader.read_int_val()

                # andrnosk: WORDSNET-7650 If value is negative MS Word2007/2010 recalculate this value in the following way.
                if intVal < 0:
                    intVal = 256 + intVal

                paraPr.set_attr(paraattr.ListLevel, intVal)
            elif localName in ("numId", "ilfo"):
                paraPr.set_attr(paraattr.ListId, xmlReader.read_int_val())
            elif localName == "t":
                xmlReader.ignore_element(WarningType.MinorFormattingLoss, WarningSource.WordML,
                                         "Import of 't' element within 'listPr' is not supported in WordML format by Aspose.Words.")
            elif localName == "font":
                xmlReader.ignore_element(WarningType.MinorFormattingLoss, WarningSource.WordML,
                                         "Import of 'font' element within 'listPr' is not supported in WordML format by Aspose.Words.")
            else:
                if not self.read_format_specific_num_pr(localName, xmlReader, paraPr):
                    xmlReader.ignore_element()

    @staticmethod
    def read_spacing(xmlReader: NrxXmlReader, paraPr: ParaPr, complianceInfo: OoxmlComplianceInfo) -> None:
        if _fast_paths.ENABLED:
            if _fast_props.read_spacing(xmlReader, paraPr, complianceInfo) is not _fast_paths.DECLINED:
                return
        NrxParaPrReaderBase._read_spacing_port(xmlReader, paraPr, complianceInfo)

    @staticmethod
    def _read_spacing_port(xmlReader: NrxXmlReader, paraPr: ParaPr, complianceInfo: OoxmlComplianceInfo) -> None:
        lineSpacing = LineSpacing.create_default()
        hasLineSpacingValue = False

        while xmlReader.move_to_next_attribute():
            localName = xmlReader.local_name
            if localName == "before":
                NrxParaPrReaderBase.set_attr_if_positive(
                    paraPr, paraattr.SpaceBefore, xmlReader.get_value_as_twips(complianceInfo))
            elif localName in ("beforeLines", "before-lines"):
                paraPr.set_attr(paraattr.SpaceBeforeUnits, xmlReader.value_as_int)
            elif localName in ("beforeAutospacing", "before-autospacing"):
                if nrxxmlutil.is_on_off_value(xmlReader.value):
                    paraPr.set_attr(paraattr.SpaceBeforeAuto, xmlReader.value_as_bool)
                else:
                    xmlReader.warn(WarningType.MinorFormattingLoss, WarningSource.Docx,
                                   warningstrings.InvalidOnOffValue.format(xmlReader.value, localName))
            elif localName == "after":
                NrxParaPrReaderBase.set_attr_if_positive(
                    paraPr, paraattr.SpaceAfter, xmlReader.get_value_as_twips(complianceInfo))
            elif localName in ("afterLines", "after-lines"):
                paraPr.set_attr(paraattr.SpaceAfterUnits, xmlReader.value_as_int)
            elif localName in ("afterAutospacing", "after-autospacing"):
                paraPr.set_attr(paraattr.SpaceAfterAuto, xmlReader.value_as_bool)
            elif localName == "line":
                # andrnosk: WORDSNET-7118 According to spec (17.18.81 ST_SignedTwipsMeasure) spacing value can be positive or negative,
                # but MS Word says LineSpacing value must be between 0pt and 1584pt.
                # MS Word preserves negative line spacing during open/save to DOCX,
                # but after saving to DOC and then back to DOCX, MS Word just converts negative value to absolute value
                # We should do the same.
                lineSpacing.value = xmlReader.get_value_as_twips(complianceInfo)
                hasLineSpacingValue = True
            elif localName in ("lineRule", "line-rule"):
                lineSpacing.rule = nrxparaenum.xml_to_line_spacing_rule(xmlReader.value)

        if hasLineSpacingValue:
            NrxParaPrReaderBase.validate(lineSpacing)
            paraPr[paraattr.LineSpacing] = lineSpacing

    @staticmethod
    def set_attr_if_positive(paraPr: ParaPr, key: int, value: int) -> None:
        if value >= 0:
            paraPr.set_attr(key, value)

    @staticmethod
    def validate(lineSpacing: LineSpacing) -> None:
        # WORDSNET-19392 Seems that value should be cast to short.
        # AM. Maybe we need to move validation to LineSpacing class.
        lineSpacing.value = ((lineSpacing.value + 32768) & 0xFFFF) - 32768

        # WORDSNET-10830 Negative line spacing value means that rule is Exactly.
        if lineSpacing.value < 0:
            lineSpacing.value = abs(lineSpacing.value)
            lineSpacing.rule = LineSpacingRule.Exactly

        # WORDSNET-13091 If line spacing rule is Exactly and value is zero, MS Word interprets the rule as At least.
        if lineSpacing.rule == LineSpacingRule.Exactly and lineSpacing.value == 0:
            lineSpacing.rule = LineSpacingRule.AtLeast