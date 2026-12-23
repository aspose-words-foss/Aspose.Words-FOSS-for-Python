from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
    from aspose.words_foss.rw.html.css.cssdeclarationorigin import CssDeclarationOrigin
    from aspose.words_foss.rw.html.css.rules.selectors.cssselectorspecificity import CssSelectorSpecificity
    from aspose.words_foss.rw.html.css.declarationinfo import DeclarationInfo
else:
    StringToObjDictionary = _lazy_import(globals(), 'StringToObjDictionary', 'aspose.foundation.collections.auto.stringtoobjdictionary', 'StringToObjDictionary')
    CssDeclarationOrigin = _lazy_import(globals(), 'CssDeclarationOrigin', 'aspose.words_foss.rw.html.css.cssdeclarationorigin', 'CssDeclarationOrigin')
    DeclarationInfo = _lazy_import(globals(), 'DeclarationInfo', 'aspose.words_foss.rw.html.css.declarationinfo', 'DeclarationInfo')


class CssCascadingOrderResolver:
    def __init__(self) -> None:
        self.__declaration_info: StringToObjDictionary[DeclarationInfo] = StringToObjDictionary()

    def add(self, declarations: CssDeclarationCollection, origin: CssDeclarationOrigin, specificity: CssSelectorSpecificity) -> None:
        for declaration in declarations:
            declaration_info = self.__declaration_info[declaration.property_]

            if declaration_info is None:
                declaration_info = DeclarationInfo()
                self.__declaration_info.add(declaration.property_, declaration_info)
                update_declaration_info = True
            else:
                found_declaration_priority = self.get_declaration_priority(
                    declaration_info.Origin, declaration_info.Declaration.important)
                new_declaration_priority = self.get_declaration_priority(origin, declaration.important)
                if new_declaration_priority > found_declaration_priority:
                    update_declaration_info = True
                elif new_declaration_priority == found_declaration_priority:
                    update_declaration_info = specificity.compare_to(declaration_info.Specificity) >= 0
                else:
                    update_declaration_info = False

            if update_declaration_info:
                declaration_info.Declaration = declaration
                declaration_info.Origin = origin
                declaration_info.Specificity = specificity
                declaration_info.Flags = declarations.get_flags(declaration.property_)

    def clear(self) -> None:
        self.__declaration_info.clear()

    @staticmethod
    def get_declaration_priority(origin: CssDeclarationOrigin, important: bool) -> int:
        important_user_agent_priority = 60
        important_user_priority = 50
        important_author_priority = 40
        normal_author_priority = 30
        normal_user_priority = 20
        normal_user_agent_priority = 10

        if origin == CssDeclarationOrigin.Author:
            priority = important_author_priority if important else normal_author_priority
        elif origin == CssDeclarationOrigin.User:
            priority = important_user_priority if important else normal_user_priority
        elif origin == CssDeclarationOrigin.UserAgent:
            priority = important_user_agent_priority if important else normal_user_agent_priority
        else:
            return 0

        return priority

    def resolve(self, destinationDeclarations: CssDeclarationCollectionBuilder) -> None:
        for item in self.__declaration_info.values:
            destinationDeclarations.add_or_replace(item.Declaration)
            property_ = item.Declaration.property_
            destinationDeclarations.set_flags(property_, item.Flags)
            if item.Origin == CssDeclarationOrigin.UserAgent:
                destinationDeclarations.mark_user_agent(property_)