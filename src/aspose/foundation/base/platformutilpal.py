import subprocess
import sys

from dotnet.exceptions import Win32Exception
from aspose.foundation.base.platform import Platform
from aspose.foundation.base.processexecutionresult import ProcessExecutionResult


def get_platform() -> Platform:
    if sys.platform == "win32":
        return Platform.Windows

    if sys.platform == "darwin":
        return Platform.MacOS

    if sys.platform.startswith("linux"):
        return Platform.Unix

    return Platform.Unix


def is_android() -> bool:
    return get_platform() == Platform.Android


def is_linux() -> bool:
    return get_platform() == Platform.Unix


def is_mac_os() -> bool:
    return get_platform() == Platform.MacOS


def is_os_equal_or_greater_then_windows_7() -> bool:
    if sys.platform != "win32":
        return False

    # Windows-only: read by name, so the module also loads where sys lacks it.
    version = getattr(sys, "getwindowsversion")()
    major = version.major
    minor = version.minor

    if major == 6:
        return minor > 0
    elif major > 6:
        return True
    return False


def is_os_greater_then_windows_7() -> bool:
    if sys.platform != "win32":
        return False

    # Windows-only: read by name, so the module also loads where sys lacks it.
    version = getattr(sys, "getwindowsversion")()
    major = version.major
    minor = version.minor

    if major == 6:
        return minor > 1
    elif major > 6:
        return True
    return False


def is_running_on_mono() -> bool:
    return False


def is_unix_like() -> bool:
    platform = get_platform()
    return (
        platform == Platform.Unix
        or platform == Platform.MacOS
        or platform == Platform.Android
        or platform == Platform.iOS
    )


def is_windows() -> bool:
    return get_platform() == Platform.Windows


def run_process(fileName: str, *args: str) -> ProcessExecutionResult:
    argv = [fileName, *args]

    try:
        completed = subprocess.run(
            argv,
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
    except OSError as e:
        return ProcessExecutionResult(None, False, None, Win32Exception(str(e)))

    return ProcessExecutionResult(
        completed.stdout,
        completed.returncode == 0,
        completed.stderr,
        None,
    )