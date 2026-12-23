from __future__ import annotations

from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter


class MonikerBase(ABC):
    _file_moniker_cls_id: str = "00000303-0000-0000-C000-000000000046"
    _item_moniker_cls_id: str = "00000304-0000-0000-C000-000000000046"
    _url_moniker_cls_id: str = "79EAC9E0-BAF9-11CE-8C82-00AA004BA90B"

    @property
    @abstractmethod
    def cls_id(self) -> str:
        raise NotImplementedError

    @staticmethod
    def create(clsId: str) -> MonikerBase:
        from aspose.words_foss.rw.ole.moniker.filemoniker import FileMoniker
        from aspose.words_foss.rw.ole.moniker.itemmoniker import ItemMoniker
        from aspose.words_foss.rw.ole.moniker.urlmoniker import UrlMoniker

        key = str(clsId).lower()
        moniker = None
        if key == MonikerBase._item_moniker_cls_id.lower():
            moniker = ItemMoniker()
        elif key == MonikerBase._file_moniker_cls_id.lower():
            moniker = FileMoniker()
        elif key == MonikerBase._url_moniker_cls_id.lower():
            moniker = UrlMoniker()

        return moniker

    @abstractmethod
    def read(self, reader: BinaryReader) -> None:
        raise NotImplementedError

    @abstractmethod
    def write(self, write: BinaryWriter) -> None:
        raise NotImplementedError