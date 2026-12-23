from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from aspose.foundation.collections.bidirectionalmaps.stringtointbidirectionalmap import StringToIntBidirectionalMap
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    StringToIntBidirectionalMap = _lazy_import(globals(), 'StringToIntBidirectionalMap', 'aspose.foundation.collections.bidirectionalmaps.stringtointbidirectionalmap', 'StringToIntBidirectionalMap')


def init_hashtable_with_values(keys: list[str], values: list[int]) -> StringToIntBidirectionalMap:
    if len(keys) != len(values):
        raise ArgumentException("Length of keys and values arrays must be the same.")

    dictionary = StringToIntBidirectionalMap()

    for i in range(len(keys)):
        dictionary.add_entry(keys[i], values[i])

    return dictionary