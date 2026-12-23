from __future__ import annotations

from typing import Iterator, overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.html.css.rules.cssdeclaration import CssDeclaration
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.cssdeclarationflags import CssDeclarationFlags
    from aspose.words_foss.rw.html.css.rules.cssdeclarationhashtable import CssDeclarationHashtable
else:
    CssDeclaration = _lazy_import(globals(), 'CssDeclaration', 'aspose.words_foss.rw.html.css.rules.cssdeclaration', 'CssDeclaration')
    CssDeclarationCollection = _lazy_import(globals(), 'CssDeclarationCollection', 'aspose.words_foss.rw.html.css.rules.cssdeclarationcollection', 'CssDeclarationCollection')
    CssDeclarationFlags = _lazy_import(globals(), 'CssDeclarationFlags', 'aspose.words_foss.rw.html.css.rules.cssdeclarationflags', 'CssDeclarationFlags')
    CssDeclarationHashtable = _lazy_import(globals(), 'CssDeclarationHashtable', 'aspose.words_foss.rw.html.css.rules.cssdeclarationhashtable', 'CssDeclarationHashtable')


class CssDeclarationCollectionBuilder:
    __declarations: CssDeclarationHashtable

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, declarations: CssDeclarationCollection, /) -> None: ...
    def __init__(self, declarations: CssDeclarationCollection = ..., /) -> None:
        if declarations is ...:
            self.__declarations = CssDeclarationHashtable()
        else:
            self.__declarations = declarations.get_hashtable()

    @overload
    def add(self, declaration: CssDeclaration, /) -> None: ...
    @overload
    def add(self, declarations: list[CssDeclaration], /) -> None: ...
    def add(self, declaration: CssDeclaration | list[CssDeclaration], /) -> None:
        self.ensure_declarations_are_writable()
        self.__declarations.add(declaration)

    def add_if_not_null(self, declaration: CssDeclaration) -> None:
        if declaration is not None:
            self.ensure_declarations_are_writable()
            self.__declarations.add(declaration)

    def add_if_not_null_and_not_exist(self, declaration: CssDeclaration) -> None:
        if declaration is not None and self.__declarations[declaration.property_] is None:
            self.ensure_declarations_are_writable()
            self.__declarations.add(declaration)

    @overload
    def add_or_replace(self, declaration: CssDeclaration, /) -> None: ...
    @overload
    def add_or_replace(self, declarations: list[CssDeclaration], /) -> None: ...
    def add_or_replace(self, declaration: CssDeclaration | list[CssDeclaration], /) -> None:
        if isinstance(declaration, CssDeclaration):
            self.ensure_declarations_are_writable()
            self.__declarations[declaration.property_] = declaration
            self.__declarations.set_flags(declaration.property_, CssDeclarationFlags.None_)
            return
        self.ensure_declarations_are_writable()
        for item in declaration:
            self.__declarations[item.property_] = item
            self.__declarations.set_flags(item.property_, CssDeclarationFlags.None_)

    def add_or_replace_if_more_or_equally_important(self, declarations: list[CssDeclaration]) -> None:
        self.ensure_declarations_are_writable()
        for declaration in declarations:
            new_declaration_is_more_or_equally_important = declaration.important
            if not new_declaration_is_more_or_equally_important:
                existing_declaration = self.__declarations[declaration.property_]
                new_declaration_is_more_or_equally_important = (
                    existing_declaration is None or not existing_declaration.important
                )
            if new_declaration_is_more_or_equally_important:
                self.__declarations[declaration.property_] = declaration
            self.__declarations.set_flags(declaration.property_, CssDeclarationFlags.None_)

    def copy_flags(self, property: str, source: CssDeclarationCollection) -> None:
        self.ensure_declarations_are_writable()
        self.__declarations.set_flags(property, source.get_flags(property))

    @property
    def count(self) -> int:
        return self.__declarations.count

    def ensure_declarations_are_writable(self) -> None:
        if self.__declarations.is_read_only:
            self.__declarations = self.__declarations.get_writable_copy()

    def get_declarations(self) -> CssDeclarationCollection:
        if self.count != 0:
            self.__declarations.make_read_only()
            return CssDeclarationCollection(self.__declarations)
        return CssDeclarationCollection.Empty

    def get_enumerator(self) -> Iterator[CssDeclaration]:
        return self.__declarations.get_enumerator()

    def get_flags(self, property: str) -> CssDeclarationFlags:
        return self.__declarations.get_flags(property)

    def is_user_agent(self, property: str) -> bool:
        return self.__declarations.get_flag(property, CssDeclarationFlags.UserAgent)

    def mark_user_agent(self, property: str) -> None:
        self.ensure_declarations_are_writable()
        self.__declarations.set_flag(property, CssDeclarationFlags.UserAgent, True)

    def remove(self, property: str) -> None:
        self.ensure_declarations_are_writable()
        self.__declarations.remove(property)

    def replace(self, declaration: CssDeclaration) -> None:
        self.ensure_declarations_are_writable()
        self.__declarations[declaration.property_] = declaration

    def set_flags(self, property: str, flags: CssDeclarationFlags) -> None:
        self.ensure_declarations_are_writable()
        self.__declarations.set_flags(property, flags)

    def to_string(self) -> str:
        clone = CssDeclarationCollection(self.__declarations.get_writable_copy())
        return clone.to_string()

    def __getitem__(self, property: str) -> CssDeclaration:
        return self.__declarations[property]

    def __str__(self) -> str:
        return self.to_string()

    def __iter__(self):
        return iter(self.get_enumerator())