from __future__ import annotations

import re
from typing import overload

from aspose.foundation.collections.caseinsensitivehashset import CaseInsensitiveHashSet
from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.fields.mailmerge.imergefieldsurrogate import IMergeFieldSurrogate
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields import fieldutil
    from aspose.foundation.collections.generic.isetgeneric import ISetGeneric
    from aspose.words_foss.model.fields.nodes.fieldchar import FieldChar
    from aspose.words_foss.model.fields.fieldcode.fieldcodeparser import FieldCodeParser
    from aspose.words_foss.model.fields.fields.linksandreferences.fieldrefutil import FieldRefUtil
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactiondonothing import FieldUpdateActionDoNothing
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage import FieldUpdateActionInsertErrorMessage
    from aspose.words_foss.model.fields.update.fieldupdatestage import FieldUpdateStage
else:
    fieldutil = _lazy_import(globals(), 'fieldutil', 'aspose.words_foss.model.fields', 'fieldutil')
    FieldCodeParser = _lazy_import(globals(), 'FieldCodeParser', 'aspose.words_foss.model.fields.fieldcode.fieldcodeparser', 'FieldCodeParser')
    FieldRefUtil = _lazy_import(globals(), 'FieldRefUtil', 'aspose.words_foss.model.fields.fields.linksandreferences.fieldrefutil', 'FieldRefUtil')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    FieldUpdateActionDoNothing = _lazy_import(globals(), 'FieldUpdateActionDoNothing', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactiondonothing', 'FieldUpdateActionDoNothing')
    FieldUpdateActionInsertErrorMessage = _lazy_import(globals(), 'FieldUpdateActionInsertErrorMessage', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage', 'FieldUpdateActionInsertErrorMessage')
    FieldUpdateStage = _lazy_import(globals(), 'FieldUpdateStage', 'aspose.words_foss.model.fields.update.fieldupdatestage', 'FieldUpdateStage')


class FieldUnknown(Field, IMergeFieldSurrogate):
    __bookmark_name_regex: re.Pattern[str] = re.compile(r"^(?!\d)\w+$")
    __reserved_names: ISetGeneric[str] = CaseInsensitiveHashSet(
        [
            "ADDIN",
            "CONTROL",
            "DATA",
            "DISPLAYNFC",
            "EMBED",
            "FTNREF",
            "HTMLCONTROL",
        ]
    )
    __bookmark_not_defined_error_message: str = "Error! Bookmark not defined."

    @property
    def bookmark_name(self) -> str:
        return self.field_code_cache.field_type

    def can_work_as_merge_field(self) -> bool:
        return bool(self.bookmark_name)

    def get_merge_field_name(self) -> str:
        return self.bookmark_name

    def get_update_stage(self) -> FieldUpdateStage:
        # If the field is not a bookmark reference, then there is no reason to defer the field's update.
        if not self.is_bookmark_ref():
            return FieldUpdateStage.MainLoop
        return FieldRefUtil.get_field_update_stage(self, self.bookmark_name, False)

    @overload
    def is_bookmark_ref(self) -> bool: ...
    @overload
    def is_bookmark_ref(fieldStart: FieldStart, fieldCodeEnd: FieldChar, /) -> bool: ...
    @overload
    def is_bookmark_ref(fieldCode: str, fieldType: FieldType, /) -> bool: ...
    def is_bookmark_ref(self, fieldStart: FieldStart | str = ..., fieldCodeEnd: FieldChar | FieldType = ..., /) -> bool:
        if isinstance(self, FieldUnknown):
            # IsBookmarkRef(): IsBookmarkRef(BookmarkName, Type)
            field_code = self.bookmark_name
            field_type = self.type_
        else:
            # Static overloads: self is the first argument.
            args = [a for a in (self, fieldStart, fieldCodeEnd) if a is not ...]
            if len(args) != 2:
                raise TypeError("is_bookmark_ref takes two arguments in this form")
            first, second = args
            if isinstance(first, str) and isinstance(second, FieldType):
                # IsBookmarkRef(string fieldCode, FieldType fieldType)
                field_code = first
                field_type = second
            else:
                # IsBookmarkRef(FieldStart fieldStart, FieldChar fieldCodeEnd)
                field_code = FieldCodeParser.get_field_type(first, second)
                field_type = first.field_type


        # Get an actual field type from the field code.
        actual_field_type = fieldutil.get_field_type(field_code)

        # Get a surrogate field type from the field start.
        # WORDSNET-8031 FieldType.FieldRefNoKeyword should be treated as FieldType.FieldNone.
        surrogate_field_type = field_type
        if surrogate_field_type == FieldType.FieldRefNoKeyword:
            surrogate_field_type = FieldType.FieldNone

        # If the field is broken, it is definitely not a bookmark reference.
        if actual_field_type != surrogate_field_type:
            return False

        # The field can be treated as a bookmark reference only if a bookmark name is provided through its code.
        # WORDSNET-10968
        # - Bookmark name are limited to 40 characters. All symbols over this limit are ignored.
        # - Bookmark name must contain only alphabetical characters, numbers and underline symbols.
        # - Bookmark name must start with an alphabetical character or an underline symbol.
        # WORDSNET-12492 Allow creation of bookmarks over 40 chars long when the target document has Pdf format.
        # Pdf spec has not any limitation for bookmark length. 40 characters bookmark length is a MSW feature.
        # WORDSNET-25891 MS Word disallows reserved names to be used as bookmark reference (MS-OI29500 2.1.495.g).
        return (not FieldUnknown.__reserved_names.contains(field_code)) and (
            FieldUnknown.__bookmark_name_regex.search(field_code) is not None
        )

    def is_merge_value_required(self) -> bool:
        return True

    def update_core(self) -> FieldUpdateAction:
        # Do not update the field, if it is not a bookmark reference.
        if not self.is_bookmark_ref():
            return FieldUpdateActionDoNothing(self)

        # Forcibly insert field separator here.
        self.ensure_separator(True)

        # SPEED Get a bookmark from a cache.
        bookmark = fieldutil.get_cached_bookmark(self, self.bookmark_name)
        if bookmark is None:
            return FieldUpdateActionInsertErrorMessage(self, self.__bookmark_not_defined_error_message)

        # WORDSNET-22358 Get bookmark node range before old field result is removed because bookmark may be inside.
        bookmark_range = bookmark.get_node_range()
        if bookmark_range.is_void:
            return FieldUpdateActionInsertErrorMessage(self, self.__bookmark_not_defined_error_message)

        bookmark_paragraph, has_bookmark_in_result = FieldRefUtil.begin_field_update(self, bookmark, False)

        return FieldRefUtil.end_field_update(
            self,
            bookmark,
            bookmark_range,
            bookmark_paragraph,
            has_bookmark_in_result,
            False,
        )