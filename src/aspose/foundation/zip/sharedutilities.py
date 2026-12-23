from __future__ import annotations
import datetime
import os
import re
import time
import typing
from typing import overload

from aspose.foundation.zip.badreadexception import BadReadException
from dotnet.encoding import Encoding
from dotnet.exceptions import ArgumentOutOfRangeException, IOException
from aspose.foundation.crypto.digestalgorithm import DigestAlgorithm
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.crypto import cryptoutilpal
    from aspose.foundation.crypto import digestalgorithm
    from dotnet.encoding import streams
    from dotnet.exceptions import Exception
    from dotnet.exceptions import IndexOutOfRangeException
    from aspose.foundation.crypto.irandomgenerator import IRandomGenerator
    from aspose.foundation.common.zipexception import ZipException
else:
    cryptoutilpal = _lazy_import(globals(), 'cryptoutilpal', 'aspose.foundation.crypto', 'cryptoutilpal')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')
    ZipException = _lazy_import(globals(), 'ZipException', 'aspose.foundation.common.zipexception', 'ZipException')


def _new_date_time(year, month, day, hour, minute, second):
    try:
        return datetime.datetime(year, month, day, hour, minute, second)
    except ValueError:
        raise ArgumentOutOfRangeException() from None


class SharedUtilities:
    __ibm_437: Encoding = Encoding.get_encoding("IBM437")
    __utf_8: Encoding = Encoding.get_encoding("UTF-8")
    __rnd: IRandomGenerator | None = None

    def __init__(self) -> None:
        pass

    @staticmethod
    def adjust_time_dot_net_to_win_32(time: datetime.datetime) -> datetime.datetime:
        return time

    @staticmethod
    def adjust_time_win_32_to_dot_net(time: datetime.datetime) -> datetime.datetime:
        return time

    @staticmethod
    def date_time_to_packed(time: datetime.datetime) -> int:
        # The naive datetime is already local time, so ToLocalTime is the identity.
        time = SharedUtilities.adjust_time_win_32_to_dot_net(time)
        # see http://www.vsft.com/hal/dostime.htm for the format
        packed_date = (
            (time.day & 0x0000001F)
            | ((time.month << 5) & 0x000001E0)
            | (((time.year - 1980) << 9) & 0x0000FE00)
        ) & 0xFFFF
        packed_time = (
            ((time.second // 2) & 0x0000001F)
            | ((time.minute << 5) & 0x000007E0)
            | ((time.hour << 11) & 0x0000F800)
        ) & 0xFFFF
        result = ((packed_date << 16) & 0xFFFFFFFF) | packed_time
        return ((result + 0x80000000) & 0xFFFFFFFF) - 0x80000000

    @staticmethod
    def find_signature(stream: typing.IO[bytes], SignatureToFind: int) -> int:
        starting_position = stream.tell()

        BATCH_SIZE = 65536
        target_bytes = [0] * 4
        target_bytes[0] = (SignatureToFind >> 24) & 0xFF
        target_bytes[1] = ((SignatureToFind & 0x00FF0000) >> 16) & 0xFF
        target_bytes[2] = ((SignatureToFind & 0x0000FF00) >> 8) & 0xFF
        target_bytes[3] = SignatureToFind & 0x000000FF
        batch = [0] * BATCH_SIZE
        success = False

        while True:
            n = streams.read(stream, batch, 0, len(batch))
            if n != 0:
                for i in range(n):
                    if batch[i] == target_bytes[3]:
                        cur_position = stream.tell()
                        stream.seek(i - n, os.SEEK_CUR)

                        # workitem 7711
                        sig = SharedUtilities.read_signature(stream)

                        success = (sig == SignatureToFind)
                        if not success:
                            stream.seek(cur_position, os.SEEK_SET)
                        else:
                            break  # out of for loop
            else:
                break

            if success:
                break

        if not success:
            stream.seek(starting_position, os.SEEK_SET)
            return -1  # or throw?

        # subtract 4 for the signature.
        bytes_read = (stream.tell() - starting_position) - 4
        return bytes_read

    @staticmethod
    def generate_random_string_impl(length: int, delta: int) -> str:
        want_mixed_case = (delta == 0)

        a = ["\0"] * length
        for i in range(length):
            if want_mixed_case:
                delta = 65 if SharedUtilities.get_random_int(2) == 0 else 97
            a[i] = SharedUtilities.get_one_random_char(delta)

        result = "".join(a)
        return result

    @staticmethod
    def get_one_random_char(delta: int) -> str:
        # delta == 65 means uppercase
        # delta == 97 means lowercase
        return chr((SharedUtilities.get_random_int(26) + delta) & 0xFFFF)

    @staticmethod
    def get_random_int(maxValue: int) -> int:
        if SharedUtilities.__rnd is None:
            SharedUtilities.__rnd = cryptoutilpal.create_random_generator(DigestAlgorithm.Sha256)
        data = [0] * 4
        SharedUtilities.__rnd.next_bytes(data)
        value = int.from_bytes(bytes(b & 0xFF for b in data), "little", signed=True)
        return abs(value) % maxValue

    @staticmethod
    def get_temp_filename() -> str:
        while True:
            candidate = "DotNetZip-" + SharedUtilities.generate_random_string_impl(8, 97) + ".tmp"
            if not os.path.isfile(candidate):
                break
        return candidate

    @staticmethod
    def normalize_fwd_slash_path(path: str) -> str:
        if path.startswith("./"):
            path = path[2:]
        path = path.replace("/./", "/")
        pattern = re.compile(r"^(.*/)b?([^/\\.]+/\\.\\./)(.+)$")
        path = pattern.sub(r"\g<1>\g<3>", path)
        return path

    @staticmethod
    def normalize_path(path: str) -> str:
        # remove leading single dot slash
        if path.startswith(".\\"):
            path = path[2:]

        # remove intervening dot-slash
        path = path.replace("\\.\\", "\\")

        # remove double dot when preceded by a directory name
        pattern = re.compile(r"^(.*\\)?([^\\\.]+\\\.\.\\)(.+)$")
        path = pattern.sub(r"\g<1>\g<3>", path)
        return path

    @staticmethod
    def packed_to_date_time(packedDateTime: int) -> datetime.datetime:
        # workitem 7074 & workitem 7170
        if packedDateTime == 0xFFFF or packedDateTime == 0:
            return datetime.datetime(1995, 1, 1, 0, 0, 0, 0)  # return a fixed date when none is supplied.

        packed_time = ((packedDateTime & 0x0000FFFF) + 0x8000 & 0xFFFF) - 0x8000
        packed_date = ((((packedDateTime & 0xFFFF0000) >> 16) + 0x8000) & 0xFFFF) - 0x8000

        year = 1980 + ((packed_date & 0xFE00) >> 9)
        month = (packed_date & 0x01E0) >> 5
        day = packed_date & 0x001F

        hour = (packed_time & 0xF800) >> 11
        minute = (packed_time & 0x07E0) >> 5
        second = (packed_time & 0x001F) * 2

        # validation and error checking.
        # this is not foolproof but will catch most errors.
        if second >= 60:
            minute += 1
            second = 0

        if minute >= 60:
            hour += 1
            minute = 0

        if hour >= 24:
            day += 1
            hour = 0

        d = datetime.datetime.now()
        success = False
        try:
            d = _new_date_time(year, month, day, hour, minute, second)
            success = True
        except ArgumentOutOfRangeException:
            if year == 1980 and month == 0 and day == 0:
                try:
                    d = _new_date_time(1980, 1, 1, hour, minute, second)
                    success = True
                except ArgumentOutOfRangeException:
                    try:
                        d = _new_date_time(1980, 1, 1, 0, 0, 0)
                        success = True
                    except ArgumentOutOfRangeException:
                        # RK This is not our code, let's keep it like it is.
                        pass
            # workitem 8814
            # my god, I can't believe how many different ways applications
            # can mess up a simple date format.
            else:
                try:
                    while year < 1980:
                        year += 1
                    while year > 2030:
                        year -= 1
                    while month < 1:
                        month += 1
                    while month > 12:
                        month -= 1
                    while day < 1:
                        day += 1
                    while day > 28:
                        day -= 1
                    while minute < 0:
                        minute += 1
                    while minute > 59:
                        minute -= 1
                    while second < 0:
                        second += 1
                    while second > 59:
                        second -= 1
                    d = _new_date_time(year, month, day, hour, minute, second)
                    success = True
                except ArgumentOutOfRangeException:
                    # RK This is not our code, let's keep it like it is.
                    pass
        if not success:
            msg = f"y({year}) m({month}) d({day}) h({hour}) m({minute}) s({second})"
            raise ZipException(f"Bad date/time format in the zip file. ({msg})")
        return d

    @staticmethod
    def read_int(s: typing.IO[bytes]) -> int:
        return SharedUtilities.read_four_bytes(
            s, "Could not read block - no data!  (position 0x{0:X8})"
        )

    @staticmethod
    def read_signature(s: typing.IO[bytes]) -> int:
        x = 0
        try:
            x = SharedUtilities.read_four_bytes(s, "nul")
        except BadReadException:
            # RK This is not our code, let's keep it like it is.
            pass
        return x

    @staticmethod
    def read_with_retry(s: typing.IO[bytes], buffer: list[int], offset: int, count: int, FileName: str) -> int:
        n = 0
        done = False
        retries = 0
        while not done:
            try:
                n = streams.read(s, buffer, offset, count)
                done = True
            except IOException as ioexc1:
                # In Xamarin.Android SecurityPermissionFlag.UnmanagedCode is obsolete, so do not use it,
                # instead use Exception.HResult to check ERROR_LOCK_VIOLATION
                hresult = ioexc1.h_result & 0xFFFF
                if hresult != 0x21:  # ERROR_LOCK_VIOLATION
                    raise IOException(f"Cannot read file {FileName}", ioexc1)
                retries += 1
                if retries > 10:
                    offset_hex = format(offset & 0xFFFFFFFF, "08X")
                    raise IOException(
                        f"Cannot read file {FileName}, at offset 0x{offset_hex} after 10 retries",
                        ioexc1,
                    )

                # max time waited on last retry = 250 + 10*550 = 5.75s
                # aggregate time waited after 10 retries: 250 + 55*550 = 30.5s
                time.sleep((250 + retries * 550) / 1000)
        return n

    @staticmethod
    def string_from_buffer(buf: list[int], encoding: Encoding) -> str:
        # this form of the GetString() method is required for .NET CF compatibility
        s = encoding.get_string(buf, 0, len(buf))
        return s

    @overload
    @staticmethod
    def string_to_byte_array(value: str, encoding: Encoding, /) -> list[int]: ...
    @overload
    @staticmethod
    def string_to_byte_array(value: str, /) -> list[int]: ...
    @staticmethod
    def string_to_byte_array(value: str, encoding: Encoding = ..., /) -> list[int]:
        if encoding is ...:
            encoding = SharedUtilities.__ibm_437
        a = encoding.get_bytes(value)
        return a

    @staticmethod
    def trim_volume_and_swap_slashes(pathName: str) -> str:
        if pathName is None or len(pathName) == 0:
            return pathName

        if len(pathName) < 2:
            return pathName.replace("\\", "/")

        if pathName[1] == ":":
            if len(pathName) < 3:
                raise IndexOutOfRangeException()
            if pathName[2] == "\\":
                pathName = pathName[3:]

        return pathName.replace("\\", "/")

    @staticmethod
    def utf_8_string_from_buffer(buf: list[int]) -> str:
        return SharedUtilities.string_from_buffer(buf, SharedUtilities.__utf_8)

    @staticmethod
    def hr_for_exception(ex1: Exception) -> int:
        # Marshal.GetHRForException gives E_FAIL for an exception without an HResult
        return getattr(ex1, "h_result", 0x80004005) & 0xFFFFFFFF

    @staticmethod
    def read_four_bytes(s: typing.IO[bytes], message: str) -> int:
        block = [0] * 4
        n = streams.read(s, block, 0, len(block))
        if n != len(block):
            position = s.tell()
            text = message.replace(
                "{0:X8}", format(position & 0xFFFFFFFFFFFFFFFF, "08X")
            ).replace("{0}", str(position))
            raise BadReadException(text)
        data = (((block[3] * 256 + block[2]) * 256 + block[1]) * 256 + block[0])
        return ((data + 0x80000000) & 0xFFFFFFFF) - 0x80000000