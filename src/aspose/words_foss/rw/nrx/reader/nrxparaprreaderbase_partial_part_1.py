from __future__ import annotations
from aspose.words_foss.model.styles import styleconvertutil
from aspose.words_foss.model.text.outlinelevel import OutlineLevel
from aspose.words_foss.model.styles.styletype import StyleType
from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_props
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.nrx import nrxparaenum
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.styles import styleindex
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.text.tabalignment import TabAlignment
    from aspose.words_foss.model.text.tableader import TabLeader
    from aspose.words_foss.model.text.tabstop import TabStop
    from aspose.words_foss.model.text.tabstopcollection import TabStopCollection
else:
    nrxparaenum = _lazy_import(globals(), 'nrxparaenum', 'aspose.words_foss.rw.nrx', 'nrxparaenum')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    TabAlignment = _lazy_import(globals(), 'TabAlignment', 'aspose.words_foss.model.text.tabalignment', 'TabAlignment')
    TabLeader = _lazy_import(globals(), 'TabLeader', 'aspose.words_foss.model.text.tableader', 'TabLeader')
    TabStop = _lazy_import(globals(), 'TabStop', 'aspose.words_foss.model.text.tabstop', 'TabStop')
    TabStopCollection = _lazy_import(globals(), 'TabStopCollection', 'aspose.words_foss.model.text.tabstopcollection', 'TabStopCollection')


class NrxParaPrReaderBase_partial_part_1:
    def read(self, reader: NrxDocumentReaderBase, paraPr: ParaPr, runPr: RunPr) -> bool:
        if _fast_paths.ENABLED:
            result = _fast_props.read_para_pr(self, reader, paraPr, runPr)
            if result is not _fast_paths.DECLINED:
                return result
        return self._read_para_pr_port(reader, paraPr, runPr)

    def _read_para_pr_port(self, reader: NrxDocumentReaderBase, paraPr: ParaPr, runPr: RunPr) -> bool:
        if reader.load_options.skip_formatting:
            # WORDSNET-13301 Text of some headers/footers and text that appears directly in an pPr element
            # were not extracted.
            return self.read_sect_pr_and_text_if_exist(reader, runPr)

        from aspose.words_foss.rw.nrx.reader.nrxparaprreaderbase import NrxParaPrReaderBase

        is_section_break = False
        xml_reader = reader.xml_reader
        compliance_info = reader.compliance_info

        while xml_reader.read_child("pPr"):
            local_name = xml_reader.local_name
            if local_name == "pStyle":
                # WORDSNET-23667 Use style index of the actual default style by default.
                default_style = reader.default_styles[int(StyleType.Paragraph)]
                default_style_index = (
                    default_style.istd if default_style is not None else styleindex.Normal
                )
                istd = reader.resolve_style_id_to_istd(xml_reader.read_val(), default_style_index)
                paraPr.set_attr(paraattr.Istd, istd)
            elif local_name == "keepNext":
                paraPr.set_attr(paraattr.KeepWithNext, xml_reader.read_bool_val())
            elif local_name == "keepLines":
                paraPr.set_attr(paraattr.KeepTogether, xml_reader.read_bool_val())
            elif local_name == "pageBreakBefore":
                paraPr.set_attr(paraattr.PageBreakBefore, xml_reader.read_bool_val())
            elif local_name == "framePr":
                NrxParaPrReaderBase.read_frame_pr(xml_reader, paraPr, compliance_info)
            elif local_name == "widowControl":
                paraPr.set_attr(paraattr.WidowControl, xml_reader.read_bool_val())
            elif local_name in ("numPr", "listPr"):  # WML
                self.read_num_pr_with_collecting_list_id(reader, paraPr)
            elif local_name in ("suppressLineNumbers", "supressLineNumbers"):  # WML
                paraPr.set_attr(paraattr.SuppressLineNumbers, xml_reader.read_bool_val())
            elif local_name == "pBdr":
                self.read_borders(xml_reader, paraPr)
            elif local_name == "shd":
                paraPr.set_attr(paraattr.Shading, xml_reader.read_shading())
            elif local_name == "tabs":
                self.read_tabs(xml_reader, paraPr, compliance_info)
            elif local_name == "suppressAutoHyphens":
                paraPr.set_attr(paraattr.SuppressAutoHyphens, xml_reader.read_bool_val())
            elif local_name == "kinsoku":
                paraPr.set_attr(paraattr.FarEastLineBreakControl, xml_reader.read_bool_val())
            elif local_name == "wordWrap":
                paraPr.set_attr(paraattr.WordWrap, xml_reader.read_bool_val())
            elif local_name == "overflowPunct":
                paraPr.set_attr(paraattr.HangingPunctuation, xml_reader.read_bool_val())
            elif local_name == "topLinePunct":
                paraPr.set_attr(paraattr.TopLinePunctuation, xml_reader.read_bool_val())
            elif local_name == "autoSpaceDE":
                paraPr.set_attr(paraattr.AddSpaceBetweenFarEastAndAlpha, xml_reader.read_bool_val())
            elif local_name == "autoSpaceDN":
                paraPr.set_attr(paraattr.AddSpaceBetweenFarEastAndDigit, xml_reader.read_bool_val())
            elif local_name == "bidi":
                paraPr.set_attr(paraattr.Bidi, xml_reader.read_bool_val())
            elif local_name == "adjustRightInd":
                paraPr.set_attr(paraattr.AutoAdjustRightIndent, xml_reader.read_bool_val())
            elif local_name == "snapToGrid":
                paraPr.set_attr(paraattr.SnapToGrid, xml_reader.read_bool_val())
            elif local_name == "spacing":
                NrxParaPrReaderBase.read_spacing(xml_reader, paraPr, compliance_info)
            elif local_name == "ind":
                NrxParaPrReaderBase.read_indents(xml_reader, paraPr, compliance_info)
            elif local_name == "contextualSpacing":
                paraPr.set_attr(paraattr.NoSpaceBetweenSameStyle, xml_reader.read_bool_val())
            elif local_name == "suppressOverlap":
                paraPr.set_attr(paraattr.FrameSuppressOverlap, xml_reader.read_bool_val())
            elif local_name == "jc":
                paraPr.set_attr(
                    paraattr.Alignment,
                    nrxparaenum.xml_to_paragraph_alignment(xml_reader.read_val(), compliance_info),
                )
            elif local_name == "textDirection":
                paraPr.set_attr(
                    paraattr.FrameTextOrientation,
                    styleconvertutil.xml_to_text_orientation(xml_reader.read_val(), compliance_info),
                )
            elif local_name == "textAlignment":
                paraPr.set_attr(
                    paraattr.BaselineAlignment,
                    nrxparaenum.xml_to_baseline_alignment(xml_reader.read_val()),
                )
            elif local_name == "outlineLvl":
                paraPr.set_attr(paraattr.OutlineLevel, OutlineLevel(xml_reader.read_int_val()))
            elif local_name == "divId":
                paraPr.set_attr(paraattr.HtmlBlockId, xml_reader.read_int_val())
            elif local_name == "rPr":
                self._NrxParaPrReaderBase__run_pr_reader.read(reader, runPr)
            elif local_name == "sectPr":
                self.read_sect_pr(reader)
                is_section_break = True
            elif local_name == "mirrorIndents":
                paraPr.set_attr(paraattr.MirrorIndents, xml_reader.read_bool_val())
            elif local_name == "textboxTightWrap":
                paraPr.set_attr(
                    paraattr.TextboxTightWrap,
                    nrxparaenum.xml_to_textbox_tight_wrap(xml_reader.read_val()),
                )
            elif local_name == "cnfStyle":
                xml_reader.ignore_element()
            elif local_name == "collapsed":
                paraPr.set_attr(paraattr.Collapsed, xml_reader.read_bool_val())
                compliance_info.is_docx_extensions = True
            else:
                # WORDSNET-7923 If this is an unknown pPr attribute, it could be a rPr attribute and MS Word
                # seems to handle it okay so do we.
                self.read_format_specific(xml_reader.local_name, reader, paraPr, runPr)
                self._NrxParaPrReaderBase__run_pr_reader.read_child(reader, runPr, True)

        return is_section_break

    @staticmethod
    def read_borders(xmlReader: NrxXmlReader, paraPr: ParaPr) -> None:
        if _fast_paths.ENABLED:
            if _fast_props.read_para_borders(xmlReader, paraPr) is not _fast_paths.DECLINED:
                return
        NrxParaPrReaderBase_partial_part_1._read_para_borders_port(xmlReader, paraPr)

    @staticmethod
    def _read_para_borders_port(xmlReader: NrxXmlReader, paraPr: ParaPr) -> None:
        while xmlReader.read_child("pBdr"):
            local_name = xmlReader.local_name
            if local_name == "top":
                paraPr.set_attr(paraattr.BorderTop, xmlReader.read_border())
            elif local_name == "left":
                paraPr.set_attr(paraattr.BorderLeft, xmlReader.read_border())
            elif local_name == "bottom":
                paraPr.set_attr(paraattr.BorderBottom, xmlReader.read_border())
            elif local_name == "right":
                paraPr.set_attr(paraattr.BorderRight, xmlReader.read_border())
            elif local_name == "between":
                paraPr.set_attr(paraattr.BorderBetween, xmlReader.read_border())
            elif local_name == "bar":
                paraPr.set_attr(paraattr.BorderBar, xmlReader.read_border())
            else:
                pass

    def read_format_specific(
        self, localName: str, reader: NrxDocumentReaderBase, paraPr: ParaPr, runPr: RunPr
    ) -> bool:
        raise NotImplementedError

    def read_num_pr_with_collecting_list_id(self, reader: NrxDocumentReaderBase, paraPr: ParaPr) -> None:
        xml_reader = reader.xml_reader
        self.read_num_pr(xml_reader, paraPr)
        # Collect ListId.
        if paraPr.list_id != 0:
            reader.UsedListIds.append(paraPr.list_id)

    def read_sect_pr(self, reader: NrxDocumentReaderBase) -> None:
        # We must be inside the last paragraph of a section.
        para = reader.cur_container

        if (para is not None) and (para.parent_section is not None):
            section = para.parent_section
            sect_pr = section.sect_pr
            reader.GlobalSectPr.expand_to(sect_pr)
            self._NrxParaPrReaderBase__sect_pr_reader.read(reader, sect_pr)

            # Word clears accumulated section properties each time when it encounters SectPr inside ParaPr.
            # However, accumulated properties for very last section must be preserved to use it in case
            # when no new properties for last section is read.
            if reader.GlobalSectPr.count > 0:
                reader.last_sect_pr.clear()
                reader.GlobalSectPr.expand_to(reader.last_sect_pr)
                reader.GlobalSectPr.clear()

    def read_sect_pr_and_text_if_exist(self, reader: NrxDocumentReaderBase, runPr: RunPr) -> bool:
        is_section_break = False
        xml_reader = reader.xml_reader
        while xml_reader.read_child("pPr"):
            local_name = xml_reader.local_name
            if local_name == "sectPr":
                self.read_sect_pr(reader)
                is_section_break = True
            elif local_name in ("t", "r"):
                # ReadRunPrChild can read the 't' and 'r' elements.
                self._NrxParaPrReaderBase__run_pr_reader.read_child(reader, runPr, False)
            else:
                xml_reader.ignore_element_no_warn()
        return is_section_break

    @staticmethod
    def read_tabs(xmlReader: NrxXmlReader, paraPr: ParaPr, complianceInfo: OoxmlComplianceInfo) -> None:
        if _fast_paths.ENABLED:
            if _fast_props.read_tabs(xmlReader, paraPr, complianceInfo) is not _fast_paths.DECLINED:
                return
        NrxParaPrReaderBase_partial_part_1._read_tabs_port(xmlReader, paraPr, complianceInfo)

    @staticmethod
    def _read_tabs_port(xmlReader: NrxXmlReader, paraPr: ParaPr, complianceInfo: OoxmlComplianceInfo) -> None:
        tab_stops = TabStopCollection()

        while xmlReader.read_child("tabs"):
            if xmlReader.local_name == "tab":
                # WORDSNET-21091 If 'val' attr is omitted, Word treats it as Left, so default is Left.
                val = TabAlignment.Left
                leader = TabLeader.None_
                pos = 0

                while xmlReader.move_to_next_attribute():
                    local_name = xmlReader.local_name
                    if local_name == "val":
                        val = nrxparaenum.xml_to_tab_alignment(xmlReader.value, complianceInfo)
                    elif local_name == "leader":
                        leader = nrxparaenum.xml_to_tab_leader(xmlReader.value)
                    elif local_name == "pos":
                        # WORDSNET-10435 Word truncates tab positions on import to fall into the valid
                        # range: takes only the lower 16 bits of the number and treat them as a signed
                        # 16-bit integer (the type short in C#).
                        pos = xmlReader.get_value_as_twips_as_short(complianceInfo)
                    else:
                        pass

                tab_stops.add(TabStop(pos, val, leader))

        if tab_stops.count > 0:
            paraPr.set_attr(paraattr.TabStops, tab_stops)

    def read_num_pr(self, xmlReader: NrxXmlReader, paraPr: ParaPr) -> None:
        raise NotImplementedError