from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.properties import csspropertydeffactory
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
else:
    csspropertydeffactory = _lazy_import(globals(), 'csspropertydeffactory', 'aspose.words_foss.rw.html.css.properties', 'csspropertydeffactory')


def resolve(elementDeclarations: CssDeclarationCollectionBuilder, parentDeclarations: CssDeclarationCollection) -> None:
    # Parent declarations must be computed before they can be inherited.
    parentDeclarations.debug_check_all_computed()

    # Each property may also have a cascaded value of 'inherit', which means that, for a given element, the property
    # takes as specified value the computed value of the element's parent.
    # The 'inherit' value can be used to enforce inheritance of values, and it can also be used on properties that
    # are not normally inherited.
    inherited_property_names: list[str] = []
    for element_declaration in elementDeclarations:
        if element_declaration.value.is_inherit:
            inherited_property_names.append(element_declaration.property_)
    for property_name in inherited_property_names:
        elementDeclarations.remove(property_name)
        parent_declaration = parentDeclarations[property_name]
        if parent_declaration is not None and not parent_declaration.value.is_inherit:
            elementDeclarations.add(parent_declaration)
            elementDeclarations.copy_flags(property_name, parentDeclarations)

    # Inherit parent's declarations that are normally inherited and are not overridden by element's declarations.
    for parent_declaration in parentDeclarations:
        property_def = csspropertydeffactory.get_property_def(parent_declaration.property_)
        if property_def.inherited and elementDeclarations[parent_declaration.property_] is None:
            elementDeclarations.add(parent_declaration)
            elementDeclarations.copy_flags(parent_declaration.property_, parentDeclarations)