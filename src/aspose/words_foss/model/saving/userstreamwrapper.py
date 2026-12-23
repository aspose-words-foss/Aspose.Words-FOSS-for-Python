import typing


class UserStreamWrapper:
    def __init__(self, userStream: typing.IO[bytes], keepStreamOpen: bool) -> None:
        self.__user_stream: typing.IO[bytes] = userStream
        self.__keep_stream_open: bool = keepStreamOpen

    def begin_user_stream(self) -> typing.IO[bytes]:
        return self.__user_stream

    def end_user_stream(self) -> None:
        if not self.__keep_stream_open:
            self.__user_stream.close()