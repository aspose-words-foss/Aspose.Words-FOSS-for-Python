from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.foundation.base import debug
from bisect import bisect_left as _bisect_left
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import arrayutil
    from aspose.foundation.collections.sortedshortlistintegerfallback import SortedShortListIntegerFallback
    from dotnet.exceptions import ArgumentNullException
else:
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    SortedShortListIntegerFallback = _lazy_import(globals(), 'SortedShortListIntegerFallback', 'aspose.foundation.collections.sortedshortlistintegerfallback', 'SortedShortListIntegerFallback')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')

if TYPE_CHECKING:
    from aspose.words_foss.model.formatting.attrcollection import AttrCollection
    from aspose.words_foss.model.formatting.iexpandedattrsaver import IExpandedAttrSaver
    from aspose.words_foss.model.formatting.intern.internpoolitem import InternPoolItem


class AttrCollection_partial_part_1:
    def add(self, key: int, value: object) -> None:
        self.before_change()
        SortedShortListIntegerFallback.add(self, key, value)

    @staticmethod
    def are_same_values(childValue: object, baseValue: object) -> bool:
        from aspose.words_foss.model.formatting.icustomequality import ICustomEquality

        if isinstance(childValue, ICustomEquality):
            return childValue.has_same_value(baseValue)
        return baseValue == childValue

    def clear(self) -> None:
        self.before_change()
        SortedShortListIntegerFallback.clear(self)

    def clone_core(self) -> AttrCollection:
        from aspose.words_foss.model.text.complexfontname import ComplexFontName
        from aspose.words_foss.model.formatting.icomplexattr import IComplexAttr
        from aspose.words_foss.model.formatting.intern.internstate import InternState

        # Cloned collection should be uninterned.
        if self.intern_state == InternState.Interned:
            lhs = self._AttrCollection__pool_item.Pr.create_empty_copy()
        else:
            lhs = SortedShortListIntegerFallback.create_empty_copy(self)

        lhs._AttrCollection__pool_item = None

        for i in range(self.count):
            key = self.get_key(i)
            src_value = self.get_by_index(i)

            if isinstance(src_value, IComplexAttr):
                # The value is a complex attribute that can be inherited.
                # Inherited attributes are not cloned: they can be safely discarded.
                if src_value.is_inherited_complex_attr:
                    continue

                if isinstance(src_value, ComplexFontName):
                    # ComplexFontName is immutable, so it is not cloned.
                    new_value = src_value
                else:
                    new_value = src_value.deep_clone_complex_attr()
            else:
                # All other attributes are treated as immutable; no deep clone.
                new_value = src_value

            lhs[key] = new_value

        return lhs

    @overload
    def collapse(self, baseAttrs: AttrCollection, /) -> None: ...
    @overload
    def collapse(self, baseAttrs: AttrCollection, /, *keysToIgnore: int) -> None: ...
    def collapse(self, baseAttrs: AttrCollection, /, *keysToIgnore: int) -> None:
        from aspose.words_foss.model.formatting.attrcollection import AttrCollection
        from aspose.words_foss.model.text.complexfontname import ComplexFontName
        from aspose.words_foss.model.formatting.icomplexattr import IComplexAttr

        if baseAttrs is None:
            raise ArgumentNullException("baseAttrs")

        for base_index in range(baseAttrs.count):
            key = baseAttrs.get_key(base_index)

            if arrayutil.contains(list(keysToIgnore), key) or AttrCollection.is_ignored_on_collapse(key):
                continue

            child_index = self.index_of_key(key)
            if child_index >= 0:
                # The value exists in both collections; compare them.
                base_value = baseAttrs.get_by_index(base_index)
                child_value = self.get_by_index(child_index)
                if AttrCollection.are_same_values(child_value, base_value):
                    # Same value in both: this is a result of expanding, so reverse it.
                    self.remove_at(child_index)
                else:
                    # Different value: collapse an expandable attribute if needed.
                    AttrCollection.collapse_expandable_attr_if_needed(child_value, base_value)
            else:
                # The value exists in the base collection only; add a default to this one.
                child_value = self.fetch_inherited_attr(key)

                if isinstance(child_value, IComplexAttr):
                    # ComplexFontName is immutable, so it is not cloned.
                    if not isinstance(child_value, ComplexFontName):
                        child_value = child_value.deep_clone_complex_attr()

                    base_value = baseAttrs.get_by_index(base_index)
                    AttrCollection.collapse_expandable_attr_if_needed(child_value, base_value)

                self[key] = child_value

    @staticmethod
    def collapse_expandable_attr_if_needed(childValue: object, baseValue: object) -> None:
        from aspose.words_foss.model.formatting.iexpandableattr import IExpandableAttr

        if isinstance(childValue, IExpandableAttr):
            # Reverse merge the tab stop collection.
            childValue.collapse(baseValue)

    def contains(self, key: int) -> bool:
        from aspose.words_foss.model.formatting.intern.internstate import InternState

        if self.intern_state == InternState.Interned:
            return self._AttrCollection__pool_item.Pr.contains(key)
        return SortedShortListIntegerFallback.contains(self, key)

    def contains_any_key(self, *keys: int) -> bool:
        from aspose.words_foss.model.formatting.intern.internstate import InternState

        if self.intern_state == InternState.Interned:
            return self._AttrCollection__pool_item.Pr.contains_any_key(*keys)
        return SortedShortListIntegerFallback.contains_any_key(self, *keys)

    @overload
    def copy_to(self, dst: AttrCollection, /) -> None: ...
    @overload
    def copy_to(self, dst: AttrCollection, key: int, /) -> None: ...
    def copy_to(self, dst: AttrCollection, key: int = ..., /) -> None:
        if key is ...:
            for i in range(self.count):
                src_key = self.get_key(i)
                dst.set_attr(src_key, self[src_key])
        else:
            val = self[key]
            if val is not None:
                dst.set_attr(key, val)

    @overload
    def expand_to(self, dstAttrs: AttrCollection, /) -> None: ...
    @overload
    def expand_to(self, dstAttrs: AttrCollection, isAllowDefault: bool, /) -> None: ...
    @overload
    def expand_to(self, dstAttrs: AttrCollection, saver: IExpandedAttrSaver, /) -> None: ...
    @overload
    def expand_to(dstAttrs: AttrCollection, key: int, srcValue: object, saver: IExpandedAttrSaver, /) -> None: ...
    def expand_to(self, dstAttrs: AttrCollection, isAllowDefault: bool | IExpandedAttrSaver | int = ..., srcValue: object = ..., saver: IExpandedAttrSaver = ..., /) -> None:
        from aspose.words_foss.model.formatting.attrcollection import AttrCollection

        if isinstance(dstAttrs, int):
            # The static overload AttrCollection.expand_to(dst, key, srcValue, saver):
            # the first argument arrives as self, the key as dstAttrs,
            # the source value as isAllowDefault and the saver as srcValue.
            from aspose.words_foss.model.formatting.attrboolex import AttrBoolEx
            from aspose.words_foss.model.text.complexfontname import ComplexFontName
            from aspose.words_foss.model.formatting.icomplexattr import IComplexAttr
            from aspose.words_foss.model.formatting.iexpandableattr import IExpandableAttr

            dst_attrs = self
            key = dstAttrs
            src_value = isAllowDefault
            entry_saver = srcValue

            if isinstance(src_value, IComplexAttr):
                src_complex = src_value

                # If the attribute is inherited, in this context it means "missing".
                if src_complex.is_inherited_complex_attr:
                    return

                if isinstance(src_complex, IExpandableAttr):
                    # The attribute has to be merged with the parent value.
                    parent_expandable = dst_attrs[key]
                    new_value = src_complex.expand(parent_expandable)
                elif isinstance(src_complex, ComplexFontName):
                    # ComplexFontName is immutable, so it is not cloned.
                    new_value = src_complex
                else:
                    # The attribute just has to be cloned.
                    new_value = src_complex.deep_clone_complex_attr()
            elif isinstance(src_value, AttrBoolEx):
                new_value = src_value.resolve_fetch_attr(dst_attrs, key)
            else:
                # All other attributes are treated as immutable; no deep clone.
                new_value = src_value

            if entry_saver is not None:
                entry_saver.save(dst_attrs, key, new_value)
            else:
                dst_attrs[key] = new_value
            return

        if dstAttrs is None:
            raise ArgumentNullException("dstAttrs")

        if isinstance(isAllowDefault, bool):
            if isAllowDefault:
                defaults = self.get_defaults()
                defaults.expand_to(dstAttrs)
            self.expand_to(dstAttrs)
            return

        entry_saver = None if isAllowDefault is ... else isAllowDefault
        for i in range(self.count):
            key = self.get_key(i)
            src_value = self.get_by_index(i)
            AttrCollection.expand_to(dstAttrs, key, src_value, entry_saver)

    def expand_to_inclusive(self, dstAttrs: AttrCollection, *keys: int) -> None:
        from aspose.words_foss.model.formatting.attrcollection import AttrCollection

        if dstAttrs is None:
            raise ArgumentNullException("dstAttrs")

        for key in keys:
            src_value = self[key]
            if src_value is not None:
                AttrCollection.expand_to(dstAttrs, key, src_value, None)

    def fetch_attr(self, key: int) -> object:
        value = self.get_direct_attr(key)
        return value if value is not None else self.fetch_inherited_attr(key)

    def get_keys(self) -> list[int]:
        count = self.count
        keys = [0] * count
        for i in range(count):
            keys[i] = self.get_key(i)
        return keys

    @overload
    def mirror_to(self, dst: AttrCollection, key: int, /) -> None: ...
    @overload
    def mirror_to(self, dst: AttrCollection, /, *keys: int) -> None: ...
    def mirror_to(self, dst: AttrCollection, /, *keys: int) -> None:
        if len(keys) == 1 and isinstance(keys[0], list):
            keys = keys[0]
        for key in keys:
            value = self.get_direct_attr(key)
            if value is not None:
                dst.set_attr(key, value)
            else:
                dst.remove(key)

    def move_to(self, dst: AttrCollection, key: int) -> None:
        value = self.get_direct_attr(key)
        if value is not None:
            self.remove(key)
            dst.set_attr(key, value)

    @property
    def pool_item(self) -> InternPoolItem:
        return self._AttrCollection__pool_item

    @pool_item.setter
    def pool_item(self, value: InternPoolItem) -> None:
        self._AttrCollection__pool_item = value

    def remove(self, key: int) -> None:
        self.before_change()
        SortedShortListIntegerFallback.remove(self, key)

    def remove_ignorable_on_collapse_values(self) -> None:
        from aspose.words_foss.model.formatting.attrcollection import AttrCollection

        for key in self.get_keys():
            if AttrCollection.is_ignored_on_collapse(key):
                self.remove(key)

    @overload
    def set_attr(self, key: int, value: object, /) -> None: ...
    @overload
    def set_attr(self, key: int, value: object, isNonDefault: bool, /) -> None: ...
    def set_attr(self, key: int, value: object, isNonDefault: bool = ..., /) -> None:
        if isNonDefault is ...:
            self.before_change()
            SortedShortListIntegerFallback.__setitem__(self, key, value)
        elif isNonDefault:
            self.set_attr(key, value)
        else:
            self.remove(key)

    def set_attr_if_not_default(self, key: int, value: object) -> None:
        default_value = self.fetch_inherited_attr(key)
        if default_value is None or value != default_value:
            self.set_attr(key, value)

    def set_attr_if_not_null(self, key: int, value: object) -> None:
        if value is not None:
            self.set_attr(key, value)

    def set_attr_no_override(self, key: int, value: object) -> None:
        if not self.contains_key(key):
            self.set_attr(key, value)

    def __getitem__(self, key: int) -> object:
        pi = self._AttrCollection__pool_item
        if pi is not None and pi.Pr is not self:
            return pi.Pr[key]
        values = self._SortedShortListIntegerFallback__values
        if values is None:
            return None
        size = self._SortedShortListIntegerFallback__size
        keys = self._SortedShortListIntegerFallback__keys
        if keys is None:
            if key > 32767:
                return None
            key = ((key + 32768) & 0xFFFF) - 32768  # (short)key
            keys = self._SortedShortListIntegerFallback__short_keys
        i = _bisect_left(keys, key, 0, size)
        return values[i] if i < size and keys[i] == key else None

    def __setitem__(self, key: int, value: object) -> None:
        self.before_change()
        SortedShortListIntegerFallback.__setitem__(self, key, value)