from typing import TYPE_CHECKING

from aspose.words_foss.rw.docx.reader.docxstylesreader_partial_part_1 import DocxStylesReader_partial_part_1
from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_styles

if TYPE_CHECKING:
    from aspose.words_foss.model.styles.conditionalstyle import ConditionalStyle
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.rw.docx.reader.docxparaprreader import DocxParaPrReader
    from aspose.words_foss.rw.docx.reader.docxrunprreader import DocxRunPrReader
    from aspose.words_foss.model.styles.style import Style


class DocxStylesReader(DocxStylesReader_partial_part_1):
    def __init__(self, paraPrReader: "DocxParaPrReader", runPrReader: "DocxRunPrReader") -> None:
        self.__para_pr_reader: "DocxParaPrReader" = paraPrReader
        self.__run_pr_reader: "DocxRunPrReader" = runPrReader

    def read_conditional_style(self, reader: "DocxDocumentReaderBase") -> "ConditionalStyle":
        if _fast_paths.ENABLED:
            conditional_style = _fast_styles.read_conditional_style(self, reader)
            if conditional_style is not _fast_paths.DECLINED:
                return conditional_style
        return self._read_conditional_style_port(reader)

    def _read_conditional_style_port(self, reader: "DocxDocumentReaderBase") -> "ConditionalStyle":
        from aspose.words_foss.model.tables.cellpr import CellPr
        from aspose.words_foss.model.styles.conditionalstyle import ConditionalStyle
        from aspose.words_foss.model.text.parapr import ParaPr
        from aspose.words_foss.model.text.runpr import RunPr
        from aspose.words_foss.model.tables.tablepr import TablePr
        from aspose.words_foss.model.styles.tablestyleoverridetype import TableStyleOverrideType
        from aspose.words_foss.rw.docx.reader import docxrowprreader
        from aspose.words_foss.rw.docx.reader import docxtableprreader
        from aspose.words_foss.model.styles import styleconvertutil

        xml_reader = reader.xml_reader
        override_type = TableStyleOverrideType.None_

        # Read attributes.
        while xml_reader.move_to_next_attribute():
            local_name = xml_reader.local_name
            if local_name == "type":
                override_type = styleconvertutil.xml_to_table_style_override_type(xml_reader.value)

        conditional_style = ConditionalStyle(override_type)

        # Read elements.
        while xml_reader.read_child("tblStylePr"):
            local_name = xml_reader.local_name
            if local_name == "pPr":
                conditional_style.para_pr = ParaPr()
                self.__para_pr_reader.read(reader, conditional_style.para_pr, conditional_style.run_pr)
            elif local_name == "rPr":
                conditional_style.run_pr = RunPr()
                self.__run_pr_reader.read(reader, conditional_style.run_pr)
            elif local_name == "tblPr":
                conditional_style.table_pr = TablePr()
                docxtableprreader.read_style_tbl_pr(reader, conditional_style.table_pr)
            elif local_name == "trPr":
                conditional_style.row_pr = TablePr()
                docxrowprreader.read(reader, conditional_style.row_pr)
            elif local_name == "tcPr":
                from aspose.words_foss.rw.docx.reader import docxreaderfactory
                conditional_style.cell_pr = CellPr()
                docxreaderfactory.cell_pr_reader().read(reader, conditional_style.cell_pr)
        return conditional_style

    @staticmethod
    def read_latent_styles(reader: "DocxDocumentReaderBase") -> None:
        if _fast_paths.ENABLED:
            if _fast_styles.read_latent_styles(reader) is not _fast_paths.DECLINED:
                return
        DocxStylesReader._read_latent_styles_port(reader)

    @staticmethod
    def _read_latent_styles_port(reader: "DocxDocumentReaderBase") -> None:
        latent_styles = reader.document.styles.latent_styles
        xml_reader = reader.xml_reader

        # Read attributes.
        while xml_reader.move_to_next_attribute():
            local_name = xml_reader.local_name
            if local_name == "count":
                latent_styles.known_styles_count = xml_reader.value_as_int
            elif local_name == "defLockedState":
                latent_styles.default_locked_state = xml_reader.value_as_bool
            elif local_name == "defQFormat":
                latent_styles.default_quick_format = xml_reader.value_as_bool
            elif local_name == "defSemiHidden":
                latent_styles.default_semi_hidden = xml_reader.value_as_bool
            elif local_name == "defUIPriority":
                latent_styles.default_ui_priority = xml_reader.value_as_int
            elif local_name == "defUnhideWhenUsed":
                latent_styles.default_unhide_when_used = xml_reader.value_as_bool

        # Read elements.
        while xml_reader.read_child("latentStyles"):
            local_name = xml_reader.local_name
            if local_name == "lsdException":
                DocxStylesReader.read_lsd_exception(reader)

    @staticmethod
    def read_lsd_exception(reader: "DocxDocumentReaderBase") -> None:
        if _fast_paths.ENABLED:
            if _fast_styles.read_lsd_exception(reader) is not _fast_paths.DECLINED:
                return
        DocxStylesReader._read_lsd_exception_port(reader)

    @staticmethod
    def _read_lsd_exception_port(reader: "DocxDocumentReaderBase") -> None:
        from aspose.words_foss.model.styles.latentstyle import LatentStyle
        from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
        from aspose.words_foss.model.styles import styleconvertutil

        latent_styles = reader.document.styles.latent_styles

        locked = latent_styles.default_locked_state
        name = ""
        q_format = latent_styles.default_quick_format
        semi_hidden = latent_styles.default_semi_hidden
        ui_priority = latent_styles.default_ui_priority
        unhide_when_used = latent_styles.default_unhide_when_used

        xml_reader = reader.xml_reader
        while xml_reader.move_to_next_attribute():
            local_name = xml_reader.local_name
            if local_name == "locked":
                locked = xml_reader.value_as_bool
            elif local_name == "name":
                name = xml_reader.value
            elif local_name == "qFormat":
                q_format = xml_reader.value_as_bool
            elif local_name == "semiHidden":
                semi_hidden = xml_reader.value_as_bool
            elif local_name == "uiPriority":
                ui_priority = xml_reader.value_as_int
            elif local_name == "unhideWhenUsed":
                unhide_when_used = xml_reader.value_as_bool

        style_identifier = styleconvertutil.xml_to_style_identifier(name)
        if style_identifier != StyleIdentifier.User:
            latent_styles.add(LatentStyle(
                style_identifier, locked, q_format, semi_hidden, ui_priority, unhide_when_used))

    def read_table_style_element(self, reader: "DocxDocumentReaderBase", style: "Style") -> None:
        from aspose.words_foss.model.styles.tablestyle import TableStyle
        from aspose.words_foss.model.formatting import cellattr
        from aspose.words_foss.rw.docx.reader import docxrowprreader
        from aspose.words_foss.rw.docx.reader import docxtableprreader

        xml_reader = reader.xml_reader

        # Safe cast and check for null: table style properties may occur for a non table style.
        table_style = style if isinstance(style, TableStyle) else None
        if table_style is None:
            xml_reader.ignore_element()
            return

        local_name = xml_reader.local_name
        if local_name == "tblPr":
            docxtableprreader.read_style_tbl_pr(reader, table_style.table_pr)
        elif local_name == "trPr":
            docxrowprreader.read(reader, table_style.row_pr)
        elif local_name == "tcPr":
            from aspose.words_foss.rw.docx.reader import docxreaderfactory
            docxreaderfactory.cell_pr_reader().read(reader, table_style.cell_pr)
            # WORDSNET-25389 Seems Word ignores TextOrientation property in table style.
            table_style.cell_pr.remove(cellattr.Orientation)
        elif local_name == "tblStylePr":
            table_style.add_conditional_style(self.read_conditional_style(reader))
        else:
            xml_reader.ignore_element()