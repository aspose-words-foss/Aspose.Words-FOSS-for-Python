from __future__ import annotations

from typing import overload

from aspose.words_foss.model.fields.fields.other.fieldaddin import FieldAddIn
from aspose.words_foss.model.fields.fields.mailmerge.fieldaddressblock import FieldAddressBlock
from aspose.words_foss.model.fields.fields.equationsandformulas.fieldadvance import FieldAdvance
from aspose.words_foss.model.fields.fields.linksandreferences.fieldask import FieldAsk
from aspose.words_foss.model.fields.fields.documentinformation.fieldauthor import FieldAuthor
from aspose.words_foss.model.fields.fields.numbering.fieldautonum import FieldAutoNum
from aspose.words_foss.model.fields.fields.numbering.fieldautonumlgl import FieldAutoNumLgl
from aspose.words_foss.model.fields.fields.numbering.fieldautonumout import FieldAutoNumOut
from aspose.words_foss.model.fields.fields.linksandreferences.fieldautotext import FieldAutoText
from aspose.words_foss.model.fields.fields.linksandreferences.fieldautotextlist import FieldAutoTextList
from aspose.words_foss.model.fields.fields.transitional.fieldbarcode import FieldBarcode
from aspose.words_foss.model.fields.fields.linksandreferences.fieldbibliography import FieldBibliography
from aspose.words_foss.model.fields.fields.transitional.fieldbidioutline import FieldBidiOutline
from aspose.words_foss.model.fields.fields.linksandreferences.fieldcitation import FieldCitation
from aspose.words_foss.model.fields.fields.documentinformation.fieldcomments import FieldComments
from aspose.words_foss.model.fields.fields.documentautomation.fieldcompare import FieldCompare
from aspose.words_foss.model.fields.fields.dateandtime.fieldcreatedate import FieldCreateDate
from aspose.words_foss.model.fields.fields.other.fielddata import FieldData
from aspose.words_foss.model.fields.fields.mailmerge.fielddatabase import FieldDatabase
from aspose.words_foss.model.fields.fields.dateandtime.fielddate import FieldDate
from aspose.words_foss.model.fields.fields.linksandreferences.fielddde import FieldDde
from aspose.words_foss.model.fields.fields.linksandreferences.fieldddeauto import FieldDdeAuto
from aspose.words_foss.model.fields.fields.transitional.fielddisplaybarcode import FieldDisplayBarcode
from aspose.words_foss.model.fields.fields.documentinformation.fielddocproperty import FieldDocProperty
from aspose.words_foss.model.fields.fields.documentautomation.fielddocvariable import FieldDocVariable
from aspose.words_foss.model.fields.fields.dateandtime.fieldedittime import FieldEditTime
from aspose.words_foss.model.fields.fields.other.fieldembed import FieldEmbed
from aspose.words_foss.model.fields.fields.transitional.fieldeq import FieldEQ
from aspose.words_foss.model.fields.fields.documentinformation.fieldfilename import FieldFileName
from aspose.words_foss.model.fields.fields.documentinformation.fieldfilesize import FieldFileSize
from aspose.words_foss.model.fields.fields.linksandreferences.fieldfillin import FieldFillIn
from aspose.words_foss.model.fields.fields.transitional.fieldfootnoteref import FieldFootnoteRef
from aspose.words_foss.model.fields.fields.formfields.fieldformcheckbox import FieldFormCheckBox
from aspose.words_foss.model.fields.fields.formfields.fieldformdropdown import FieldFormDropDown
from aspose.words_foss.model.fields.fields.formfields.fieldformtext import FieldFormText
from aspose.words_foss.model.fields.fields.equationsandformulas.fieldformula import FieldFormula
from aspose.words_foss.model.fields.fields.linksandreferences.fieldglossary import FieldGlossary
from aspose.words_foss.model.fields.fields.documentautomation.fieldgotobutton import FieldGoToButton
from aspose.words_foss.model.fields.fields.mailmerge.fieldgreetingline import FieldGreetingLine
from aspose.words_foss.model.fields.fields.other.fieldhtmlactivex import FieldHtmlActiveX
from aspose.words_foss.model.fields.fields.linksandreferences.fieldhyperlink import FieldHyperlink
from aspose.words_foss.model.fields.fields.documentautomation.fieldif import FieldIf
from aspose.words_foss.model.fields.fields.linksandreferences.fieldimport import FieldImport
from aspose.words_foss.model.fields.fields.linksandreferences.fieldinclude import FieldInclude
from aspose.words_foss.model.fields.fields.linksandreferences.fieldincludepicture import FieldIncludePicture
from aspose.words_foss.model.fields.fields.linksandreferences.fieldincludetext import FieldIncludeText
from aspose.words_foss.model.fields.fields.indexandtables.fieldindex import FieldIndex
from aspose.words_foss.model.fields.fields.transitional.fieldinfo import FieldInfo
from aspose.words_foss.model.fields.fields.documentinformation.fieldkeywords import FieldKeywords
from aspose.words_foss.model.fields.fields.documentinformation.fieldlastsavedby import FieldLastSavedBy
from aspose.words_foss.model.fields.fields.linksandreferences.fieldlink import FieldLink
from aspose.words_foss.model.fields.fields.numbering.fieldlistnum import FieldListNum
from aspose.words_foss.model.fields.fields.documentautomation.fieldmacrobutton import FieldMacroButton
from aspose.words_foss.model.fields.fields.transitional.fieldmergebarcode import FieldMergeBarcode
from aspose.words_foss.model.fields.fields.mailmerge.fieldmergefield import FieldMergeField
from aspose.words_foss.model.fields.fields.mailmerge.fieldmergerec import FieldMergeRec
from aspose.words_foss.model.fields.fields.mailmerge.fieldmergeseq import FieldMergeSeq
from aspose.words_foss.model.fields.fields.mailmerge.fieldnext import FieldNext
from aspose.words_foss.model.fields.fields.mailmerge.fieldnextif import FieldNextIf
from aspose.words_foss.model.fields.fields.linksandreferences.fieldnoteref import FieldNoteRef
from aspose.words_foss.model.fields.fields.documentinformation.fieldnumchars import FieldNumChars
from aspose.words_foss.model.fields.fields.documentinformation.fieldnumpages import FieldNumPages
from aspose.words_foss.model.fields.fields.documentinformation.fieldnumwords import FieldNumWords
from aspose.words_foss.model.fields.fields.other.fieldocx import FieldOcx
from aspose.words_foss.model.fields.fields.numbering.fieldpage import FieldPage
from aspose.words_foss.model.fields.fields.linksandreferences.fieldpageref import FieldPageRef
from aspose.words_foss.model.fields.fields.documentautomation.fieldprint import FieldPrint
from aspose.words_foss.model.fields.fields.dateandtime.fieldprintdate import FieldPrintDate
from aspose.words_foss.model.fields.fields.documentinformation.fieldprivate import FieldPrivate
from aspose.words_foss.model.fields.fields.linksandreferences.fieldquote import FieldQuote
from aspose.words_foss.model.fields.fields.indexandtables.fieldrd import FieldRD
from aspose.words_foss.model.fields.fields.linksandreferences.fieldref import FieldRef
from aspose.words_foss.model.fields.fields.numbering.fieldrevnum import FieldRevNum
from aspose.words_foss.model.fields.fields.dateandtime.fieldsavedate import FieldSaveDate
from aspose.words_foss.model.fields.fields.numbering.fieldsection import FieldSection
from aspose.words_foss.model.fields.fields.numbering.fieldsectionpages import FieldSectionPages
from aspose.words_foss.model.fields.fields.numbering.fieldseq import FieldSeq
from aspose.words_foss.model.fields.fields.linksandreferences.fieldset import FieldSet
from aspose.words_foss.model.fields.fields.linksandreferences.fieldshape import FieldShape
from aspose.words_foss.model.fields.fields.mailmerge.fieldskipif import FieldSkipIf
from aspose.words_foss.model.fields.fields.linksandreferences.fieldstyleref import FieldStyleRef
from aspose.words_foss.model.fields.fields.documentinformation.fieldsubject import FieldSubject
from aspose.words_foss.model.fields.fields.equationsandformulas.fieldsymbol import FieldSymbol
from aspose.words_foss.model.fields.fields.indexandtables.fieldta import FieldTA
from aspose.words_foss.model.fields.fields.indexandtables.fieldtc import FieldTC
from aspose.words_foss.model.fields.fields.documentinformation.fieldtemplate import FieldTemplate
from aspose.words_foss.model.fields.fields.dateandtime.fieldtime import FieldTime
from aspose.words_foss.model.fields.fields.documentinformation.fieldtitle import FieldTitle
from aspose.words_foss.model.fields.fields.indexandtables.fieldtoa import FieldToa
from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc import FieldToc
from aspose.words_foss.model.fields.fieldtype import FieldType
from aspose.words_foss.model.fields.fields.other.fieldunknown import FieldUnknown
from aspose.words_foss.model.fields.fields.userinformation.fielduseraddress import FieldUserAddress
from aspose.words_foss.model.fields.fields.userinformation.fielduserinitials import FieldUserInitials
from aspose.words_foss.model.fields.fields.userinformation.fieldusername import FieldUserName
from aspose.words_foss.model.fields.fields.indexandtables.fieldxe import FieldXE
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import NotSupportedException
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.nodes.fieldbundle import FieldBundle
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.fields.nodes.fieldseparator import FieldSeparator
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    NotSupportedException = _lazy_import(globals(), 'NotSupportedException', 'dotnet.exceptions', 'NotSupportedException')
    FieldBundle = _lazy_import(globals(), 'FieldBundle', 'aspose.words_foss.model.fields.nodes.fieldbundle', 'FieldBundle')

_FIELD_CLASSES = {
    FieldType.FieldNone: FieldUnknown,
    FieldType.FieldAddin: FieldAddIn,
    FieldType.FieldAddressBlock: FieldAddressBlock,
    FieldType.FieldAdvance: FieldAdvance,
    FieldType.FieldAsk: FieldAsk,
    FieldType.FieldAuthor: FieldAuthor,
    FieldType.FieldAutoNum: FieldAutoNum,
    FieldType.FieldAutoNumLegal: FieldAutoNumLgl,
    FieldType.FieldAutoNumOutline: FieldAutoNumOut,
    FieldType.FieldAutoText: FieldAutoText,
    FieldType.FieldAutoTextList: FieldAutoTextList,
    FieldType.FieldBarcode: FieldBarcode,
    FieldType.FieldBibliography: FieldBibliography,
    FieldType.FieldBidiOutline: FieldBidiOutline,
    FieldType.FieldCitation: FieldCitation,
    FieldType.FieldComments: FieldComments,
    FieldType.FieldCompare: FieldCompare,
    FieldType.FieldCreateDate: FieldCreateDate,
    FieldType.FieldData: FieldData,
    FieldType.FieldDatabase: FieldDatabase,
    FieldType.FieldDate: FieldDate,
    FieldType.FieldDDE: FieldDde,
    FieldType.FieldDisplayBarcode: FieldDisplayBarcode,
    FieldType.FieldMergeBarcode: FieldMergeBarcode,
    FieldType.FieldDDEAuto: FieldDdeAuto,
    FieldType.FieldDocProperty: FieldDocProperty,
    FieldType.FieldDocVariable: FieldDocVariable,
    FieldType.FieldEditTime: FieldEditTime,
    FieldType.FieldEmbed: FieldEmbed,
    FieldType.FieldEquation: FieldEQ,
    FieldType.FieldFileName: FieldFileName,
    FieldType.FieldFileSize: FieldFileSize,
    FieldType.FieldFillIn: FieldFillIn,
    FieldType.FieldFootnoteRef: FieldFootnoteRef,
    FieldType.FieldFormCheckBox: FieldFormCheckBox,
    FieldType.FieldFormDropDown: FieldFormDropDown,
    FieldType.FieldFormTextInput: FieldFormText,
    FieldType.FieldFormula: FieldFormula,
    FieldType.FieldGreetingLine: FieldGreetingLine,
    FieldType.FieldGlossary: FieldGlossary,
    FieldType.FieldGoToButton: FieldGoToButton,
    FieldType.FieldHtmlActiveX: FieldHtmlActiveX,
    FieldType.FieldHyperlink: FieldHyperlink,
    FieldType.FieldIf: FieldIf,
    FieldType.FieldInclude: FieldInclude,
    FieldType.FieldIncludePicture: FieldIncludePicture,
    FieldType.FieldIncludeText: FieldIncludeText,
    FieldType.FieldIndex: FieldIndex,
    FieldType.FieldIndexEntry: FieldXE,
    FieldType.FieldInfo: FieldInfo,
    FieldType.FieldImport: FieldImport,
    FieldType.FieldKeyword: FieldKeywords,
    FieldType.FieldLastSavedBy: FieldLastSavedBy,
    FieldType.FieldLink: FieldLink,
    FieldType.FieldListNum: FieldListNum,
    FieldType.FieldMacroButton: FieldMacroButton,
    FieldType.FieldMergeField: FieldMergeField,
    FieldType.FieldMergeRec: FieldMergeRec,
    FieldType.FieldMergeSeq: FieldMergeSeq,
    FieldType.FieldNext: FieldNext,
    FieldType.FieldNextIf: FieldNextIf,
    FieldType.FieldNoteRef: FieldNoteRef,
    FieldType.FieldNumChars: FieldNumChars,
    FieldType.FieldNumPages: FieldNumPages,
    FieldType.FieldNumWords: FieldNumWords,
    FieldType.FieldOcx: FieldOcx,
    FieldType.FieldPage: FieldPage,
    FieldType.FieldPageRef: FieldPageRef,
    FieldType.FieldPrint: FieldPrint,
    FieldType.FieldPrintDate: FieldPrintDate,
    FieldType.FieldPrivate: FieldPrivate,
    FieldType.FieldQuote: FieldQuote,
    FieldType.FieldRef: FieldRef,
    FieldType.FieldRefNoKeyword: FieldUnknown,
    FieldType.FieldRefDoc: FieldRD,
    FieldType.FieldRevisionNum: FieldRevNum,
    FieldType.FieldSaveDate: FieldSaveDate,
    FieldType.FieldSection: FieldSection,
    FieldType.FieldSectionPages: FieldSectionPages,
    FieldType.FieldSequence: FieldSeq,
    FieldType.FieldSet: FieldSet,
    FieldType.FieldShape: FieldShape,
    FieldType.FieldSkipIf: FieldSkipIf,
    FieldType.FieldStyleRef: FieldStyleRef,
    FieldType.FieldSubject: FieldSubject,
    FieldType.FieldSymbol: FieldSymbol,
    FieldType.FieldTemplate: FieldTemplate,
    FieldType.FieldTime: FieldTime,
    FieldType.FieldTitle: FieldTitle,
    FieldType.FieldTOA: FieldToa,
    FieldType.FieldTOAEntry: FieldTA,
    FieldType.FieldTOC: FieldToc,
    FieldType.FieldTOCEntry: FieldTC,
    FieldType.FieldUserAddress: FieldUserAddress,
    FieldType.FieldUserInitials: FieldUserInitials,
    FieldType.FieldUserName: FieldUserName,
}


@overload
def create_field(start: FieldStart, separator: FieldSeparator, end: FieldEnd, /) -> Field: ...
@overload
def create_field(fieldBundle: FieldBundle, /) -> Field: ...
@overload
def create_field(fieldType: FieldType, /) -> Field: ...
def create_field(start: FieldStart | FieldBundle | FieldType, separator: FieldSeparator = ..., end: FieldEnd = ..., /) -> Field:
    if isinstance(start, FieldBundle):
        return create_field(start.start, start.separator, start.end)
    if isinstance(start, FieldType):
        if start == FieldType.FieldCannotParse:
            raise NotSupportedException("Should not reach this line.")
        field_class = _FIELD_CLASSES.get(start)
        if field_class is None:
            raise ArgumentOutOfRangeException()
        return field_class()
    result = create_field(start.field_type)
    result.initialize(start, separator, end)
    return result