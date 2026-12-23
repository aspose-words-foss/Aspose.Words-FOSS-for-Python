from __future__ import annotations

import os
import random
import shutil
import tempfile
import time

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import Exception
else:
    Exception = _lazy_import(globals(), 'Exception', 'dotnet.exceptions', 'Exception')


class BasePathUtil:
    @staticmethod
    def get_temp_folder_path() -> str:
        folder = ["\0"] * 8
        temp = tempfile.gettempdir()
        for _ in range(11):  # 10 retries
            r = random.Random(int(time.monotonic() * 1000))
            for i in range(len(folder)):
                folder[i] = chr(r.randrange(ord("a"), ord("z") + 1) & 0xFFFF)
            target = os.path.join(temp, "".join(folder))
            if os.path.isfile(target) or os.path.isdir(target):
                continue
            # Here some other process can create target, and we will happily return it anyway
            os.makedirs(target, exist_ok=True)
            return target
        raise Exception("failed to create temporary folder")

    @staticmethod
    def use_temp_folder_path() -> BasePathUtil.DeletePathOnDispose:
        return BasePathUtil.DeletePathOnDispose(BasePathUtil.get_temp_folder_path())

    class DeletePathOnDispose:
        def __init__(self, path: str) -> None:
            self.__path: str = path

        def dispose(self) -> None:
            if self.__path is not None:
                shutil.rmtree(self.__path)
                self.__path = None

        def get_tmp_path(self) -> str:
            return self.__path

        def __enter__(self):
            return self

        def __exit__(self, *exc):
            self.dispose()
