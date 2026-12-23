from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlcnvprbase import DmlCnvPrBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlconnection import DmlConnection
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvholder import DmlNvHolder
else:
    DmlNvHolder = _lazy_import(globals(), 'DmlNvHolder', 'aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvholder', 'DmlNvHolder')


class DmlCnvPrConnectorShape(DmlCnvPrBase):

    def __init__(self) -> None:
        super().__init__()
        self.__connection_end: DmlConnection = None
        self.__connection_start: DmlConnection = None

    @property
    def connection_end(self) -> DmlConnection:
        return self.__connection_end

    @connection_end.setter
    def connection_end(self, value: DmlConnection) -> None:
        self.__connection_end = value

    @property
    def connection_start(self) -> DmlConnection:
        return self.__connection_start

    @connection_start.setter
    def connection_start(self, value: DmlConnection) -> None:
        self.__connection_start = value

    @property
    def holder(self) -> DmlNvHolder:
        return DmlNvHolder.ConnectionShape