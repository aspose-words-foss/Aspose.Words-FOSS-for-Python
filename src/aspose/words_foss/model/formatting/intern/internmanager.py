from __future__ import annotations

from enum import IntEnum
from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
from aspose.words_foss.model.styles.styletype import StyleType
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.foundation.collections import dictionaryextension
    from aspose.words_foss.model.formatting.icomplexattr import IComplexAttr
    from aspose.words_foss.model.formatting.intern.internablecomplexattr import InternableComplexAttr
    from aspose.words_foss.model.formatting.intern.internpoolitem import InternPoolItem
    from aspose.words_foss.model.formatting.intern.internstate import InternState
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    IComplexAttr = _lazy_import(globals(), 'IComplexAttr', 'aspose.words_foss.model.formatting.icomplexattr', 'IComplexAttr')
    InternableComplexAttr = _lazy_import(globals(), 'InternableComplexAttr', 'aspose.words_foss.model.formatting.intern.internablecomplexattr', 'InternableComplexAttr')
    InternPoolItem = _lazy_import(globals(), 'InternPoolItem', 'aspose.words_foss.model.formatting.intern.internpoolitem', 'InternPoolItem')
    InternState = _lazy_import(globals(), 'InternState', 'aspose.words_foss.model.formatting.intern.internstate', 'InternState')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')

if TYPE_CHECKING:
    from aspose.words_foss.model.formatting.attrcollection import AttrCollection
    from aspose.words_foss.model.tables.cell import Cell
    from aspose.words_foss.model.document.document import Document
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.text.paragraph import Paragraph
    from aspose.words_foss.model.tables.row import Row
    from aspose.words_foss.model.text.run import Run


class InternManager(DocumentVisitor):
    class Mode(IntEnum):
        Add = 0
        Remove = 1

        @classmethod
        def _missing_(cls, value):
            if not isinstance(value, int):
                return None
            member = int.__new__(cls, value)
            member._name_ = str(value)
            member._value_ = value
            return member

    def __init__(self) -> None:
        super().__init__()
        self.CalledCount: int = 0
        self.InternedCount: int = 0
        self.PooledCount: int = 0
        self.ComplexCount: int = 0
        self.EmptyCount: int = 0
        self.RepeatedCount: int = 0
        self.UnPooledCount: int = 0
        self.UnInternedCount: int = 0
        self.Id: int = 1
        self.__mode: InternManager.Mode = InternManager.Mode.Add
        self.__pool: dict[AttrCollection, InternPoolItem] = {}

    # The document overload is the static entry point. The collection overload
    # needs the manager's state, so process() reaches it through the instance.
    @overload
    @staticmethod
    def add(doc: DocumentBase, /) -> None: ...
    @overload
    def add(self, pr: AttrCollection, /) -> None: ...
    def add(doc, pr: AttrCollection = ..., /) -> None:
        if pr is not ...:
            doc.__add_pr(pr)
            return
        if doc.InternManager is None:
            doc.InternManager = InternManager()

        doc.InternManager.__mode = InternManager.Mode.Add
        doc.accept(doc.InternManager)

    @property
    def pool(self) -> dict[AttrCollection, InternPoolItem]:
        return self.__pool

    def process(self, pr: AttrCollection) -> None:
        if self.__mode == InternManager.Mode.Add:
            self.__add_pr(pr)
        else:
            self.__remove_pr(pr)

    def __add_pr(self, pr: AttrCollection) -> None:
        self.CalledCount += 1

        # Do not intern empty collections.
        if pr.count == 0:
            self.EmptyCount += 1
            return

        # Do not intern already interned collection.
        if pr.intern_state != InternState.None_:
            self.RepeatedCount += 1
            return

        has_complex_attrs = False
        for i in range(pr.count):
            src_value = pr.get_by_index(i)

            if isinstance(src_value, IComplexAttr):
                has_complex_attrs = True

                # Don't know how to handle inherited values.
                if (not isinstance(src_value, InternableComplexAttr)) or src_value.is_inherited_complex_attr:
                    self.ComplexCount += 1
                    return

        if has_complex_attrs:
            self.ComplexCount += 1

        pool_item = dictionaryextension.get_value_or_null(self.__pool, pr)

        # Attach all complex attrs to collection.
        for i in range(pr.count):
            src_value = pr.get_by_index(i)

            if isinstance(src_value, InternableComplexAttr):
                src_value.attach(pr)

        if pool_item is None:
            pool_item = InternPoolItem(self)
            pool_item.Pr = pr
            pool_item.Id = self.Id
            self.Id += 1
            self.__pool[pr] = pool_item

            self.PooledCount += 1

            pool_count = len(self.__pool)
        else:
            pool_item.RefCount += 1
            pr.clear()

            self.InternedCount += 1

        pr.pool_item = pool_item

    def __remove_pr(self, pr: AttrCollection) -> None:
        state = pr.intern_state

        if state == InternState.Interned:
            self.un_intern(pr)
        elif state == InternState.Pooled:
            self.un_pool(pr)
        elif state == InternState.None_:
            # Do nothing
            pass
        else:
            pass

    @overload
    @staticmethod
    def remove(doc: DocumentBase, /) -> None: ...
    @overload
    def remove(self, pr: AttrCollection, /) -> None: ...
    def remove(doc, pr: AttrCollection = ..., /) -> None:
        if pr is not ...:
            doc.__remove_pr(pr)
            return
        if doc.InternManager is None:
            return

        doc.InternManager.__mode = InternManager.Mode.Remove
        doc.accept(doc.InternManager)

        doc.InternManager = None

    def un_intern(self, pr: AttrCollection) -> None:
        self.UnInternedCount += 1

        pool_item = pr.pool_item
        pool_item.RefCount -= 1

        pr.pool_item = None

        for i in range(pool_item.Pr.count):
            key = pool_item.Pr.get_key(i)
            src_value = pool_item.Pr.get_by_index(i)

            if isinstance(src_value, InternableComplexAttr):

                complex_attr = src_value
                if not complex_attr.is_inherited_complex_attr:
                    dst_value = complex_attr.deep_clone_complex_attr()
                    dst_value.detach()
                    pr[key] = dst_value
            else:
                # We should not have IComplexAttr which are not inherited from InternableComplexAttr.

                pr[key] = src_value

    def un_pool(self, pr: AttrCollection) -> None:
        self.UnPooledCount += 1

        pool_item = dictionaryextension.get_value_or_null(self.__pool, pr)
        pr.pool_item = None
        self.__pool.pop(pr, None)

        if pool_item.RefCount != 0:
            # We need to preserve attributes in pool.
            new_pr = attrcollectionextension.clone(pr)

            pool_item.Pr = new_pr
            self.__pool[new_pr] = pool_item
            new_pr.pool_item = pool_item

        # Otherwise this is the only instance, and the item is simply unpooled.

    def visit_cell_start(self, cell: 'Cell') -> VisitorAction:
        cell.document.InternManager.process(cell.cell_pr)
        return VisitorAction.Continue

    def visit_document_start(self, doc: 'Document') -> VisitorAction:
        for style in doc.styles:
            doc.InternManager.process(style.run_pr)

            if style.type_ == StyleType.Paragraph:
                doc.InternManager.process(style.para_pr)

            if style.type_ == StyleType.Table:
                doc.InternManager.process(style.table_pr)

        for list_def in doc.lists.list_defs:
            for level in list_def.levels:
                doc.InternManager.process(level.run_pr)
                doc.InternManager.process(level.para_pr)

        return VisitorAction.Continue

    def visit_paragraph_start(self, para: 'Paragraph') -> VisitorAction:
        para.document.InternManager.process(para.para_pr)
        para.document.InternManager.process(para.paragraph_break_run_pr)
        return VisitorAction.Continue

    def visit_row_start(self, row: 'Row') -> VisitorAction:
        row.document.InternManager.process(row.table_pr)
        return VisitorAction.Continue

    def visit_run(self, run: 'Run') -> VisitorAction:
        run.document.InternManager.process(run.run_pr)
        return VisitorAction.Continue
