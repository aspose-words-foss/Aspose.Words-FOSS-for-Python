import http.client
import urllib.request



class WebRequestThreadState:
    def __init__(self, request: urllib.request.Request) -> None:
        self.__exception: Exception = None
        self.__response: http.client.HTTPResponse = None
        self.__request: urllib.request.Request = request

    @property
    def exception(self) -> Exception:
        return self.__exception

    @exception.setter
    def exception(self, value: Exception) -> None:
        self.__exception = value

    @property
    def request(self) -> urllib.request.Request:
        return self.__request

    @property
    def response(self) -> http.client.HTTPResponse:
        return self.__response

    @response.setter
    def response(self, value: http.client.HTTPResponse) -> None:
        self.__response = value