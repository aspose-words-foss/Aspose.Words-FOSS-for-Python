from __future__ import annotations
import os
import typing
import uuid

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from dotnet.encoding import MemoryStream
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')


class TempFiler:
    def __init__(self, tempFolder: str) -> None:
        self.__temp_files: list[TempFiler.TempFile] = []
        self.__temp_folder: str = tempFolder

    def cleanup(self) -> None:
        for temp_file in self.__temp_files:
            temp_file.stream.close()
            try:
                os.remove(temp_file.filename)
            except FileNotFoundError:
                # File.Delete does not fail when the file is already gone.
                pass

    def get_new_stream(self) -> typing.IO[bytes]:
        if self.is_temp_files_enabled:
            # Temporary file is required for stream.
            file_name = os.path.join(self.__temp_folder, str(uuid.uuid4()) + ".tmp")
            stream = open(file_name, "w+b")
            self.__temp_files.append(TempFiler.TempFile(stream, file_name))
        else:
            # Temporary files are not required so create in memory stream.
            stream = MemoryStream()

        return stream

    @property
    def is_temp_files_enabled(self) -> bool:
        return stringutil.has_chars(self.__temp_folder)

    class TempFile:
        def __init__(self, stream: typing.IO[bytes], filename: str) -> None:
            self.__stream: typing.IO[bytes] = stream
            self.__filename: str = filename

        @property
        def filename(self) -> str:
            return self.__filename

        @property
        def stream(self) -> typing.IO[bytes]:
            return self.__stream