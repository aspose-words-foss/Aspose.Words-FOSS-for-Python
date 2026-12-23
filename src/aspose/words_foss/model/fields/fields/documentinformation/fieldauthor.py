from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.fields.transitional.ifieldinforesultprovider import IFieldInfoResultProvider
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult import FieldUpdateActionApplyResult
    from aspose.words_foss.model.fields.expressions.constants.stringconstant import StringConstant
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    FieldUpdateActionApplyResult = _lazy_import(globals(), 'FieldUpdateActionApplyResult', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult', 'FieldUpdateActionApplyResult')
    StringConstant = _lazy_import(globals(), 'StringConstant', 'aspose.words_foss.model.fields.expressions.constants.stringconstant', 'StringConstant')

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.document.document import Document
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
    from aspose.words_foss.model.fields.fieldcode.ifieldcode import IFieldCode


class FieldAuthor(Field):
    __author_name_argument_index: int = 0

    class AuthorInfoResultProvider(IFieldInfoResultProvider):
        def get_result(self, document: "Document", fieldCode: "IFieldCode") -> "Constant":
            return StringConstant(FieldAuthor.get_result_internal(document, fieldCode))

    FieldInfoResultProvider: IFieldInfoResultProvider = AuthorInfoResultProvider()

    @property
    def author_name(self) -> str:
        return self.field_code_cache.get_argument_as_string(FieldAuthor.__author_name_argument_index)

    @author_name.setter
    def author_name(self, value: str) -> None:
        self.field_code_cache.set_argument(FieldAuthor.__author_name_argument_index, value)

    @staticmethod
    def get_author_name(document: "Document", fieldCode: "IFieldCode") -> str:
        # The author's name can come from 3 sources: the field code, the built-in
        # document properties and the field options, in this order of priority.
        author_from_field_code = fieldCode.get_argument_as_string(FieldAuthor.__author_name_argument_index)
        if author_from_field_code is not None:
            return author_from_field_code

        properties = document.built_in_document_properties
        if stringutil.has_chars(properties.author):
            return properties.author

        return document.field_options.default_document_author

    @staticmethod
    def get_result_internal(document: "Document", fieldCode: "IFieldCode") -> str:
        author_name = FieldAuthor.get_author_name(document, fieldCode)

        if author_name is not None:
            FieldAuthor.save_author_name_in_document_properties(document, author_name)

        return author_name

    @staticmethod
    def save_author_name_in_document_properties(document: "Document", authorName: str) -> None:
        properties = document.built_in_document_properties
        properties.author = authorName

    def update_core(self) -> "FieldUpdateAction":
        document = self.fetch_document()

        author_name = FieldAuthor.get_result_internal(document, self.field_code_cache)

        return FieldUpdateActionApplyResult(self, author_name)