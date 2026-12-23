import builtins
import threading
import typing
import urllib.request
from datetime import datetime, timedelta, timezone

from aspose.foundation.io import streamutil
from dotnet.encoding import MemoryStream
from dotnet.exceptions import Exception, WebException
from aspose.foundation.common.webrequestthreadstate import WebRequestThreadState

__exception_timeout: int = 10
__try_after_key: str = "NextTryAfter"
__request_exception_cache: dict[str, Exception] = {}
__request_exception_cache_lock: threading.RLock = threading.RLock()


def check_exception_cache(uri: str) -> None:
    with __request_exception_cache_lock:
        previous_exception = __request_exception_cache.get(uri)
    if previous_exception is not None and not is_exception_timeout_expired(previous_exception):
        raise previous_exception


def create_request_from_uri(uri: str) -> urllib.request.Request:
    # This handles http://, file:// and probably ftp://.
    request = urllib.request.Request(uri)

    request_http_web_request = request if isinstance(request, urllib.request.Request) else None
    if request_http_web_request is not None:
        # The header names keep their exact C# case, as HttpWebRequest.Headers does; add_header would
        # re-capitalise them ("User-agent", "Accept-language").
        request_http_web_request.headers["User-Agent"] = "Mozilla/4.0 (compatible; MSIE 5.01; Windows NT 5.0)"

        # WORDSNET-23888 We've seen a HTTP server that refused to respond unless the following HTTP headers
        # were specified. urllib does not decompress, so the setting is kept as the request's property and
        # no Accept-Encoding header is sent.
        request_http_web_request.automatic_decompression = "GZip, Deflate"
        request_http_web_request.headers["Accept"] = "*/*"
        request_http_web_request.headers["Accept-Language"] = "*"
        return request_http_web_request

    return request


def get_request_as_string(request: urllib.request.Request) -> str:
    text = request.get_method() + " " + request.full_url + "\n"

    for key, value in request.header_items():
        text += key + ":" + value

    automatic_decompression = getattr(request, "automatic_decompression", "")
    if automatic_decompression:
        text += "Accept-Encoding:" + automatic_decompression

    return text


def get_response(state: object) -> None:
    request_state: WebRequestThreadState = state  # (WebRequestThreadState)state
    try:
        request_state.response = urllib.request.urlopen(
            request_state.request, timeout=getattr(request_state.request, "timeout", None))
    except getattr(builtins, "Exception") as ex:
        # The builtin Exception: the name Exception in this module is the .NET class.
        # A .NET caller receives a .NET exception; 16 is WebExceptionStatus.UnknownError.
        request_state.exception = ex if isinstance(ex, Exception) else WebException(str(ex), 16)


def is_exception_timeout_expired(ex: Exception) -> bool:
    next_try_after = ex.data[__try_after_key]
    return next_try_after < datetime.now(timezone.utc).replace(tzinfo=None)


def open_stream_from_uri(uri: str, timeout: int) -> typing.IO[bytes]:
    # WORDSNET-12737 Newline characters inside URLs prevent HTML import from loading resources.
    uri = uri.replace("\n", "")

    # WORDSNET-22710 Limit rate of unsuccessful requests.
    check_exception_cache(uri)

    request = create_request_from_uri(uri)

    # WebRequest.Timeout is in milliseconds and -1 is infinite; urllib takes seconds.
    request.timeout = None if timeout < 0 else timeout / 1000
    result = MemoryStream()
    # WORDSNET-11514 LoadOptions.WebRequestTimeout ignores the web request time out.
    # The response is awaited on a thread, so that the join can give up after the timeout.
    state = WebRequestThreadState(request)
    thread = threading.Thread(target=get_response, args=(state,))
    thread.start()

    thread.join(None if timeout < 0 else timeout / 1000)
    if thread.is_alive():
        raise store_exception(uri, WebException("The operation has timed out.", 14))  # WebExceptionStatus.Timeout

    if state.exception is not None:
        raise store_exception(uri, state.exception)

    if state.response is not None:
        with state.response as response_stream:
            streamutil.copy_stream(response_stream, result)
        result.position = 0

    remove_exception(uri)
    return result


def remove_exception(uri: str) -> None:
    with __request_exception_cache_lock:
        __request_exception_cache.pop(uri, None)


def set_exception_timeout(ex: Exception) -> None:
    ex.data[__try_after_key] = datetime.now(timezone.utc).replace(tzinfo=None) + timedelta(seconds=__exception_timeout)


def store_exception(uri: str, ex: Exception) -> Exception:
    set_exception_timeout(ex)
    with __request_exception_cache_lock:
        __request_exception_cache[uri] = ex
    return ex