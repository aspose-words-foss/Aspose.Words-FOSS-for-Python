from __future__ import annotations

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fielddatabasedatatable import FieldDatabaseDataTable
else:
    FieldDatabaseDataTable = _lazy_import(globals(), 'FieldDatabaseDataTable', 'aspose.words_foss.model.fields.fielddatabasedatatable', 'FieldDatabaseDataTable')


class FieldDatabaseUtils:
    __bound: int = 16

    class ResultDataTableBuilder:
        def __init__(self, source: FieldDatabaseDataTable) -> None:
            self.__source: FieldDatabaseDataTable = source
            self.__rows: list[int] = []

        def append(self, index: int) -> None:
            if index >= 1 and index <= self.source_count:
                self.__rows.append(index - 1)

        def append_all(self) -> None:
            self.append_range(1, self.source_count)

        def append_first(self) -> None:
            self.append(1)

        def append_from(self, from_: int) -> None:
            self.append_range(from_, self.source_count)

        def append_last(self) -> None:
            self.append(self.source_count)

        def append_range(self, from_: int, to: int) -> None:
            for i in range(from_, to + 1):
                self.append(i)

        def append_to(self, to: int) -> None:
            self.append_range(1, to)

        def build(self) -> FieldDatabaseDataTable:
            if len(self.__rows) == 0:
                return FieldDatabaseDataTable()

            if self.return_source():
                return self.__source

            clone = FieldDatabaseDataTable(*self.__source.column_names)
            for row in self.__rows:
                clone.rows.append(self.__source.rows[row])

            return clone

        def return_source(self) -> bool:
            if len(self.__rows) != len(self.__source.rows):
                return False

            for i in range(len(self.__rows)):
                if self.__rows[i] != i:
                    return False

            return True

        @property
        def source_count(self) -> int:
            return len(self.__source.rows)

    @staticmethod
    def trim_bound(builder: FieldDatabaseUtils.ResultDataTableBuilder, number: int) -> None:
        count = number - FieldDatabaseUtils.__bound
        for i in range(count):
            index = builder.source_count - number + i
            if index < 1:
                index = 1
            builder.append(index)

        builder.append_last()

    @staticmethod
    def trim_end(builder: FieldDatabaseUtils.ResultDataTableBuilder, lastRecord: int) -> None:

        if lastRecord < 0:
            builder.append_all()
        elif lastRecord == 0:
            builder.append_last()
            builder.append_first()
        else:
            # lastRecord > 0
            builder.append_range(1, lastRecord)

    @staticmethod
    def trim_negative_start_end(
        builder: FieldDatabaseUtils.ResultDataTableBuilder,
        firstRecord: int,
        lastRecord: int,
    ) -> None:

        firstRecord = -firstRecord
        lastRecord = -lastRecord

        if firstRecord == 1:
            builder.append_all()
        elif firstRecord < FieldDatabaseUtils.__bound and lastRecord == 1:
            count = firstRecord + 1
            for i in range(count):
                index = builder.source_count - count + 1 + i
                if index < 1:
                    index = 1
                builder.append(index)

            builder.append_all()
        elif firstRecord < FieldDatabaseUtils.__bound and lastRecord < FieldDatabaseUtils.__bound:
            FieldDatabaseUtils.trim_start_end_negative_range(builder, firstRecord, lastRecord)
        elif firstRecord <= FieldDatabaseUtils.__bound and lastRecord <= FieldDatabaseUtils.__bound:
            builder.append_last()
        elif firstRecord > FieldDatabaseUtils.__bound and lastRecord > FieldDatabaseUtils.__bound:
            FieldDatabaseUtils.trim_start_end_negative_range(builder, firstRecord, lastRecord)
        elif firstRecord > FieldDatabaseUtils.__bound:
            FieldDatabaseUtils.trim_bound(builder, firstRecord)
        else:
            # lastRecord > bound
            FieldDatabaseUtils.trim_bound(builder, lastRecord)

    @staticmethod
    def trim_records(
        dataTable: FieldDatabaseDataTable,
        firstRecord: int,
        lastRecord: int,
    ) -> FieldDatabaseDataTable:
        builder = FieldDatabaseUtils.ResultDataTableBuilder(dataTable)

        if firstRecord == -2147483648 and lastRecord == -2147483648:
            builder.append_all()
        elif firstRecord == -2147483648:
            FieldDatabaseUtils.trim_end(builder, lastRecord)
        elif lastRecord == -2147483648:
            FieldDatabaseUtils.trim_start(builder, firstRecord)
        else:
            FieldDatabaseUtils.trim_start_end(builder, firstRecord, lastRecord)

        return builder.build()

    @staticmethod
    def trim_start(builder: FieldDatabaseUtils.ResultDataTableBuilder, firstRecord: int) -> None:

        if firstRecord == -1:
            builder.append_all()
        elif firstRecord < -1:
            FieldDatabaseUtils.trim_bound(builder, -firstRecord)
        elif firstRecord > 0:
            builder.append_from(firstRecord)
        else:
            # firstRecord == 0: empty
            pass

    @staticmethod
    def trim_start_end(
        builder: FieldDatabaseUtils.ResultDataTableBuilder,
        firstRecord: int,
        lastRecord: int,
    ) -> None:

        if firstRecord > 0 and lastRecord > 0:
            if firstRecord < lastRecord:
                builder.append_range(firstRecord, lastRecord)
            else:
                # firstRecord >= lastRecord
                builder.append_range(lastRecord, firstRecord)
        elif firstRecord == 0:
            # empty
            pass
        elif lastRecord == 0:
            if firstRecord > 0:
                builder.append_last()
                builder.append_to(firstRecord)
            elif firstRecord == -1:
                builder.append_first()
            else:
                # firstRecord < -1
                builder.append_last()
                builder.append_all()
        elif firstRecord > 0:
            builder.append_from(firstRecord)
        elif lastRecord > 0:
            if firstRecord == -1:
                builder.append_to(lastRecord)
            else:
                # firstRecord < -1
                builder.append_from(lastRecord)
        else:
            # firstRecord < 0 and lastRecord < 0
            FieldDatabaseUtils.trim_negative_start_end(builder, firstRecord, lastRecord)

    @staticmethod
    def trim_start_end_negative_range(
        builder: FieldDatabaseUtils.ResultDataTableBuilder,
        firstRecord: int,
        lastRecord: int,
    ) -> None:
        if firstRecord < lastRecord:
            from_ = builder.source_count - lastRecord
            to = builder.source_count - firstRecord
        else:
            from_ = builder.source_count - firstRecord
            to = builder.source_count - lastRecord

        count = to - from_ + 1

        for i in range(count):
            index = from_ + i
            if index < 1:
                index = 1
            builder.append(index)