from __future__ import annotations
import copy
from typing import Iterator, overload

from aspose.words_foss.model.lists.list import List
from aspose.words_foss.model.drawing.shape import Shape
from aspose.words_foss.model.styles.styletype import StyleType
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.inttointdictionary import IntToIntDictionary
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.importing.importcontext import ImportContext
    from aspose.words_foss.model.importing.importformatmode import ImportFormatMode
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
    from aspose.words_foss.model.lists.listdef import ListDef
    from aspose.words_foss.model.lists.listlevel import ListLevel
    from aspose.words_foss.model.lists.listtemplate import ListTemplate
    from aspose.words_foss.model.lists.listtype import ListType
    from aspose.words_foss.model.styles.style import Style
    from aspose.words_foss.model.document.uniqueidmanager import UniqueIdManager
    from aspose.words_foss.model.styles import styleindex
else:
    IntToIntDictionary = _lazy_import(globals(), 'IntToIntDictionary', 'aspose.foundation.collections.auto.inttointdictionary', 'IntToIntDictionary')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    ImportContext = _lazy_import(globals(), 'ImportContext', 'aspose.words_foss.model.importing.importcontext', 'ImportContext')
    ImportFormatMode = _lazy_import(globals(), 'ImportFormatMode', 'aspose.words_foss.model.importing.importformatmode', 'ImportFormatMode')
    ListType = _lazy_import(globals(), 'ListType', 'aspose.words_foss.model.lists.listtype', 'ListType')
    Style = _lazy_import(globals(), 'Style', 'aspose.words_foss.model.styles.style', 'Style')
    UniqueIdManager = _lazy_import(globals(), 'UniqueIdManager', 'aspose.words_foss.model.document.uniqueidmanager', 'UniqueIdManager')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')


class ListCollection_partial_part_1:

    @overload
    def add(self, listTemplate: ListTemplate, /) -> List: ...
    @overload
    def add(self, listStyle: Style, /) -> List: ...
    def add(self, listTemplate: ListTemplate | Style, /) -> List:
        if listTemplate is not None and not isinstance(listTemplate, Style):
            from aspose.words_foss.model.lists import listfactory
            return listfactory.create_list(self, listTemplate)

        list_style = listTemplate
        if list_style is None:
            raise ArgumentNullException("listStyle")
        if list_style.document is not self.document:
            raise ArgumentException("The list style belongs to a different document.")
        if list_style.type_ != StyleType.List:
            raise ArgumentException("The style is not a list style.")

        # This creates a copy of a list style that does not reference the original list style.
        new_list = self.add_copy(list_style.list)

        # By restoring the reference to the list style we now have got a list definition
        # that reference the list style.
        new_list.list_def.list_style_istd = list_style.istd

        return new_list

    @overload
    def add_copy(self, srcList: List, /) -> List: ...
    @overload
    def add_copy(self, srcList: List, isImport: bool, /) -> List: ...
    def add_copy(self, srcList: List, isImport: bool = ..., /) -> List:
        if isImport is ...:
            isImport = True

        if srcList is None:
            raise ArgumentNullException("srcList")

        is_same_document = (self.document is srcList.document)
        if is_same_document or not isImport:
            # WORDSNET-14595 If we copy lists between different documents,
            # then first try to use existing list with the same 'ListDefId'.
            if not is_same_document:
                new_list = self.find_list_with_equal_def_id_and_overrides(srcList)
                if new_list is not None:
                    return new_list

            # Clone and add the list.
            new_list = srcList.clone(self._ListCollection__document, self.get_next_available_list_id())
            self.add_list(new_list)

            # Clone and add the list definition.
            new_list_def = srcList.list_def.clone(self.document, self.get_next_available_list_def_id())
            self.add_list_def(new_list_def)
            new_list.list_def_id = new_list_def.list_def_id
        else:
            # When the list is from a different document, import it because it might reference paragraph styles.
            context = ImportContext(srcList.document, self.document, ImportFormatMode.UseDestinationStyles)

            # Avoid reusing the list definition of this list
            # because we want to add copy in this method by design.
            context.set_non_reusable_list_def_id(srcList.list_def_id)

            new_list = self.fetch_list_by_list_id(self.import_list(context, srcList.list_id, False))

        # If the list was a definition of a list style or a reference to a list style,
        # break it off because this function creates a standalone copy of a list.
        new_list.list_def.list_style_istd = styleindex.Nil

        return new_list

    def add_picture_bullet(self, shape: Shape) -> int:
        if shape is None:
            raise ArgumentNullException("shape")

        if shape.parent_node is not None:
            raise ArgumentException("The picture bullet shape must have no parent node.")

        if shape.document is not self._ListCollection__document:
            raise ArgumentException("The picture bullet shape must belong to this document.")

        shape.is_picture_bullet = True

        self._ListCollection__picture_bullets.append(shape)
        return len(self._ListCollection__picture_bullets) - 1

    def add_single_level_list(self, listTemplate: ListTemplate) -> List:
        from aspose.words_foss.model.lists import listfactory
        return listfactory.create_single_level_list(self, listTemplate)

    def clear_cached_list_def(self, defId: int) -> None:
        for lst in self._ListCollection__lists:
            if lst.list_def_id == defId:
                lst.clear_list_def_cache()

    def clone(self, dstDocument: DocumentBase, nodeCloningListener: INodeCloningListener) -> 'ListCollection':

        lhs = copy.copy(self)

        lhs._ListCollection__document = dstDocument

        # Since we are copying all lists, all list ids, list def ids and picture bullet ids
        # in the destination document remain the same, so we clone without importing.
        lhs._ListCollection__list_id_translation_table = IntToIntDictionary()

        # Copy lists.
        lhs._ListCollection__lists = []
        for lst in self._ListCollection__lists:
            lhs.add_list(lst.clone(dstDocument, lst.list_id))

        # Copy list definitions.
        lhs._ListCollection__list_defs = []
        for list_def in self._ListCollection__list_defs:
            lhs.add_list_def(list_def.clone(dstDocument, list_def.list_def_id))

        # Copy list bullets.
        lhs._ListCollection__picture_bullets = []
        for shape in self._ListCollection__picture_bullets:
            # We do not import but clone because cloning a complete document.
            dst_shape = shape.clone(True, nodeCloningListener)
            dst_shape.set_document(dstDocument)
            lhs.add_picture_bullet(dst_shape)

        return lhs

    @staticmethod
    def copy_linked_paragraph_style(context: ImportContext, srcLevel: ListLevel, dstLevel: ListLevel) -> None:
        src_linked_style = srcLevel.linked_style
        if src_linked_style is not None:
            dst_linked_style_id = context.dst_styles.copy_style(src_linked_style, context)
            dstLevel.linked_style = context.dst_styles.get_by_istd(dst_linked_style_id, False)

    def copy_list(self, srcListId: int, context: ImportContext) -> int:
        src_list = context.src_lists.get_list_by_list_id(srcListId)
        if src_list is None:
            return 0

        # We must override list definition with the same id, so remove existing one from the destination collection.
        dst_idx = self.get_index_of_list_def_by_list_def_id(src_list.list_def_id)
        # WORDSNET-17878 Skip removing of the list definition when it was imported previously from the source.
        if dst_idx != -1 and not context.imported_list_def_ids.contains_key(src_list.list_def_id):
            self.list_defs.pop(dst_idx)

        # ListDefId that equals to some id in source collection was removed from the destination collection above,
        # so there is nothing to reuse. But let's set this id to non-reusable value to speed up import.
        context.set_non_reusable_list_def_id(src_list.list_def_id)

        is_imported = self.import_list_core(context, src_list)
        dst_list = context.dst_lists.get_list_by_list_id(context.imported_list_ids[srcListId])

        if not is_imported:
            return dst_list.list_id

        # If the list that is being copied is a definition or a reference to a list style, copy the list style.
        if src_list.style is not None:
            dst_list.list_def.list_style_istd = context.dst_styles.copy_style(src_list.style, context)

        # Perform per-level copying tasks.
        src_levels = src_list.list_def.levels
        dst_levels = dst_list.list_def.levels
        for i in range(src_levels.count):
            src_level = src_levels[i]
            dst_level = dst_levels[i]
            self.copy_linked_paragraph_style(context, src_level, dst_level)

        return dst_list.list_id

    def fetch_list_def_by_list_def_id(self, listDefId: int) -> ListDef:
        i = self.get_index_of_list_def_by_list_def_id(listDefId)

        if i >= 0:
            return self.get_list_def_by_index(i)

        # A non existent list definition was requested. MS Word seems to default to the first
        # list definition and so do we (but only if it does exist). Otherwise create and return
        # an empty ListDef.
        if self.list_def_count > 0:
            return self.get_list_def_by_index(0)
        return self.add_empty_list_def(ListType.HybridMultiLevel, listDefId)

    def find_list_with_equal_def_id_and_overrides(self, refList: List) -> List:
        found_list = None

        for lst in self._ListCollection__lists:
            if lst.list_def_id == refList.list_def_id and lst.overrides.equals(refList.overrides):
                # Prefer a list with the same DurableId to return.
                if lst.durable_id == refList.durable_id:
                    return lst

                found_list = lst

        return found_list

    def get_enumerator(self) -> Iterator[List]:
        return iter(self._ListCollection__lists)

    def __iter__(self):
        return iter(self.get_enumerator())

    def get_index_of_list_def_by_list_def_id(self, listDefId: int) -> int:
        for i in range(self.list_def_count):
            if self.get_list_def_by_index(i).list_def_id == listDefId:
                return i
        return -1

    def get_list_def_by_index(self, index: int) -> ListDef:
        if not (0 <= index < len(self._ListCollection__list_defs)):
            raise ArgumentOutOfRangeException("index")
        return self._ListCollection__list_defs[index]

    def get_list_def_by_list_def_id(self, listDefId: int) -> ListDef:
        def_id_idx = self.get_index_of_list_def_by_list_def_id(listDefId)
        if def_id_idx != -1:
            return self._ListCollection__list_defs[def_id_idx]
        return None

    @staticmethod
    def import_linked_paragraph_style(context: ImportContext, srcLevel: ListLevel, dstLevel: ListLevel) -> None:
        src_linked_style = srcLevel.linked_style
        if src_linked_style is not None:
            # WORDSNET-RESILIENCY 3321 - A document seems to have a list linked to a character style.
            # Added resiliency to avoid importing linked style if it is not a paragraph style.
            if src_linked_style.type_ == StyleType.Paragraph:
                dst_linked_style = context.dst_styles.import_style(context, src_linked_style)
            else:
                dst_linked_style = None

            dstLevel.linked_style = dst_linked_style

    @overload
    def import_list(self, context: ImportContext, srcListId: int, /) -> int: ...
    @overload
    def import_list(self, context: ImportContext, srcListId: int, isImportListStyle: bool, /) -> int: ...
    def import_list(self, context: ImportContext, srcListId: int, isImportListStyle: bool = ..., /) -> int:
        if isImportListStyle is ...:
            isImportListStyle = True


        # WORDSNET-1462 Paragraph style references a non-existing list; return 0 so the
        # imported paragraph style becomes non list.
        src_list = context.src_lists.get_list_by_list_id(srcListId)
        if src_list is None:
            return 0

        is_imported = self.import_list_core(context, src_list)
        dst_list = context.dst_lists.get_list_by_list_id(context.imported_list_ids[srcListId])

        if not is_imported:
            return dst_list.list_id

        # If the list that is being imported is a definition or a reference to a list style, import the list style.
        if isImportListStyle and (src_list.style is not None):
            dst_style = context.dst_styles.import_style(context, src_list.style)

            if src_list.list_def.is_list_style_definition and not context.is_imported(src_list.style):
                # WORDSNET-11757 We must preserve IsListStyleDefinition on import.
                dst_list.list_def_id = dst_style.list.list_def_id
                # Overwrite the cached id for this source list definition.
                context.imported_list_def_ids.remove(src_list.list_def_id)
                context.imported_list_def_ids.add(src_list.list_def_id, dst_list.list_def_id)
                return dst_list.list_id

            dst_list.list_def.list_style_istd = dst_style.istd

        # Perform per-level importing tasks, on the direct list definition data.
        src_levels = src_list.list_def.levels
        dst_levels = dst_list.list_def.levels
        for i in range(src_levels.count):
            src_level = src_levels[i]
            dst_level = dst_levels[i]
            self.import_linked_paragraph_style(context, src_level, dst_level)
            self.import_picture_bullet(context, src_level, dst_level)

        return dst_list.list_id

    def import_list_core(self, context: ImportContext, srcList: List) -> bool:

        # If the list was already imported, just return.
        if context.imported_list_ids.contains_key(srcList.list_id):
            return False

        # WORDSNET-4174 MS Word reuses lists with equal DefIds and equal Overrides.
        if context.can_reuse_list_def_id(srcList.list_def_id):
            dst_list = self.find_list_with_equal_def_id_and_overrides(srcList)

            # WORDSNET-15788 Mimic MSW and re-use only lists which initially were placed in the destination.
            if dst_list is not None and not context.imported_list_def_ids.contains_value(dst_list.list_def_id):
                context.imported_list_ids.add(srcList.list_id, dst_list.list_id)
                return False

        # Clone and add the list object.
        dst_list = srcList.clone(self._ListCollection__document, self.get_next_available_list_id())
        self.add_list(dst_list)
        context.imported_list_ids.add(srcList.list_id, dst_list.list_id)

        # Deal with the list definition.
        src_list_def = srcList.list_def

        # If the list definition was already imported, just return.
        if context.imported_list_def_ids.contains_key(src_list_def.list_def_id):
            dst_list.list_def_id = context.imported_list_def_ids[src_list_def.list_def_id]
            dst_list.clear_list_def_cache()
            return False

        # First try to reuse existing ListDef with the same Id.
        dst_list_def = self.get_list_def_by_list_def_id(src_list_def.list_def_id)
        if dst_list_def is not None and context.can_reuse_list_def_id(src_list_def.list_def_id):
            context.imported_list_def_ids.add(src_list_def.list_def_id, dst_list_def.list_def_id)
            return False

        # Clone and add the list definition object.
        # Generate new ID if same ID already exists in destination collection,
        # otherwise use source ListDefId.
        dst_list_def_id = src_list_def.list_def_id if dst_list_def is None else self.make_unique_list_def_id()

        dst_list_def = src_list_def.clone(self._ListCollection__document, dst_list_def_id)
        self.add_list_def(dst_list_def)

        # Add imported list definition id to the cache so it will not be imported again.
        context.imported_list_def_ids.add(src_list_def.list_def_id, dst_list_def_id)

        # Apply imported list definition to the list.
        dst_list.list_def_id = dst_list_def_id

        return True

    @staticmethod
    def import_picture_bullet(context: ImportContext, srcLevel: ListLevel, dstLevel: ListLevel) -> None:
        if not srcLevel.has_picture_bullet:
            return

        dst_picture_bullet_id = context.imported_picture_bullet_ids[srcLevel.picture_bullet_id]
        if not IntToIntDictionary.is_null_substitute(dst_picture_bullet_id):
            # The picture bullet was already imported, don't import it again.
            dstLevel.picture_bullet_id = dst_picture_bullet_id
        else:
            # The picture bullet was not imported. Import it and add to the document and to the context.
            src_shape = srcLevel.picture_bullet
            dst_shape = context.dst_doc.import_node(src_shape, True)
            dstLevel.picture_bullet_id = context.dst_lists.add_picture_bullet(dst_shape)
            context.imported_picture_bullet_ids.add(srcLevel.picture_bullet_id, dstLevel.picture_bullet_id)

    @property
    def list_def_count(self) -> int:
        return len(self._ListCollection__list_defs)

    def make_unique_list_def_id(self) -> int:
        new_list_def_id = UniqueIdManager.generate_integer()

        # Do not generate zero nsids to avoid collisions with non-existent list definitions that might be set for list.
        while (new_list_def_id == 0) or (self.get_list_def_by_list_def_id(new_list_def_id) is not None):
            new_list_def_id = UniqueIdManager.generate_integer()

        return new_list_def_id

    @property
    def picture_bullet_count(self) -> int:
        return len(self._ListCollection__picture_bullets)

    def set_picture_bullet(self, index: int, value: Shape) -> None:
        if len(self._ListCollection__picture_bullets) == index:
            self._ListCollection__picture_bullets.append(value)
        else:
            if not (0 <= index < len(self._ListCollection__picture_bullets)):
                raise ArgumentOutOfRangeException("index")
            self._ListCollection__picture_bullets[index] = value


from inspect import getattr_static as _static

ListCollection_partial_part_1.add = _api.keywords(_static(ListCollection_partial_part_1, 'add'), False, [['listTemplate'], ['listStyle']])
ListCollection_partial_part_1.add_copy = _api.keywords(_static(ListCollection_partial_part_1, 'add_copy'), False, [['srcList'], ['srcList', 'isImport']])
ListCollection_partial_part_1.add_single_level_list = _api.keywords(_static(ListCollection_partial_part_1, 'add_single_level_list'), False, [['listTemplate']])
