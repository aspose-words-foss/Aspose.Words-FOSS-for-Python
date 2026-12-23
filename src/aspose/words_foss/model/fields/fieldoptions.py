from __future__ import annotations
from typing import TYPE_CHECKING


from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.globalization import CultureInfo
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base.numberformattingoptions import NumberFormattingOptions
    from aspose.foundation.generated.aspose_enumextensionsgenerator.aspose_enumextensionsgenerator_enumextensionsgenerator import numberformattingoptionsutil
    from aspose.words_foss.model.fields.fields.indexandtables.index.fieldindexformat import FieldIndexFormat
    from aspose.words_foss.model.fields.fields.indexandtables.index import fieldindexformatapplier
    from aspose.words_foss.model.fields.fieldupdateculturesource import FieldUpdateCultureSource
    from aspose.words_foss.model.fields.fields.transitional.ibarcodegenerator import IBarcodeGenerator
    from aspose.words_foss.model.fields.ibibliographystylesprovider import IBibliographyStylesProvider
    from aspose.words_foss.model.fields.icomparisonexpressionevaluator import IComparisonExpressionEvaluator
    from aspose.words_foss.model.fields.ifielddatabaseprovider import IFieldDatabaseProvider
    from aspose.words_foss.model.fields.ifieldresultformatter import IFieldResultFormatter
    from aspose.words_foss.model.fields.ifieldupdatecultureprovider import IFieldUpdateCultureProvider
    from aspose.words_foss.model.fields.ifieldupdatingcallback import IFieldUpdatingCallback
    from aspose.words_foss.model.fields.ifieldupdatingprogresscallback import IFieldUpdatingProgressCallback
    from aspose.words_foss.model.fields.ifielduserpromptrespondent import IFieldUserPromptRespondent
    from aspose.words_foss.model.fields import toacategories
    from aspose.words_foss.model.fields.toacategories import ToaCategories
    from aspose.words_foss.model.fields import userinformation
    from aspose.words_foss.model.fields.userinformation import UserInformation
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    NumberFormattingOptions = _lazy_import(globals(), 'NumberFormattingOptions', 'aspose.foundation.base.numberformattingoptions', 'NumberFormattingOptions')
    numberformattingoptionsutil = _lazy_import(globals(), 'numberformattingoptionsutil', 'aspose.foundation.generated.aspose_enumextensionsgenerator.aspose_enumextensionsgenerator_enumextensionsgenerator', 'numberformattingoptionsutil')
    fieldindexformatapplier = _lazy_import(globals(), 'fieldindexformatapplier', 'aspose.words_foss.model.fields.fields.indexandtables.index', 'fieldindexformatapplier')
    FieldUpdateCultureSource = _lazy_import(globals(), 'FieldUpdateCultureSource', 'aspose.words_foss.model.fields.fieldupdateculturesource', 'FieldUpdateCultureSource')
    toacategories = _lazy_import(globals(), 'toacategories', 'aspose.words_foss.model.fields', 'toacategories')
    userinformation = _lazy_import(globals(), 'userinformation', 'aspose.words_foss.model.fields', 'userinformation')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.document import Document


class FieldOptions:
    def __init__(self, document: 'Document') -> None:
        self.__built_in_templates_paths: list[str] = []
        self.__document: 'Document' = document
        self.__barcode_generator = None
        self.__bibliography_styles_provider = None
        self.__comparison_expression_evaluator = None
        self.__current_user = None
        self.__custom_toc_style_separator = None
        self.__default_document_author = None
        self.__field_database_provider = None
        self.__field_update_culture_provider = None
        self.__field_update_culture_source = FieldUpdateCultureSource(0)
        self.__field_updating_callback = None
        self.__field_updating_progress_callback = None
        self.__file_name = None
        self.__is_bidi_text_supported_on_update = False
        self.__legacy_number_format = False
        self.__pre_process_culture = None
        self.__result_formatter = None
        self.__template_name = None
        self.__toa_categories = None
        self.__use_invariant_culture_number_format = False
        self.__user_prompt_respondent = None

    @property
    def barcode_generator(self) -> IBarcodeGenerator:
        return self.__barcode_generator

    @barcode_generator.setter
    def barcode_generator(self, value: IBarcodeGenerator) -> None:
        self.__barcode_generator = value

    @property
    def bibliography_styles_provider(self) -> IBibliographyStylesProvider:
        return self.__bibliography_styles_provider

    @bibliography_styles_provider.setter
    def bibliography_styles_provider(self, value: IBibliographyStylesProvider) -> None:
        self.__bibliography_styles_provider = value

    @property
    def built_in_templates_paths(self) -> list[str]:
        return self.__built_in_templates_paths

    @built_in_templates_paths.setter
    def built_in_templates_paths(self, value: list[str]) -> None:
        argumentutil.check_not_null(value, "value")
        self.__built_in_templates_paths = value

    @property
    def comparison_expression_evaluator(self) -> IComparisonExpressionEvaluator:
        return self.__comparison_expression_evaluator

    @comparison_expression_evaluator.setter
    def comparison_expression_evaluator(self, value: IComparisonExpressionEvaluator) -> None:
        self.__comparison_expression_evaluator = value

    @property
    def current_user(self) -> UserInformation:
        return self.__current_user

    @current_user.setter
    def current_user(self, value: UserInformation) -> None:
        self.__current_user = value

    @property
    def custom_toc_style_separator(self) -> str:
        return self.__custom_toc_style_separator

    @custom_toc_style_separator.setter
    def custom_toc_style_separator(self, value: str) -> None:
        self.__custom_toc_style_separator = value

    @property
    def default_document_author(self) -> str:
        return self.__default_document_author

    @default_document_author.setter
    def default_document_author(self, value: str) -> None:
        self.__default_document_author = value

    @property
    def effective_toa_categories(self) -> ToaCategories:
        if self.toa_categories is not None:
            return self.toa_categories
        return toacategories.ToaCategories.default_categories()

    @property
    def effective_user(self) -> UserInformation:
        if self.current_user is not None:
            return self.current_user
        return userinformation.UserInformation.default_user()

    @property
    def field_database_provider(self) -> IFieldDatabaseProvider:
        return self.__field_database_provider

    @field_database_provider.setter
    def field_database_provider(self, value: IFieldDatabaseProvider) -> None:
        self.__field_database_provider = value

    @property
    def field_index_format(self) -> FieldIndexFormat:
        return fieldindexformatapplier.FieldIndexFormatApplier.identify(self.__document)

    @field_index_format.setter
    def field_index_format(self, value: FieldIndexFormat) -> None:
        fieldindexformatapplier.FieldIndexFormatApplier.apply(self.__document, value)

    @property
    def field_update_culture_provider(self) -> IFieldUpdateCultureProvider:
        return self.__field_update_culture_provider

    @field_update_culture_provider.setter
    def field_update_culture_provider(self, value: IFieldUpdateCultureProvider) -> None:
        self.__field_update_culture_provider = value

    @property
    def field_update_culture_source(self) -> FieldUpdateCultureSource:
        return self.__field_update_culture_source

    @field_update_culture_source.setter
    def field_update_culture_source(self, value: FieldUpdateCultureSource) -> None:
        self.__field_update_culture_source = value

    @property
    def field_updating_callback(self) -> IFieldUpdatingCallback:
        return self.__field_updating_callback

    @field_updating_callback.setter
    def field_updating_callback(self, value: IFieldUpdatingCallback) -> None:
        self.__field_updating_callback = value

    @property
    def field_updating_progress_callback(self) -> IFieldUpdatingProgressCallback:
        return self.__field_updating_progress_callback

    @field_updating_progress_callback.setter
    def field_updating_progress_callback(self, value: IFieldUpdatingProgressCallback) -> None:
        self.__field_updating_progress_callback = value

    @property
    def file_name(self) -> str:
        return self.__file_name

    @file_name.setter
    def file_name(self, value: str) -> None:
        self.__file_name = value

    def get_number_formatting_options(self) -> NumberFormattingOptions:
        options = NumberFormattingOptions.Default
        options = numberformattingoptionsutil.with_legacy_number_format(options, self.legacy_number_format)
        options = numberformattingoptionsutil.with_format_is_in_invariant_culture(options, self.use_invariant_culture_number_format)
        return options

    @property
    def is_bidi_text_supported_on_update(self) -> bool:
        return self.__is_bidi_text_supported_on_update

    @is_bidi_text_supported_on_update.setter
    def is_bidi_text_supported_on_update(self, value: bool) -> None:
        self.__is_bidi_text_supported_on_update = value

    @property
    def legacy_number_format(self) -> bool:
        return self.__legacy_number_format

    @legacy_number_format.setter
    def legacy_number_format(self, value: bool) -> None:
        self.__legacy_number_format = value

    @property
    def pre_process_culture(self) -> CultureInfo:
        return self.__pre_process_culture

    @pre_process_culture.setter
    def pre_process_culture(self, value: CultureInfo) -> None:
        self.__pre_process_culture = value

    @property
    def result_formatter(self) -> IFieldResultFormatter:
        return self.__result_formatter

    @result_formatter.setter
    def result_formatter(self, value: IFieldResultFormatter) -> None:
        self.__result_formatter = value

    @property
    def template_name(self) -> str:
        return self.__template_name

    @template_name.setter
    def template_name(self, value: str) -> None:
        self.__template_name = value

    @property
    def toa_categories(self) -> ToaCategories:
        return self.__toa_categories

    @toa_categories.setter
    def toa_categories(self, value: ToaCategories) -> None:
        self.__toa_categories = value

    @property
    def use_invariant_culture_number_format(self) -> bool:
        return self.__use_invariant_culture_number_format

    @use_invariant_culture_number_format.setter
    def use_invariant_culture_number_format(self, value: bool) -> None:
        self.__use_invariant_culture_number_format = value

    @property
    def user_prompt_respondent(self) -> IFieldUserPromptRespondent:
        return self.__user_prompt_respondent

    @user_prompt_respondent.setter
    def user_prompt_respondent(self, value: IFieldUserPromptRespondent) -> None:
        self.__user_prompt_respondent = value