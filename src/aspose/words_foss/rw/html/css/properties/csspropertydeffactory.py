from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections import dictionaryextension
    from aspose.words_foss.rw.html.css.properties.csspropertydef import CssPropertyDef
    from aspose.words_foss.rw.html.css.properties.cssindividualpropertydef import CssIndividualPropertyDef
    from aspose.words_foss.rw.html.css.properties.cssshorthandpropertydef import CssShorthandPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.cssunknownpropertydef import CssUnknownPropertyDef
    from aspose.words_foss.rw.html.css.properties.csspropertydeffactory_partial_part_1 import fill_property_defs
else:
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    CssIndividualPropertyDef = _lazy_import(globals(), 'CssIndividualPropertyDef', 'aspose.words_foss.rw.html.css.properties.cssindividualpropertydef', 'CssIndividualPropertyDef')
    CssShorthandPropertyDef = _lazy_import(globals(), 'CssShorthandPropertyDef', 'aspose.words_foss.rw.html.css.properties.cssshorthandpropertydef', 'CssShorthandPropertyDef')
    CssUnknownPropertyDef = _lazy_import(globals(), 'CssUnknownPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.cssunknownpropertydef', 'CssUnknownPropertyDef')
    fill_property_defs = _lazy_import(globals(), 'fill_property_defs', 'aspose.words_foss.rw.html.css.properties.csspropertydeffactory_partial_part_1', 'fill_property_defs')


__property_defs: dict[str, CssPropertyDef] = {}
__shorthand_property_defs: list[CssShorthandPropertyDef] = []


def _static_init() -> None:
    global __property_defs, __shorthand_property_defs
    __property_defs = {}
    __shorthand_property_defs = []
    fill_property_defs()


def add_property_def(propertyDef: CssPropertyDef) -> None:
    __property_defs[propertyDef.name] = propertyDef
    if isinstance(propertyDef, CssShorthandPropertyDef):
        __shorthand_property_defs.append(propertyDef)


def get_individual_property_def(propertyName: str) -> CssIndividualPropertyDef:
    propertyDef = __property_defs[propertyName]
    return propertyDef if isinstance(propertyDef, CssIndividualPropertyDef) else None


def get_property_def(propertyName: str) -> CssPropertyDef:
    propertyDef = dictionaryextension.get_value_or_null(__property_defs, propertyName)
    if propertyDef is None:
        propertyDef = CssUnknownPropertyDef(propertyName)
    return propertyDef


def shorthand_properties() -> list[CssShorthandPropertyDef]:
    return __shorthand_property_defs


_static_init()