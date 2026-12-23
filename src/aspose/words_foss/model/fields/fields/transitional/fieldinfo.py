from __future__ import annotations
from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.fieldcode.ifieldcode import IFieldCode
from aspose.words_foss.model.fields.fieldcode.ifieldcodetokeninfoprovider import IFieldCodeTokenInfoProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fields.documentinformation.fieldauthor import FieldAuthor
    from aspose.words_foss.model.fields.fieldcode.fieldcode import FieldCode
    from aspose.words_foss.model.fields.fields.documentinformation.fieldcomments import FieldComments
    from aspose.words_foss.model.fields.fields.dateandtime.fieldcreatedate import FieldCreateDate
    from aspose.words_foss.model.fields.fields.dateandtime.fieldedittime import FieldEditTime
    from aspose.words_foss.model.fields.fields.documentinformation.fieldfilename import FieldFileName
    from aspose.words_foss.model.fields.fields.documentinformation.fieldfilesize import FieldFileSize
    from aspose.words_foss.model.fields.fields.documentinformation.fieldkeywords import FieldKeywords
    from aspose.words_foss.model.fields.fields.documentinformation.fieldlastsavedby import FieldLastSavedBy
    from aspose.words_foss.model.fields.fields.documentinformation.fieldnumchars import FieldNumChars
    from aspose.words_foss.model.fields.fields.documentinformation.fieldnumpages import FieldNumPages
    from aspose.words_foss.model.fields.fields.documentinformation.fieldnumwords import FieldNumWords
    from aspose.words_foss.model.fields.fields.dateandtime.fieldprintdate import FieldPrintDate
    from aspose.words_foss.model.fields.fields.numbering.fieldrevnum import FieldRevNum
    from aspose.words_foss.model.fields.fields.dateandtime.fieldsavedate import FieldSaveDate
    from aspose.words_foss.model.fields.fields.documentinformation.fieldsubject import FieldSubject
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType
    from aspose.words_foss.model.fields.fields.documentinformation.fieldtemplate import FieldTemplate
    from aspose.words_foss.model.fields.fields.documentinformation.fieldtitle import FieldTitle
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult import FieldUpdateActionApplyResult
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage import FieldUpdateActionInsertErrorMessage
    from aspose.words_foss.model.fields.fieldutil import get_field_type
    from aspose.words_foss.model.fields.fields.transitional.ifieldinforesultprovider import IFieldInfoResultProvider
else:
    FieldAuthor = _lazy_import(globals(), 'FieldAuthor', 'aspose.words_foss.model.fields.fields.documentinformation.fieldauthor', 'FieldAuthor')
    FieldComments = _lazy_import(globals(), 'FieldComments', 'aspose.words_foss.model.fields.fields.documentinformation.fieldcomments', 'FieldComments')
    FieldCreateDate = _lazy_import(globals(), 'FieldCreateDate', 'aspose.words_foss.model.fields.fields.dateandtime.fieldcreatedate', 'FieldCreateDate')
    FieldEditTime = _lazy_import(globals(), 'FieldEditTime', 'aspose.words_foss.model.fields.fields.dateandtime.fieldedittime', 'FieldEditTime')
    FieldFileName = _lazy_import(globals(), 'FieldFileName', 'aspose.words_foss.model.fields.fields.documentinformation.fieldfilename', 'FieldFileName')
    FieldFileSize = _lazy_import(globals(), 'FieldFileSize', 'aspose.words_foss.model.fields.fields.documentinformation.fieldfilesize', 'FieldFileSize')
    FieldKeywords = _lazy_import(globals(), 'FieldKeywords', 'aspose.words_foss.model.fields.fields.documentinformation.fieldkeywords', 'FieldKeywords')
    FieldLastSavedBy = _lazy_import(globals(), 'FieldLastSavedBy', 'aspose.words_foss.model.fields.fields.documentinformation.fieldlastsavedby', 'FieldLastSavedBy')
    FieldNumChars = _lazy_import(globals(), 'FieldNumChars', 'aspose.words_foss.model.fields.fields.documentinformation.fieldnumchars', 'FieldNumChars')
    FieldNumPages = _lazy_import(globals(), 'FieldNumPages', 'aspose.words_foss.model.fields.fields.documentinformation.fieldnumpages', 'FieldNumPages')
    FieldNumWords = _lazy_import(globals(), 'FieldNumWords', 'aspose.words_foss.model.fields.fields.documentinformation.fieldnumwords', 'FieldNumWords')
    FieldPrintDate = _lazy_import(globals(), 'FieldPrintDate', 'aspose.words_foss.model.fields.fields.dateandtime.fieldprintdate', 'FieldPrintDate')
    FieldRevNum = _lazy_import(globals(), 'FieldRevNum', 'aspose.words_foss.model.fields.fields.numbering.fieldrevnum', 'FieldRevNum')
    FieldSaveDate = _lazy_import(globals(), 'FieldSaveDate', 'aspose.words_foss.model.fields.fields.dateandtime.fieldsavedate', 'FieldSaveDate')
    FieldSubject = _lazy_import(globals(), 'FieldSubject', 'aspose.words_foss.model.fields.fields.documentinformation.fieldsubject', 'FieldSubject')
    FieldSwitchType = _lazy_import(globals(), 'FieldSwitchType', 'aspose.words_foss.model.fields.fieldcode.fieldswitchtype', 'FieldSwitchType')
    FieldTemplate = _lazy_import(globals(), 'FieldTemplate', 'aspose.words_foss.model.fields.fields.documentinformation.fieldtemplate', 'FieldTemplate')
    FieldTitle = _lazy_import(globals(), 'FieldTitle', 'aspose.words_foss.model.fields.fields.documentinformation.fieldtitle', 'FieldTitle')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    FieldUpdateActionApplyResult = _lazy_import(globals(), 'FieldUpdateActionApplyResult', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult', 'FieldUpdateActionApplyResult')
    FieldUpdateActionInsertErrorMessage = _lazy_import(globals(), 'FieldUpdateActionInsertErrorMessage', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage', 'FieldUpdateActionInsertErrorMessage')
    get_field_type = _lazy_import(globals(), 'get_field_type', 'aspose.words_foss.model.fields.fieldutil', 'get_field_type')


class FieldInfo(Field, IFieldCodeTokenInfoProvider):
    __info_type_argument_index: int = 0
    __new_value_argument_index: int = 1
    __unknown_info_type_error: str = "Error! Unknown info keyword."

    class FieldCodeDecorator(IFieldCode):
        def __init__(self, fieldCode: FieldCode) -> None:
            self.__field_code: FieldCode = fieldCode

        def get_argument_as_string(self, authorNameArgumentIndex: int) -> str:
            return self.__field_code.get_argument_as_string(authorNameArgumentIndex + 1)

        def has_switch(self, switchName: str) -> bool:
            return self.__field_code.has_switch(switchName)

    def get_provider(self) -> IFieldInfoResultProvider:
        info_type = self.info_type
        if not info_type:
            return None

        info_field_type = get_field_type(info_type)

        if info_field_type == FieldType.FieldAuthor:
            return FieldAuthor.FieldInfoResultProvider
        if info_field_type == FieldType.FieldComments:
            return FieldComments.FieldInfoResultProvider
        if info_field_type == FieldType.FieldCreateDate:
            return FieldCreateDate.FieldInfoResultProvider
        if info_field_type == FieldType.FieldEditTime:
            return FieldEditTime.FieldInfoResultProvider
        if info_field_type == FieldType.FieldFileName:
            return FieldFileName.FieldInfoResultProvider
        if info_field_type == FieldType.FieldFileSize:
            return FieldFileSize.FieldInfoResultProvider
        if info_field_type == FieldType.FieldKeyword:
            return FieldKeywords.FieldInfoResultProvider
        if info_field_type == FieldType.FieldLastSavedBy:
            return FieldLastSavedBy.FieldInfoResultProvider
        if info_field_type == FieldType.FieldNumChars:
            return FieldNumChars.FieldInfoResultProvider
        if info_field_type == FieldType.FieldNumWords:
            return FieldNumWords.FieldInfoResultProvider
        if info_field_type == FieldType.FieldPrintDate:
            return FieldPrintDate.FieldInfoResultProvider
        if info_field_type == FieldType.FieldRevisionNum:
            return FieldRevNum.FieldInfoResultProvider
        if info_field_type == FieldType.FieldSaveDate:
            return FieldSaveDate.FieldInfoResultProvider
        if info_field_type == FieldType.FieldSubject:
            return FieldSubject.FieldInfoResultProvider
        if info_field_type == FieldType.FieldTemplate:
            return FieldTemplate.FieldInfoResultProvider
        if info_field_type == FieldType.FieldTitle:
            return FieldTitle.FieldInfoResultProvider
        if info_field_type == FieldType.FieldNumPages:
            return FieldNumPages.FieldInfoResultProvider
        return None

    def get_switch_type(self, switchName: str) -> FieldSwitchType:
        # The INFO field ignores CREATEDATE, PRINTDATE and SAVEDATE switches.
        result = FieldFileSize.get_switch_type_internal(switchName)
        if result != FieldSwitchType.Unknown:
            return result

        result = FieldFileName.get_switch_type_internal(switchName)
        if result != FieldSwitchType.Unknown:
            return result

        return FieldTemplate.get_switch_type_internal(switchName)

    @property
    def info_type(self) -> str:
        return self.field_code_cache.get_argument_as_string(self.__info_type_argument_index)

    @info_type.setter
    def info_type(self, value: str) -> None:
        self.field_code_cache.set_argument(self.__info_type_argument_index, value)

    @property
    def new_value(self) -> str:
        return self.field_code_cache.get_argument_as_string(self.__new_value_argument_index)

    @new_value.setter
    def new_value(self, value: str) -> None:
        self.field_code_cache.set_argument(self.__new_value_argument_index, value)

    def update_core(self) -> FieldUpdateAction:
        provider = self.get_provider()
        if provider is None:
            return FieldUpdateActionInsertErrorMessage(self, self.__unknown_info_type_error)

        field_code = FieldInfo.FieldCodeDecorator(self.field_code_cache)

        result = provider.get_result(self.fetch_document(), field_code)

        return FieldUpdateActionApplyResult(self, result)