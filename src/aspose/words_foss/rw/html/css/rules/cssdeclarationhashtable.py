from __future__ import annotations

from typing import Iterator, overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections.auto.stringtointdictionary import StringToIntDictionary
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
    from aspose.words_foss.rw.html.css.rules.cssdeclaration import CssDeclaration
    from aspose.words_foss.rw.html.css.rules.cssdeclarationflags import CssDeclarationFlags
    from dotnet.exceptions import InvalidOperationException
else:
    StringToIntDictionary = _lazy_import(globals(), 'StringToIntDictionary', 'aspose.foundation.collections.auto.stringtointdictionary', 'StringToIntDictionary')
    StringToObjDictionary = _lazy_import(globals(), 'StringToObjDictionary', 'aspose.foundation.collections.auto.stringtoobjdictionary', 'StringToObjDictionary')
    CssDeclaration = _lazy_import(globals(), 'CssDeclaration', 'aspose.words_foss.rw.html.css.rules.cssdeclaration', 'CssDeclaration')
    CssDeclarationFlags = _lazy_import(globals(), 'CssDeclarationFlags', 'aspose.words_foss.rw.html.css.rules.cssdeclarationflags', 'CssDeclarationFlags')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


class CssDeclarationHashtable:
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, declarationStorage: StringToObjDictionary[CssDeclaration], flagsStorage: StringToIntDictionary, /) -> None: ...
    def __init__(self, declarationStorage: StringToObjDictionary[CssDeclaration] = ..., flagsStorage: StringToIntDictionary = ..., /) -> None:
        if declarationStorage is ...:
            declarationStorage = StringToObjDictionary()
            flagsStorage = None
        elif flagsStorage is ...:
            flagsStorage = None
        self.__declaration_storage = declarationStorage
        self.__flags = flagsStorage
        self.__is_readonly = False

    @overload
    def add(self, declaration: CssDeclaration, /) -> None: ...
    @overload
    def add(self, declarations: list[CssDeclaration], /) -> None: ...
    def add(self, declaration: CssDeclaration | list[CssDeclaration], /) -> None:
        self.ensure_hashtable_is_writable()
        if isinstance(declaration, CssDeclaration):
            self.add_unsafe(declaration)
        else:
            for item in declaration:
                self.add_unsafe(item)

    def add_unsafe(self, declaration: CssDeclaration) -> None:
        self.__declaration_storage.add(declaration.property_, declaration)

    @property
    def count(self) -> int:
        return self.__declaration_storage.count

    def ensure_hashtable_is_writable(self) -> None:
        if self.__is_readonly:
            raise InvalidOperationException()

    def get_enumerator(self) -> Iterator[CssDeclaration]:
        return iter(self.__declaration_storage.values)

    def __iter__(self) -> Iterator[CssDeclaration]:
        return iter(self.get_enumerator())

    def get_flag(self, property: str, flag: CssDeclarationFlags) -> bool:
        return (int(self.get_flags(property)) & int(flag)) != 0

    def get_flags(self, property: str) -> CssDeclarationFlags:

        # We don't write empty flags each time we add a property, because there are situations where we don't need flags
        # at all - we just want a simple collection of properties. Flags are only filled when set explicitly
        # so it is a normal case if flags for a property don't exist.
        if self.__flags is None:
            return CssDeclarationFlags.None_
        if self.__flags.contains_key(property):
            return CssDeclarationFlags(self.__flags[property])
        return CssDeclarationFlags.None_

    def get_writable_copy(self) -> CssDeclarationHashtable:
        # SPEED. Don't create a flags storage if the collection doesn't use them.
        flags_copy = (
            StringToIntDictionary(self.__flags)
            if (self.__flags is not None and self.__flags.count > 0)
            else None
        )
        return CssDeclarationHashtable(StringToObjDictionary(self.__declaration_storage), flags_copy)

    @property
    def is_read_only(self) -> bool:
        return self.__is_readonly

    def make_read_only(self) -> None:
        self.__is_readonly = True

    def remove(self, property: str) -> None:

        self.ensure_hashtable_is_writable()
        self.__declaration_storage.remove(property)
        if self.__flags is not None:
            self.__flags.remove(property)

    def set_flag(self, property: str, flag: CssDeclarationFlags, value: bool) -> None:
        old_flags = self.get_flags(property)
        if value:
            new_flags = CssDeclarationFlags(int(old_flags) | int(flag))
        else:
            new_flags = CssDeclarationFlags(int(old_flags) & ~int(flag))
        self.set_flags(property, new_flags)

    def set_flags(self, property: str, flags: CssDeclarationFlags) -> None:

        self.ensure_hashtable_is_writable()

        # SPEED. Don't create the flags storage unless any flags are set.
        if (flags == CssDeclarationFlags.None_) and (self.__flags is None):
            return

        # Ensure that declarations and flags are in sync.

        if self.__flags is None:
            # SPEED. Usually flags are set after all declarations are written. Create a flag storage large enough
            # to store flags for every declaration.
            self.__flags = StringToIntDictionary(self.__declaration_storage.count)

        self.__flags[property] = int(flags)

    def __getitem__(self, property: str) -> CssDeclaration:

        return self.__declaration_storage[property]

    def __setitem__(self, property: str, value: CssDeclaration) -> None:

        self.ensure_hashtable_is_writable()
        self.__declaration_storage[value.property_] = value