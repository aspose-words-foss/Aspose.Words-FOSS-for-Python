from __future__ import annotations
import datetime

from aspose.words_foss.model.properties.documentpropertycollection import DocumentPropertyCollection
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.collections.auto.stringtointdictionary import StringToIntDictionary
    from aspose.foundation.collections.auto.stringtostringdictionary import StringToStringDictionary
    from aspose.words_foss.assemblyconstants import AssemblyConstants
    from aspose.words_foss.model.properties.documentproperty import DocumentProperty
    from aspose.words_foss.model.properties.documentsecurity import DocumentSecurity
    from aspose.words_foss.model.nrx.hlinks import Hlinks
    from aspose.words_foss.model.settings.mswordversioncore import MsWordVersionCore
    from aspose.words_foss.model.properties import propertyname
    from aspose.words_foss.model.properties.propertytype import PropertyType
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    StringToIntDictionary = _lazy_import(globals(), 'StringToIntDictionary', 'aspose.foundation.collections.auto.stringtointdictionary', 'StringToIntDictionary')
    StringToStringDictionary = _lazy_import(globals(), 'StringToStringDictionary', 'aspose.foundation.collections.auto.stringtostringdictionary', 'StringToStringDictionary')
    AssemblyConstants = _lazy_import(globals(), 'AssemblyConstants', 'aspose.words_foss.assemblyconstants', 'AssemblyConstants')
    DocumentProperty = _lazy_import(globals(), 'DocumentProperty', 'aspose.words_foss.model.properties.documentproperty', 'DocumentProperty')
    DocumentSecurity = _lazy_import(globals(), 'DocumentSecurity', 'aspose.words_foss.model.properties.documentsecurity', 'DocumentSecurity')
    MsWordVersionCore = _lazy_import(globals(), 'MsWordVersionCore', 'aspose.words_foss.model.settings.mswordversioncore', 'MsWordVersionCore')
    propertyname = _lazy_import(globals(), 'propertyname', 'aspose.words_foss.model.properties', 'propertyname')
    PropertyType = _lazy_import(globals(), 'PropertyType', 'aspose.words_foss.model.properties.propertytype', 'PropertyType')


class BuiltInDocumentProperties(DocumentPropertyCollection):
    __old_name_to_new_name: StringToStringDictionary
    __name_to_property_type: StringToIntDictionary

    @classmethod
    def _static_init(cls) -> None:
        cls.__old_name_to_new_name = StringToStringDictionary(False)
        cls.__old_name_to_new_name.add("Last Author", propertyname.LastSavedBy)
        cls.__old_name_to_new_name.add("Revision Number", propertyname.RevisionNumber)
        cls.__old_name_to_new_name.add("Total Editing Time", propertyname.TotalEditingTime)
        cls.__old_name_to_new_name.add("Last Print Date", propertyname.LastPrinted)
        cls.__old_name_to_new_name.add("Creation Date", propertyname.CreateTime)
        cls.__old_name_to_new_name.add("Last Save Time", propertyname.LastSavedTime)
        cls.__old_name_to_new_name.add("Number of Pages", propertyname.Pages)
        cls.__old_name_to_new_name.add("Number of Words", propertyname.Words)
        cls.__old_name_to_new_name.add("Number of Characters", propertyname.Characters)
        cls.__old_name_to_new_name.add("Application Name", propertyname.NameOfApplication)
        cls.__old_name_to_new_name.add("Number of Bytes", propertyname.Bytes)
        cls.__old_name_to_new_name.add("Number of Lines", propertyname.Lines)
        cls.__old_name_to_new_name.add("Number of Paragraphs", propertyname.Paragraphs)

        cls.__name_to_property_type = StringToIntDictionary(False)
        cls.__name_to_property_type.add(propertyname.Title, int(PropertyType.String))
        cls.__name_to_property_type.add(propertyname.Subject, int(PropertyType.String))
        cls.__name_to_property_type.add(propertyname.Author, int(PropertyType.String))
        cls.__name_to_property_type.add(propertyname.Keywords, int(PropertyType.String))
        cls.__name_to_property_type.add(propertyname.Comments, int(PropertyType.String))
        cls.__name_to_property_type.add(propertyname.Template, int(PropertyType.String))
        cls.__name_to_property_type.add(propertyname.LastSavedBy, int(PropertyType.String))
        cls.__name_to_property_type.add(propertyname.RevisionNumber, int(PropertyType.Number))
        cls.__name_to_property_type.add(propertyname.TotalEditingTime, int(PropertyType.Number))
        cls.__name_to_property_type.add(propertyname.LastPrinted, int(PropertyType.DateTime))
        cls.__name_to_property_type.add(propertyname.CreateTime, int(PropertyType.DateTime))
        cls.__name_to_property_type.add(propertyname.LastSavedTime, int(PropertyType.DateTime))
        cls.__name_to_property_type.add(propertyname.Pages, int(PropertyType.Number))
        cls.__name_to_property_type.add(propertyname.Words, int(PropertyType.Number))
        cls.__name_to_property_type.add(propertyname.Characters, int(PropertyType.Number))
        cls.__name_to_property_type.add(propertyname.Security, int(PropertyType.Number))
        cls.__name_to_property_type.add(propertyname.NameOfApplication, int(PropertyType.String))

        cls.__name_to_property_type.add(propertyname.Category, int(PropertyType.String))
        cls.__name_to_property_type.add(propertyname.Bytes, int(PropertyType.Number))
        cls.__name_to_property_type.add(propertyname.Lines, int(PropertyType.Number))
        cls.__name_to_property_type.add(propertyname.Paragraphs, int(PropertyType.Number))
        cls.__name_to_property_type.add(propertyname.HeadingPairs, int(PropertyType.ObjectArray))
        cls.__name_to_property_type.add(propertyname.TitlesOfParts, int(PropertyType.StringArray))
        cls.__name_to_property_type.add(propertyname.Manager, int(PropertyType.String))
        cls.__name_to_property_type.add(propertyname.Company, int(PropertyType.String))
        cls.__name_to_property_type.add(propertyname.LinksUpToDate, int(PropertyType.Boolean))
        cls.__name_to_property_type.add(propertyname.ScaleCrop, int(PropertyType.Boolean))
        cls.__name_to_property_type.add(propertyname.SharedDoc, int(PropertyType.Boolean))
        cls.__name_to_property_type.add(propertyname.HyperlinksChanged, int(PropertyType.Boolean))
        cls.__name_to_property_type.add(propertyname.CharactersWithSpaces, int(PropertyType.Number))
        cls.__name_to_property_type.add(propertyname.HyperlinkBase, int(PropertyType.String))
        cls.__name_to_property_type.add(propertyname.Version, int(PropertyType.Number))
        cls.__name_to_property_type.add(propertyname.ContentStatus, int(PropertyType.String))
        cls.__name_to_property_type.add(propertyname.ContentType, int(PropertyType.String))
        cls.__name_to_property_type.add(propertyname.DocVersion, int(PropertyType.String))
        cls.__name_to_property_type.add(propertyname.Language, int(PropertyType.String))

        cls.__name_to_property_type.add(propertyname.Thumbnail, int(PropertyType.ByteArray))

    def __init__(self) -> None:
        super().__init__()
        self.Hlinks: Hlinks = None

    @property
    def author(self) -> str:
        return self[propertyname.Author].to_string()

    @author.setter
    def author(self, value: str) -> None:
        self[propertyname.Author].from_string(value)

    @property
    def bytes(self) -> int:
        return self[propertyname.Bytes].to_int()

    @bytes.setter
    def bytes(self, value: int) -> None:
        self[propertyname.Bytes].from_int(value)

    @property
    def category(self) -> str:
        return self[propertyname.Category].to_string()

    @category.setter
    def category(self, value: str) -> None:
        self[propertyname.Category].from_string(value)

    @property
    def characters(self) -> int:
        return self[propertyname.Characters].to_int()

    @characters.setter
    def characters(self, value: int) -> None:
        self[propertyname.Characters].from_int(value)

    @property
    def characters_with_spaces(self) -> int:
        return self[propertyname.CharactersWithSpaces].to_int()

    @characters_with_spaces.setter
    def characters_with_spaces(self, value: int) -> None:
        self[propertyname.CharactersWithSpaces].from_int(value)

    @property
    def comments(self) -> str:
        return self[propertyname.Comments].to_string()

    @comments.setter
    def comments(self, value: str) -> None:
        self[propertyname.Comments].from_string(value)

    @property
    def company(self) -> str:
        return self[propertyname.Company].to_string()

    @company.setter
    def company(self, value: str) -> None:
        self[propertyname.Company].from_string(value)

    @property
    def content_status(self) -> str:
        return self[propertyname.ContentStatus].to_string()

    @content_status.setter
    def content_status(self, value: str) -> None:
        self[propertyname.ContentStatus].from_string(value)

    @property
    def content_type(self) -> str:
        return self[propertyname.ContentType].to_string()

    @content_type.setter
    def content_type(self, value: str) -> None:
        self[propertyname.ContentType].from_string(value)

    def create(self) -> DocumentPropertyCollection:
        return BuiltInDocumentProperties()

    @property
    def created_time(self) -> datetime.datetime:
        return self[propertyname.CreateTime].to_date_time()

    @created_time.setter
    def created_time(self, value: datetime.datetime) -> None:
        self[propertyname.CreateTime].from_date_time(value)

    @property
    def heading_pairs(self) -> list[object]:
        return self[propertyname.HeadingPairs].value_internal

    @heading_pairs.setter
    def heading_pairs(self, value: list[object]) -> None:
        self[propertyname.HeadingPairs].value_internal = value

    @property
    def hyperlink_base(self) -> str:
        return self[propertyname.HyperlinkBase].to_string()

    @hyperlink_base.setter
    def hyperlink_base(self, value: str) -> None:
        self[propertyname.HyperlinkBase].from_string(value)

    @property
    def hyperlinks_changed(self) -> bool:
        return self[propertyname.HyperlinksChanged].to_bool()

    @property
    def is_word_2007_or_lower(self) -> bool:
        return (
            (self.name_of_application == "Microsoft Office Word"
             or self.name_of_application == AssemblyConstants.Family)
            and (self.version >> 16) <= MsWordVersionCore.Word2007
        )

    @property
    def keywords(self) -> str:
        return self[propertyname.Keywords].to_string()

    @keywords.setter
    def keywords(self, value: str) -> None:
        self[propertyname.Keywords].from_string(value)

    @property
    def last_printed(self) -> datetime.datetime:
        return self[propertyname.LastPrinted].to_date_time()

    @last_printed.setter
    def last_printed(self, value: datetime.datetime) -> None:
        self[propertyname.LastPrinted].from_date_time(value)

    @property
    def last_saved_by(self) -> str:
        return self[propertyname.LastSavedBy].to_string()

    @last_saved_by.setter
    def last_saved_by(self, value: str) -> None:
        self[propertyname.LastSavedBy].from_string(value)

    @property
    def last_saved_time(self) -> datetime.datetime:
        return self[propertyname.LastSavedTime].to_date_time()

    @last_saved_time.setter
    def last_saved_time(self, value: datetime.datetime) -> None:
        self[propertyname.LastSavedTime].from_date_time(value)

    @property
    def lines(self) -> int:
        return self[propertyname.Lines].to_int()

    @lines.setter
    def lines(self, value: int) -> None:
        self[propertyname.Lines].from_int(value)

    @property
    def links_up_to_date(self) -> bool:
        return self[propertyname.LinksUpToDate].to_bool()

    @links_up_to_date.setter
    def links_up_to_date(self, value: bool) -> None:
        self[propertyname.LinksUpToDate].from_bool(value)

    @staticmethod
    def make_empty_string_if_all_spaces(value: str) -> str:
        for ch in value:
            if ch != ' ':
                return value
        return ''

    @property
    def manager(self) -> str:
        return self[propertyname.Manager].to_string()

    @manager.setter
    def manager(self, value: str) -> None:
        self[propertyname.Manager].from_string(value)

    @property
    def name_of_application(self) -> str:
        return self[propertyname.NameOfApplication].to_string()

    @name_of_application.setter
    def name_of_application(self, value: str) -> None:
        self[propertyname.NameOfApplication].from_string(value)

    @property
    def pages(self) -> int:
        return self[propertyname.Pages].to_int()

    @pages.setter
    def pages(self, value: int) -> None:
        self[propertyname.Pages].from_int(value)

    @property
    def paragraphs(self) -> int:
        return self[propertyname.Paragraphs].to_int()

    @paragraphs.setter
    def paragraphs(self, value: int) -> None:
        self[propertyname.Paragraphs].from_int(value)

    @property
    def revision_number(self) -> int:
        return self[propertyname.RevisionNumber].to_int()

    @revision_number.setter
    def revision_number(self, value: int) -> None:
        self[propertyname.RevisionNumber].from_int(value)

    @property
    def scale_crop(self) -> bool:
        return self[propertyname.ScaleCrop].to_bool()

    @property
    def security(self) -> DocumentSecurity:
        return DocumentSecurity(self[propertyname.Security].to_int())

    @security.setter
    def security(self, value: DocumentSecurity) -> None:
        self[propertyname.Security].from_int(int(value))

    def set_property(self, propertyName: str, value: bool) -> None:
        self[propertyName].from_bool(value)

    def set_total_editing_time_safe(self, value: int) -> None:
        self.total_editing_time = value if (value > 0 and value < 2147483647) else 0

    @property
    def shared_document(self) -> bool:
        return self[propertyname.SharedDoc].to_bool()

    @property
    def subject(self) -> str:
        return self[propertyname.Subject].to_string()

    @subject.setter
    def subject(self, value: str) -> None:
        self[propertyname.Subject].from_string(value)

    @property
    def template(self) -> str:
        return self[propertyname.Template].to_string()

    @template.setter
    def template(self, value: str) -> None:
        self[propertyname.Template].from_string(value)

    @property
    def thumbnail(self) -> list[int]:
        return self[propertyname.Thumbnail].to_byte_array()

    @thumbnail.setter
    def thumbnail(self, value: list[int]) -> None:
        if isinstance(value, (bytes, bytearray, memoryview)):
            value = list(value)
        self[propertyname.Thumbnail].from_byte_array(value)

    @property
    def title(self) -> str:
        return self[propertyname.Title].to_string()

    @title.setter
    def title(self, value: str) -> None:
        self[propertyname.Title].from_string(value)

    @property
    def titles_of_parts(self) -> list[str]:
        return self[propertyname.TitlesOfParts].value_internal

    @titles_of_parts.setter
    def titles_of_parts(self, value: list[str]) -> None:
        self[propertyname.TitlesOfParts].value_internal = value

    @property
    def total_editing_time(self) -> int:
        return self[propertyname.TotalEditingTime].to_int()

    @total_editing_time.setter
    def total_editing_time(self, value: int) -> None:
        self[propertyname.TotalEditingTime].from_int(value)

    def trim_spaces(self) -> None:
        for prop in self:
            prop_type = prop.type_
            if prop_type == PropertyType.String:
                prop.from_string(prop.to_string().strip())
            elif prop_type == PropertyType.StringArray:
                values = prop.value_internal
                for i in range(len(values)):
                    values[i] = BuiltInDocumentProperties.make_empty_string_if_all_spaces(values[i])
            elif prop_type == PropertyType.ObjectArray:
                values = prop.value_internal
                for i in range(len(values)):
                    if isinstance(values[i], str):
                        values[i] = BuiltInDocumentProperties.make_empty_string_if_all_spaces(values[i])
            # Any other type: do nothing.

    @property
    def version(self) -> int:
        return self[propertyname.Version].to_int()

    @version.setter
    def version(self, value: int) -> None:
        self[propertyname.Version].from_int(value)

    @property
    def words(self) -> int:
        return self[propertyname.Words].to_int()

    @words.setter
    def words(self, value: int) -> None:
        self[propertyname.Words].from_int(value)

    def __getitem__(self, name: str) -> DocumentProperty:
        argumentutil.check_has_chars(name, "name")

        new_name = BuiltInDocumentProperties.__old_name_to_new_name[name]

        # Use actual (new) name to access or create property. This is required for example if old property name is requested and property does not exist.
        # In this case if use requested name for creating property - it will not be created because gNameToPropertyType is mapped to new names.
        actual_name = name if new_name is None else new_name

        prop = super().__getitem__(actual_name)

        if prop is None:
            # A built in property was not found. This could be okay because it could really be missing
            # from the document, in this case create it on demand, but it must be a known name.
            # However, if an unknown built in property was requested, we will return null.
            prop_type = BuiltInDocumentProperties.__name_to_property_type[actual_name]
            if not StringToIntDictionary.is_null_substitute(prop_type):
                default_value = DocumentProperty.get_default_value_for_property_type(PropertyType(prop_type))
                prop = self.add(actual_name, default_value)

        return prop

    thumbnail = _api.as_bytes(thumbnail)


BuiltInDocumentProperties._static_init()
