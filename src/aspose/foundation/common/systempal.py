import base64
import builtins
import os
import pathlib
import threading
import time
import typing
import urllib.request
from typing import overload

from aspose.foundation.io import streamutil
from aspose.foundation.collections.auto import stringtoobjdictionary
from aspose.foundation.base import stringutil
from aspose.foundation.base import uriutil
from aspose.foundation.common import webrequesthelper
from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
from dotnet.encoding import File, MemoryStream
from dotnet.globalization import CultureInfo
from dotnet.exceptions import (
    ArgumentException,
    InvalidOperationException,
    NotSupportedException,
    SecurityException,
)

__old_cultures: threading.local = threading.local()
__old_ui_cultures: threading.local = threading.local()
__standard_culture: CultureInfo = CultureInfo("en-nz", False)
__system_lcid: int = 0
__test_mode: bool = False


def execute_web_request(requestUri: str, username: str, password: str) -> MemoryStream:
    try:
        web_request = urllib.request.Request(requestUri)
    except NotSupportedException:
        return None

    token = base64.b64encode(f"{username}:{password}".encode("utf-8")).decode("ascii")
    web_request.add_header("Authorization", "Basic " + token)

    with urllib.request.urlopen(web_request) as web_response:
        memory_stream = MemoryStream()
        streamutil.copy_stream(web_response, memory_stream)
        web_response.close()
        return memory_stream


@overload
def fetch_resource_stream(fullResourceName: str, assemblyType: type, /) -> typing.IO[bytes]: ...
@overload
def fetch_resource_stream(fullResourceName: str, /) -> typing.IO[bytes]: ...
def fetch_resource_stream(fullResourceName: str, assemblyType: type = ..., /) -> typing.IO[bytes]:
    # The assembly type only selects the assembly; resources are read from
    # the EmbeddedResource folder beside the modules in every case.
    path = pathlib.Path(__file__).resolve().parents[1] / "EmbeddedResource" / fullResourceName
    stream = open(path, "rb") if path.exists() else None
    if stream is None:
        raise InvalidOperationException(f"Cannot find resource '{fullResourceName}'.")
    return stream


def get_android_font_folders() -> list[str]:
    return [
        "/system/fonts",
        "/system/font",
        "/data/fonts",
    ]


@overload
def get_culture(culture: str, /) -> CultureInfo: ...
@overload
def get_culture(lcid: int, /) -> CultureInfo: ...
def get_culture(culture: str | int, /) -> CultureInfo:
    return CultureInfo(culture, not __test_mode)


def get_current_culture() -> CultureInfo:
    return CultureInfo.current_culture


def get_current_culture_name() -> str:
    return CultureInfo.current_culture.name


def get_current_culture_two_letter_name() -> str:
    return CultureInfo.current_culture.two_letter_iso_language_name


def get_current_ui_culture() -> CultureInfo:
    return CultureInfo.current_ui_culture


def get_font_file_names_from_registry(fileNames: StringToObjDictionary[str]) -> None:
    try:
        windows_fonts_folder = get_windows_fonts_folder()

        # WORDSNET-4912 Don't load fonts from registry if we don't have access to windows fonts folder.
        if not stringutil.has_chars(windows_fonts_folder):
            return

        # Registry.LocalMachine is None on this port.
        fonts_key = None
        get_font_files_for_key(fileNames, fonts_key, windows_fonts_folder)

        # WORDSNET-19531 On Win10 MW also uses current user registry for fonts.
        # Registry.CurrentUser is None on this port.
        fonts_key = None
        get_font_files_for_key(fileNames, fonts_key, windows_fonts_folder)
    except builtins.Exception:
        # Silence the exceptions. We don't want to crash when accessing font files.
        pass


def get_font_files_for_key(
    fileNames: StringToObjDictionary[str], fontsKey: typing.Any, windowsFontsFolder: str
) -> None:
    if fontsKey is None:
        return
    # A registry key is never opened on this port, so there is nothing to read here.


def get_ios_fonts_folder() -> list[str]:
    # https://support.apple.com/en-us/HT201722
    return [
        get_ios_user_font_folder(),
        "/Library/Fonts",
        "/System/Library/Fonts/",
        "/System Folder/Fonts/",
        "/Network/Library/Fonts/",
    ]


def get_ios_user_font_folder() -> str:
    user_home = os.environ.get("user.home", "")
    if stringutil.has_chars(user_home):
        return os.path.join(os.path.join(user_home, "Library"), "Fonts")
    return ""


def get_linux_font_folders() -> list[str]:
    return [
        get_linux_user_font_folder(),  # user's local fonts' directory ~/.fonts
        "/usr/share/fonts",  # Ubuntu, openSUSE
        "/usr/local/share/fonts",  # Fedora?
        "/usr/X11R6/lib/X11/fonts",  # RHEL?
    ]


def get_linux_user_font_folder() -> str:
    user_home = os.environ.get("HOME", "")
    if stringutil.has_chars(user_home):
        return os.path.join(user_home, ".fonts")
    return ""


def get_mac_os_fonts_folder() -> list[str]:
    return [
        get_mac_os_user_font_folder(),
        "/Library/Fonts",
        "/System/Library/Fonts/",
    ]


def get_mac_os_user_font_folder() -> str:
    user_home = os.environ.get("HOME", "")
    if stringutil.has_chars(user_home):
        return os.path.join(os.path.join(user_home, "Library"), "Fonts")
    return ""


def get_system_default_lcid() -> int:
    if __system_lcid != 0:
        return __system_lcid

    try:
        # Registry.LocalMachine is None on this port, so the language key is never found.
        fonts_key = None
        if fonts_key is None:
            return 0
        return __system_lcid
    except builtins.Exception:
        return 0


def get_tick_count() -> int:
    milliseconds = int(time.monotonic() * 1000) & 0xFFFFFFFF
    return milliseconds - 0x100000000 if milliseconds >= 0x80000000 else milliseconds


def get_windows_fonts_folder() -> str:
    try:
        windir = os.environ.get("WINDIR", "")
        return os.path.join(windir, "Fonts")
    except SecurityException:
        # WORDSNET-4912.
        # Consider there is no system fonts folder if access to environment variables is denied.
        return ""


@overload
def open_stream_from_href(href: str, /) -> typing.IO[bytes]: ...
@overload
def open_stream_from_href(href: str, timeout: int, /) -> typing.IO[bytes]: ...
def open_stream_from_href(href: str, timeout: int = ..., /) -> typing.IO[bytes]:
    if timeout is ...:
        timeout = 100000
    if uriutil.is_href_with_scheme(href):
        return webrequesthelper.open_stream_from_uri(href, timeout)
    return File.open_read(href)


def restore_culture() -> None:
    stack = getattr(__old_cultures, "value", None)
    set_culture(stack.pop())


def restore_ui_culture() -> None:
    stack = getattr(__old_ui_cultures, "value", None)
    set_ui_culture(stack.pop())


def save_culture() -> None:
    stack = getattr(__old_cultures, "value", None)
    if stack is None:
        stack = []
        __old_cultures.value = stack
    stack.append(get_current_culture())


def save_ui_culture() -> None:
    stack = getattr(__old_ui_cultures, "value", None)
    if stack is None:
        stack = []
        __old_ui_cultures.value = stack
    stack.append(get_current_ui_culture())


@overload
def set_culture(culture: str, /) -> CultureInfo: ...
@overload
def set_culture(cultureInfo: CultureInfo, /) -> CultureInfo: ...
def set_culture(culture: str | CultureInfo, /) -> CultureInfo:
    if isinstance(culture, str):
        culture_info = get_culture(culture)
    else:
        culture_info = culture
    CultureInfo.current_culture = culture_info
    return culture_info


def set_standard_culture() -> None:
    set_culture(__standard_culture)


def set_standard_ui_culture() -> None:
    set_ui_culture(__standard_culture)


def set_test_mode(testMode: bool) -> None:
    global __test_mode
    __test_mode = testMode


def set_ui_culture(cultureInfo: CultureInfo) -> CultureInfo:
    CultureInfo.current_ui_culture = cultureInfo
    return cultureInfo


@overload
def try_get_culture(cultureName: str, /) -> CultureInfo: ...
@overload
def try_get_culture(lcid: int, /) -> CultureInfo: ...
def try_get_culture(cultureName: str | int, /) -> CultureInfo:
    if isinstance(cultureName, str):
        try:
            return get_culture(cultureName)
        except ArgumentException:
            return None
    try:
        return get_culture(cultureName)
    except builtins.Exception:
        return None