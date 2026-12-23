from typing import TYPE_CHECKING, TypeVar

if TYPE_CHECKING:
    from aspose.words_foss.model.formatting.attrcollection import AttrCollection

TAttrCollection = TypeVar("TAttrCollection", bound="AttrCollection")


def clone(attr: TAttrCollection) -> TAttrCollection:
    return attr.clone_core()


def with_key_value(attr: TAttrCollection, key: int, value: object) -> TAttrCollection:
    attr[key] = value
    return attr