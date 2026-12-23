import threading
from typing import overload


class ThreadPal:
    def __init__(self) -> None:
        self.__thread: threading.Thread = None  # null until start() creates it

    def abort(self) -> None:
        # For .NET Standard, .NET 6.0-10.0:
        # Thread.Abort is obsolete and throws PlatformNotSupportedException.
        # Ideally, we should use a CancellationToken or a shared boolean flag to stop the thread.
        # For now, we simply don't call Abort here to prevent crashes.
        pass

    def do_work(self) -> None:
        raise NotImplementedError

    @property
    def is_alive(self) -> bool:
        return self.__thread.is_alive()

    def is_cancelled(self) -> bool:
        return False

    def join(self) -> None:
        if self.__thread is not None:
            self.__thread.join()

    @overload
    def start(self) -> None: ...
    @overload
    def start(self, maxStackSize: int, /) -> None: ...
    def start(self, maxStackSize: int = ..., /) -> None:
        # The stack size is not passed on: threading.Thread has no stack_size argument in this port.
        self.__thread = threading.Thread(target=self.do_work)
        self.__thread.start()