from __future__ import annotations
from aspose.words_foss.model.formatting.attrcollection_partial_part_1 import AttrCollection_partial_part_1

from typing import overload

from aspose.words_foss.model.formatting import cellattr
from aspose.words_foss.model.formatting import fontattr
from aspose.words_foss.model.fields.formfields import formfieldattr
from aspose.words_foss.rw.ole.activex.forms2 import forms2attr
from aspose.words_foss.model.formatting import paraattr
from aspose.words_foss.model.formatting import revisionattr
from aspose.words_foss.model.formatting import sectattr
from aspose.words_foss.model.drawing.core import shapeattr
from aspose.words_foss.model.formatting import tableattr
from aspose.foundation.collections.sortedshortlistintegerfallback import SortedShortListIntegerFallback
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import arrayutil
    from aspose.foundation.common import formatterpal
    from dotnet.encoding import StringBuilder
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.formatting.icomplexattr import IComplexAttr
    from aspose.words_foss.model.formatting.intern.internpoolitem import InternPoolItem
    from aspose.words_foss.model.formatting.intern.internstate import InternState
else:
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    IComplexAttr = _lazy_import(globals(), 'IComplexAttr', 'aspose.words_foss.model.formatting.icomplexattr', 'IComplexAttr')
    InternState = _lazy_import(globals(), 'InternState', 'aspose.words_foss.model.formatting.intern.internstate', 'InternState')


class AttrCollection(AttrCollection_partial_part_1, SortedShortListIntegerFallback):
    __pool_item: InternPoolItem = None
    __collection_types_dictionary: dict[type, dict[int, str]] = None
    __unknown_collection_type: type = object

    def before_change(self) -> None:
        if self.__pool_item is not None:
            self.__pool_item.intern_manager.remove(self)

    @staticmethod
    def build_collection_types_dictionary() -> dict[type, dict[int, str]]:
        from aspose.words_foss.model.tables.cellpr import CellPr
        from aspose.words_foss.rw.ole.activex.forms2.formcontrolpr import FormControlPr
        from aspose.words_foss.model.fields.formfields.formfieldpr import FormFieldPr
        from aspose.words_foss.rw.ole.activex.forms2.forms2pr import Forms2Pr
        from aspose.words_foss.rw.ole.activex.forms2.imagecontrolpr import ImageControlPr
        from aspose.words_foss.rw.ole.activex.forms2.labelcontrolpr import LabelControlPr
        from aspose.words_foss.rw.ole.activex.forms2.morphdatacontrolpr import MorphDataControlPr
        from aspose.words_foss.model.text.parapr import ParaPr
        from aspose.words_foss.model.text.runpr import RunPr
        from aspose.words_foss.rw.ole.activex.forms2.scrollbarcontrolpr import ScrollBarControlPr
        from aspose.words_foss.model.sections.sectpr import SectPr
        from aspose.words_foss.model.drawing.core.shapepr import ShapePr
        from aspose.words_foss.model.tables.tablepr import TablePr

        collections = {
            SectPr: [sectattr],
            ParaPr: [paraattr],
            RunPr: [fontattr],
            TablePr: [tableattr],
            CellPr: [cellattr],
            FormFieldPr: [formfieldattr],
            ShapePr: [shapeattr],
            Forms2Pr: [forms2attr],
            MorphDataControlPr: [forms2attr],
            FormControlPr: [forms2attr],
            ImageControlPr: [forms2attr],
            LabelControlPr: [forms2attr],
            ScrollBarControlPr: [forms2attr],
            AttrCollection.__unknown_collection_type: [revisionattr],
        }
        result: dict[type, dict[int, str]] = {}
        for key_type, keys_types in collections.items():
            key_name_dictionary: dict[int, str] = {}
            for keys_type in keys_types:
                for field_name, field_value in vars(keys_type).items():
                    if type(field_value) is int:
                        key_name_dictionary[field_value] = field_name
            result[key_type] = key_name_dictionary
        return result

    @staticmethod
    def collection_types_dictionary() -> dict[type, dict[int, str]]:
        if AttrCollection.__collection_types_dictionary is None:
            AttrCollection.__collection_types_dictionary = AttrCollection.build_collection_types_dictionary()
        return AttrCollection.__collection_types_dictionary

    def contains_key(self, key: int) -> bool:
        if self.intern_state == InternState.Interned:
            return self.__pool_item.Pr.contains_key(key)
        return super().contains_key(key)

    def contains_non_inherited_attrs_not_in_list(self, keysToIgnore: list[int]) -> bool:
        pos = 0
        while pos < self.count:
            key = self.get_key(pos)
            if arrayutil.binary_search(keysToIgnore, 0, len(keysToIgnore), key) < 0:
                attr = self.get_by_index(pos)
                if not AttrCollection.is_inherited_complex_attribute(attr):
                    return True
            pos += 1
        return False

    @property
    def count(self) -> int:
        if self.intern_state == InternState.Interned:
            return self.__pool_item.Pr.count
        return super().count

    @overload
    def equals(self, coll: AttrCollection, keysToIgnore: list[int], /) -> bool: ...
    @overload
    def equals(coll1: AttrCollection, coll2: AttrCollection, keysToIgnore: list[int], /) -> bool: ...
    @overload
    def equals(self, rhs: AttrCollection, /) -> bool: ...
    @overload
    def equals(self, obj: object, /) -> bool: ...
    def equals(self, coll: AttrCollection | object, keysToIgnore: list[int] | AttrCollection = ..., keysToIgnore_3: list[int] = ..., /) -> bool:
        if keysToIgnore is ...:
            if coll is None:
                return False
            if coll is self:
                return True
            if not isinstance(coll, AttrCollection):
                return False
            return self.equals(coll, None)
        coll1 = self
        coll2 = coll
        pos1 = 0
        pos2 = 0
        key1 = 0
        key2 = 0
        result = True
        while True:
            found1, pos1, key1 = AttrCollection.find_non_ignored_key(coll1, pos1, key1, keysToIgnore)
            found2, pos2, key2 = AttrCollection.find_non_ignored_key(coll2, pos2, key2, keysToIgnore)
            if not found1 and not found2:
                break
            if found1 and found2 and key1 != key2:
                if coll2.contains_key(key1):
                    found1 = False
                else:
                    found2 = False
            if found1 and found2:
                result = coll1.get_by_index(pos1) == coll2.get_by_index(pos2)
                pos1 += 1
                pos2 += 1
            elif found1:
                result = AttrCollection.is_inherited_complex_attribute(coll1.get_by_index(pos1))
                pos1 += 1
            else:
                result = AttrCollection.is_inherited_complex_attribute(coll2.get_by_index(pos2))
                pos2 += 1
            if not result:
                break
        return result

    @staticmethod
    def extract_key_name(collectionType: type, key: int) -> str:
        key_name_dictionary = AttrCollection.collection_types_dictionary().get(collectionType)
        if key_name_dictionary is not None:
            key_name = key_name_dictionary.get(key)
            if key_name is not None:
                return key_name
        key_name = AttrCollection.collection_types_dictionary()[AttrCollection.__unknown_collection_type].get(key)
        if key_name is not None:
            return key_name
        return "<Unknown key>"

    def fetch_inherited_attr(self, key: int) -> object:
        defaults = self.get_defaults()
        index = defaults.index_of_key(key)
        if index < 0:
            raise InvalidOperationException(f"Requested default value for an unknown attribute {key}.")
        return defaults.get_by_index(index)

    @staticmethod
    def find_non_ignored_key(coll: AttrCollection, pos: int, key: int, keysToIgnore: list[int]) -> tuple[bool, int, int]:
        coll_count = coll.count
        ignore_count = len(keysToIgnore) if keysToIgnore is not None else 0
        while pos < coll_count:
            key = coll.get_key(pos)
            if keysToIgnore is None or arrayutil.binary_search(keysToIgnore, 0, ignore_count, key) < 0:
                return True, pos, key
            pos += 1
        return False, pos, key

    def get_by_index(self, index: int) -> object:
        if self.intern_state == InternState.Interned:
            return self.__pool_item.Pr.get_by_index(index)
        return super().get_by_index(index)

    def get_defaults(self) -> AttrCollection:
        raise NotImplementedError

    def get_direct_attr(self, key: int) -> object:
        if self.intern_state == InternState.Interned:
            return self.__pool_item.Pr.get_direct_attr(key)
        return super().__getitem__(key)

    @overload
    def get_hash_code(self) -> int: ...
    @overload
    def get_hash_code(self, keysToIgnore: list[int], /) -> int: ...
    def get_hash_code(self, keysToIgnore: list[int] = ..., /) -> int:
        hash_code = 0
        if keysToIgnore is ...:
            i = 0
            while i < self.count:
                key = self.get_key(i)
                hash_code = ((hash_code + key + 0x80000000) & 0xFFFFFFFF) - 0x80000000
                hash_code = ((hash_code + (hash_code << 10) + 0x80000000) & 0xFFFFFFFF) - 0x80000000
                hash_code ^= hash_code >> 6
                i += 1
            return hash_code
        i = 0
        while i < self.count:
            key = self.get_key(i)
            if arrayutil.binary_search(keysToIgnore, 0, len(keysToIgnore), key) < 0:
                hash_code = (((hash_code * 397) + 0x80000000) & 0xFFFFFFFF) - 0x80000000
                hash_code ^= key
                attr = self.get_by_index(i)
                if attr is not None and not AttrCollection.is_inherited_complex_attribute(attr):
                    hash_code = (((hash_code * 397) + 0x80000000) & 0xFFFFFFFF) - 0x80000000
                    hash_code ^= ((hash(attr) + 0x80000000) & 0xFFFFFFFF) - 0x80000000
            i += 1
        return hash_code

    def get_key(self, index: int) -> int:
        if self.intern_state == InternState.Interned:
            return self.__pool_item.Pr.get_key(index)
        return super().get_key(index)

    @staticmethod
    def get_string_value(key: int, value: object) -> str:
        if key in (fontattr.RsidR, fontattr.RsidRPr):
            return formatterpal.int_to_str_x_8(int(value))
        return str(value)

    def index_of_key(self, key: int) -> int:
        pi = self.__pool_item
        if pi is not None and pi.Pr is not self:
            return pi.Pr.index_of_key(key)
        return super().index_of_key(key)

    @property
    def intern_state(self) -> InternState:
        if self.__pool_item is None:
            return InternState.None_
        if self.__pool_item.Pr is self:
            return InternState.Pooled
        return InternState.Interned

    def is_default_value(self, key: int) -> bool:
        value = self.get_direct_attr(key)
        if value is None:
            return True
        default_value = self.fetch_inherited_attr(key)
        if default_value is None:
            return False
        return value == default_value

    @staticmethod
    def is_ignored_on_collapse(key: int) -> bool:
        from aspose.words_foss.model.formatting.wordattrcollection import WordAttrCollection
        return key in (
            revisionattr.FormatRevision,
            revisionattr.InsertRevision,
            revisionattr.DeleteRevision,
            revisionattr.MoveFromRevision,
            revisionattr.MoveToRevision,
            revisionattr.NumberRevision,
            fontattr.RsidRPr,
            fontattr.RsidR,
            paraattr.RsidP,
            tableattr.Sys_CalculatedTableGrid,
            tableattr.Sys_TableGrid,
            tableattr.Sys_TableGridForNewAlgorithm,
            fontattr.Sys_Symbol,
            paraattr.Sys_Alignment97,
            paraattr.Sys_FirstLineIndent97,
            paraattr.Sys_LeftIndent97,
            paraattr.Sys_RightIndent97,
            WordAttrCollection.SysDirectAttrsBackup,
        )

    @staticmethod
    def is_inherited_complex_attribute(value1: object) -> bool:
        return isinstance(value1, IComplexAttr) and bool(value1.is_inherited_complex_attr)

    def remove_at(self, key: int) -> None:
        self.before_change()
        super().remove_at(key)

    def remove_equals(self, otherAttrs: AttrCollection) -> None:
        i = 0
        while i < otherAttrs.count:
            key = otherAttrs.get_key(i)
            index = self.index_of_key(key)
            if index >= 0:
                other_value = otherAttrs.get_by_index(i)
                value = self.get_by_index(index)
                if other_value is not None and other_value == value:
                    self.remove_at(index)
            i += 1

    def remove_global_defaults(self) -> None:
        global_defaults = self.get_defaults()
        self.remove_equals(global_defaults)

    @overload
    def to_string(self) -> str: ...
    @overload
    def to_string(self, *filter: int) -> str: ...
    @overload
    def to_string(self, delimeter: str, /, *filter: int) -> str: ...
    def to_string(self, *filter: int | str) -> str:
        if len(filter) > 0 and isinstance(filter[0], str):
            delimeter = filter[0]
            ints = filter[1:]
            builder = StringBuilder()
            collection_type = type(self)
            has_include = any(p > 0 for p in ints)
            has_exclude = any(p < 0 for p in ints)
            i = 0
            while i < self.count:
                key = self.get_key(i)
                skip = (has_include and key not in ints) or (has_exclude and -key in ints)
                if not skip:
                    key_name = AttrCollection.extract_key_name(collection_type, key)
                    value = self.get_by_index(i)
                    if builder.length != 0:
                        builder.append(delimeter)
                    builder.append(f"{key_name}: {AttrCollection.get_string_value(key, value)}")
                i += 1
            return builder.to_string()
        result = self.to_string("; ", *filter)
        return f"[{result}]" if result else result

    def dd(self, *filter: int) -> None:
        pass

    def __str__(self) -> str:
        return self.to_string()

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()