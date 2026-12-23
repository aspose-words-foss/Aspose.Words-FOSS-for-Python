from __future__ import annotations
from aspose.words_foss.rw.nrx.writer.docxbuilder_partial_part_1 import DocxBuilder_partial_part_1
import datetime
from typing import overload

from aspose.words_foss.model.nrx.docxnamespaces import DocxNamespaces
from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import formatterpal
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.foundation.opcpackaging.opcpackagepart import OpcPackagePart
    from dotnet.encoding import UTF8Encoding
    from aspose.words_foss.model.revisions.editrevision import EditRevision
    from aspose.words_foss.model.revisions.editrevisiontype import EditRevisionType
    from aspose.words_foss.model.revisions.fieldnumberrevision import FieldNumberRevision
    from aspose.words_foss.model.revisions.formatrevision import FormatRevision
    from aspose.words_foss.model.document.iwarningcallback import IWarningCallback
    from aspose.words_foss.model.revisions.moverevision.moverevision import MoveRevision
    from aspose.words_foss.model.revisions.moverevisiontype import MoveRevisionType
    from aspose.words_foss.model.settings.mswordversioncore import MsWordVersionCore
    from aspose.words_foss.model.revisions.paragraphnumberrevision import ParagraphNumberRevision
    from aspose.words_foss.model.revisions.revisionbase import RevisionBase
    from aspose.words_foss.model.document.warninginfo import WarningInfo
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
    from aspose.words_foss.model.nrx import docxcontenttype
    from aspose.words_foss.model.nrx import nrxxmlutil
    from aspose.words_foss.model.document import warningstrings
else:
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    UTF8Encoding = _lazy_import(globals(), 'UTF8Encoding', 'dotnet.encoding', 'UTF8Encoding')
    EditRevision = _lazy_import(globals(), 'EditRevision', 'aspose.words_foss.model.revisions.editrevision', 'EditRevision')
    EditRevisionType = _lazy_import(globals(), 'EditRevisionType', 'aspose.words_foss.model.revisions.editrevisiontype', 'EditRevisionType')
    FieldNumberRevision = _lazy_import(globals(), 'FieldNumberRevision', 'aspose.words_foss.model.revisions.fieldnumberrevision', 'FieldNumberRevision')
    FormatRevision = _lazy_import(globals(), 'FormatRevision', 'aspose.words_foss.model.revisions.formatrevision', 'FormatRevision')
    MoveRevision = _lazy_import(globals(), 'MoveRevision', 'aspose.words_foss.model.revisions.moverevision.moverevision', 'MoveRevision')
    MoveRevisionType = _lazy_import(globals(), 'MoveRevisionType', 'aspose.words_foss.model.revisions.moverevisiontype', 'MoveRevisionType')
    ParagraphNumberRevision = _lazy_import(globals(), 'ParagraphNumberRevision', 'aspose.words_foss.model.revisions.paragraphnumberrevision', 'ParagraphNumberRevision')
    WarningInfo = _lazy_import(globals(), 'WarningInfo', 'aspose.words_foss.model.document.warninginfo', 'WarningInfo')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')
    docxcontenttype = _lazy_import(globals(), 'docxcontenttype', 'aspose.words_foss.model.nrx', 'docxcontenttype')
    nrxxmlutil = _lazy_import(globals(), 'nrxxmlutil', 'aspose.words_foss.model.nrx', 'nrxxmlutil')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')


class DocxBuilder(DocxBuilder_partial_part_1, NrxXmlBuilder):
    def __init__(self, part: OpcPackagePart, isPrettyFormat: bool, compliance: OoxmlComplianceCore, extensionVersion: MsWordVersionCore, warningCallback: IWarningCallback) -> None:
        super().__init__(part.stream, UTF8Encoding(False), isPrettyFormat, compliance == OoxmlComplianceCore.Ecma376)
        self.__part: OpcPackagePart = part
        self.__compliance: OoxmlComplianceCore = compliance
        self.__ms_word_extension_version: MsWordVersionCore = extensionVersion
        self.__docx_namespaces: DocxNamespaces = DocxNamespaces(compliance == OoxmlComplianceCore.IsoStrict)
        self.__warning_callback: IWarningCallback = warningCallback
        self.__shape_types_written: list[str] = None
        self.__rsid_r: str = None

    @staticmethod
    def get_color_string(color: DrColor) -> str:
        return "{0}{1}{2}".format(
            formatterpal.int_to_str_x_2_lower(color.r),
            formatterpal.int_to_str_x_2_lower(color.g),
            formatterpal.int_to_str_x_2_lower(color.b),
        )

    @property
    def is_iso_29500_strict(self) -> bool:
        return self.__compliance == OoxmlComplianceCore.IsoStrict

    @property
    def is_iso_29500_up(self) -> bool:
        return self.__compliance != OoxmlComplianceCore.Ecma376

    @property
    def is_styles_builder(self) -> bool:
        return self.__part.content_type == docxcontenttype.Styles

    @property
    def ooxml_compliance(self) -> OoxmlComplianceCore:
        return self.__compliance

    @property
    def part(self) -> OpcPackagePart:
        return self.__part

    @property
    def rsid_r(self) -> str:
        return self.__rsid_r

    @rsid_r.setter
    def rsid_r(self, value: str) -> None:
        self.__rsid_r = value

    @property
    def shape_types_written(self) -> list[str]:
        if self.__shape_types_written is None:
            self.__shape_types_written = []
        return self.__shape_types_written

    def warn(self, type: WarningType, description: str) -> None:
        if self.__warning_callback is not None:
            self.__warning_callback.warning(WarningInfo(type, WarningSource.Docx, description))

    @overload
    def write_attribute(self, attributeName: str, value: bool, /) -> None: ...
    @overload
    def write_attribute(self, attributeName: str, value: object, /) -> None: ...
    @overload
    def write_attribute(self, attributeName: str, value: object, defaultValue: object, /) -> None: ...
    @overload
    def write_attribute(self, attributeName: str, value: str, /) -> None: ...
    @overload
    def write_attribute(self, attributeName: str, value: DrColor, /) -> None: ...
    @overload
    def write_attribute(self, attributeName: str, value: int, /) -> None: ...
    @overload
    def write_attribute(self, attributeName: str, value: list[int], /) -> None: ...
    @overload
    def write_attribute(self, attributeName: str, value: float, /) -> None: ...
    @overload
    def write_attribute(self, attributeName: str, value: datetime.datetime, /) -> None: ...
    @overload
    def write_attribute(self, attributeName: str, value: datetime.datetime, targetKind: int, /) -> None: ...
    def write_attribute(self, attributeName: str, value: bool | object | str | DrColor | int | list[int] | float | datetime.datetime, defaultValue: object | int = ..., /) -> None:
        if defaultValue is ...:
            if isinstance(value, bool):
                self.write_attribute_string(attributeName, "1" if value else "0")
            else:
                NrxXmlBuilder.write_attribute(self, attributeName, value)
        elif isinstance(value, datetime.datetime):
            NrxXmlBuilder.write_attribute(self, attributeName, value, defaultValue)
        else:
            self.write_attribute(attributeName, defaultValue if value is None else value)

    def write_attribute_if_true(self, attributeName: str, value: bool) -> None:
        if value:
            self.write_attribute_string(attributeName, "1")

    def write_cell_revision(self, revision: EditRevision, id: int) -> None:
        elemName = "w:cellIns" if revision.type_ == EditRevisionType.Insertion else "w:cellDel"
        self.write_revision_start_element(elemName, revision, id)

    def write_relationship_id(self, elemName: str, relId: str) -> None:
        self.start_element(elemName)
        self.write_attribute_string("r:id", relId)
        self.end_element()

    @overload
    def write_revision(self, revision: ParagraphNumberRevision, id: int, /) -> None: ...
    @overload
    def write_revision(self, revision: FieldNumberRevision, id: int, /) -> None: ...
    @overload
    def write_revision(self, revision: EditRevision, id: int, /) -> None: ...
    @overload
    def write_revision(self, revision: MoveRevision, id: int, /) -> None: ...
    def write_revision(self, revision: ParagraphNumberRevision | FieldNumberRevision | EditRevision | MoveRevision, id: int, /) -> None:
        if isinstance(revision, ParagraphNumberRevision):
            elemName = "w:ins" if revision.is_insertion else "w:numberingChange"
            # The numberingChange element was removed in ISO Strict.
            if elemName == "w:numberingChange" and self.ooxml_compliance == OoxmlComplianceCore.IsoStrict:
                self.warn(WarningType.MinorFormattingLoss, warningstrings.NotSupportedByIsoStrict.format("numberingChange"))
                return
            self.write_revision_start_core(elemName, id, revision.author, revision.date_time)
            # WORDSNET-9507: w:original is written in all cases, even when empty.
            if revision.is_numbering:
                self.write_attribute_string("w:original", nrxxmlutil.get_original(revision))
            self.end_element(elemName)
        elif isinstance(revision, FieldNumberRevision):
            if self.ooxml_compliance == OoxmlComplianceCore.IsoStrict:
                self.warn(WarningType.MinorFormattingLoss, warningstrings.NotSupportedByIsoStrict.format("numberingChange"))
                return
            self.write_revision_start_core("w:numberingChange", id, revision.author, revision.date_time)
            self.write_attribute_string("w:original", revision.original)
            self.end_element("w:numberingChange")
        elif isinstance(revision, EditRevision):
            elemName = "w:ins" if revision.type_ == EditRevisionType.Insertion else "w:del"
            self.write_revision_start_element(elemName, revision, id)
        elif isinstance(revision, MoveRevision):
            if revision.type_ != MoveRevisionType.None_:
                elemName = "w:moveFrom" if revision.type_ == MoveRevisionType.MoveFrom else "w:moveTo"
                self.write_revision_start_element(elemName, revision, id)

    def write_revision_end(self) -> None:
        self.end_element()

    @overload
    def write_revision_start(self, revision: FormatRevision, elementName: str, id: int, /) -> None: ...
    @overload
    def write_revision_start(self, revision: EditRevision, id: int, /) -> None: ...
    @overload
    def write_revision_start(self, revision: MoveRevision, id: int, /) -> None: ...
    def write_revision_start(self, revision: FormatRevision | EditRevision | MoveRevision, elementName: str | int, id: int = ..., /) -> None:
        if isinstance(revision, FormatRevision):
            self.write_revision_start_core(elementName, id, revision.author, revision.date_time)
        elif isinstance(revision, EditRevision):
            # The two-argument overloads take the id where the format overload takes the element name.
            elemName = "w:ins" if revision.type_ == EditRevisionType.Insertion else "w:del"
            self.write_revision_start_core(elemName, elementName, revision.author, revision.date_time)
        else:
            elemName = "w:moveTo" if revision.type_ == MoveRevisionType.MoveTo else "w:moveFrom"
            self.write_revision_start_core(elemName, elementName, revision.author, revision.date_time)

    def write_revision_start_core(self, elementName: str, id: int, author: str, dateTime: datetime.datetime) -> None:
        self.start_element(elementName)
        self.write_attribute("w:id", id)
        self.write_attribute("w:author", author)
        if dateTime != datetime.datetime.min:
            self.write_attribute("w:date", formatterpal.date_time_to_xml_utc(dateTime))

    def write_revision_start_element(self, elemName: str, revision: RevisionBase, id: int) -> None:
        self.write_revision_start_core(elemName, id, revision.author, revision.date_time)
        self.end_element(elemName)

    @overload
    def write_sdt_revision_end(self, revision: EditRevision, id: int, /) -> None: ...
    @overload
    def write_sdt_revision_end(self, revision: MoveRevision, id: int, /) -> None: ...
    def write_sdt_revision_end(self, revision: EditRevision | MoveRevision, id: int, /) -> None:
        if isinstance(revision, EditRevision):
            elemName = "w:customXmlInsRangeEnd" if revision.type_ == EditRevisionType.Insertion else "w:customXmlDelRangeEnd"
        else:
            if revision.type_ == MoveRevisionType.None_:
                return
            elemName = "w:customXmlMoveFromRangeEnd" if revision.type_ == MoveRevisionType.MoveFrom else "w:customXmlMoveToRangeEnd"
        self.write_revision_start_core(elemName, id, "", datetime.datetime.min)
        self.end_element(elemName)

    @overload
    def write_sdt_revision_start(self, revision: EditRevision, id: int, /) -> None: ...
    @overload
    def write_sdt_revision_start(self, revision: MoveRevision, id: int, /) -> None: ...
    def write_sdt_revision_start(self, revision: EditRevision | MoveRevision, id: int, /) -> None:
        if isinstance(revision, EditRevision):
            elemName = "w:customXmlInsRangeStart" if revision.type_ == EditRevisionType.Insertion else "w:customXmlDelRangeStart"
        else:
            if revision.type_ == MoveRevisionType.None_:
                return
            elemName = "w:customXmlMoveFromRangeStart" if revision.type_ == MoveRevisionType.MoveFrom else "w:customXmlMoveToRangeStart"
        self.write_revision_start_element(elemName, revision, id)