from __future__ import annotations
import datetime

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.revisions.displacedbytype import DisplacedByType
    from aspose.words_foss.model.nrx.docxdopenum import docx_to_displaced_by_type
    from aspose.words_foss.model.nrx.docxdopenum import docx_to_editor_type
    from aspose.words_foss.model.editableranges.editortype import EditorType
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    DisplacedByType = _lazy_import(globals(), 'DisplacedByType', 'aspose.words_foss.model.revisions.displacedbytype', 'DisplacedByType')
    docx_to_displaced_by_type = _lazy_import(globals(), 'docx_to_displaced_by_type', 'aspose.words_foss.model.nrx.docxdopenum', 'docx_to_displaced_by_type')
    docx_to_editor_type = _lazy_import(globals(), 'docx_to_editor_type', 'aspose.words_foss.model.nrx.docxdopenum', 'docx_to_editor_type')
    EditorType = _lazy_import(globals(), 'EditorType', 'aspose.words_foss.model.editableranges.editortype', 'EditorType')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class NrxAnnotation:
    def __init__(self, xmlReader: NrxXmlReader) -> None:
        self.__id: int = -1
        self.__date: datetime.datetime = datetime.datetime.min
        self.__name: str = ""
        self.__author: str = ""
        self.__initials: str = ""
        self.__original: str = ""
        self.__col_first: int = -1
        self.__col_last: int = -1
        self.__type: str = ""
        self.__ed_grp: EditorType = EditorType.Unspecified
        self.__ed: str = ""
        self.__displaced_by_type: DisplacedByType = DisplacedByType.Unspecified

        while xmlReader.move_to_next_attribute():
            local = xmlReader.local_name
            if local == "id":
                value = xmlReader.value_as_int
                if value < 0:
                    xmlReader.warn(
                        WarningType.UnexpectedContent,
                        WarningSource.Nrx,
                        "Negative Ids are not supported by AW, Id was corrected to positive value",
                    )
                    value = abs(value)
                self.__id = value
            elif local in ("date", "createdate"):
                # WORDSNET-23812 Word ignores TimeZone in timestamp of revisions.
                self.__date = formatterpal.xml_to_date_time_ignore_time_zone(xmlReader.value)
            elif local == "name":
                self.__name = xmlReader.value
            elif local == "author":
                self.__author = xmlReader.value
            elif local == "initials":
                self.__initials = xmlReader.value
            elif local == "original":
                self.__original = xmlReader.value
            elif local in ("colFirst", "col-first"):
                self.__col_first = xmlReader.value_as_int
            elif local in ("colLast", "col-last"):
                self.__col_last = xmlReader.value_as_int
            elif local == "type":
                self.__type = xmlReader.value
            elif local == "edGrp":
                self.__ed_grp = docx_to_editor_type(xmlReader.value)
            elif local == "ed":
                self.__ed = xmlReader.value
            elif local == "displacedByCustomXml":
                self.__displaced_by_type = docx_to_displaced_by_type(xmlReader.value)

    @property
    def author(self) -> str:
        return self.__author

    @property
    def col_first(self) -> int:
        return self.__col_first

    @property
    def col_last(self) -> int:
        return self.__col_last

    @property
    def date(self) -> datetime.datetime:
        return self.__date

    @property
    def displaced_by(self) -> DisplacedByType:
        return self.__displaced_by_type

    @property
    def editor_group(self) -> EditorType:
        return self.__ed_grp

    @property
    def has_id(self) -> bool:
        return self.__id >= 0

    @property
    def id(self) -> int:
        return self.__id

    @property
    def initials(self) -> str:
        return self.__initials

    @property
    def is_comment(self) -> bool:
        return (self.__type == "Word.Comment") and (self.__id >= 0)

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        self.__name = value

    @property
    def original(self) -> str:
        return self.__original

    @property
    def single_user(self) -> str:
        return self.__ed

    @property
    def type_(self) -> str:
        return self.__type