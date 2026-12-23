from __future__ import annotations

from typing import Callable

from dotnet.exceptions.exception import Exception

_DEFAULT_MESSAGE = "One or more errors occurred."


def _full_type_name(exc: Exception) -> str:
    if hasattr(exc, "_full_type_name"):
        return exc._full_type_name()
    return f"{type(exc).__module__}.{type(exc).__qualname__}"


def _dotnet_to_string(exc: Exception) -> str:
    text = f"{_full_type_name(exc)}: {exc.message}"
    inner = getattr(exc, "inner_exception", None)
    if inner is not None:
        text += (
            "\n ---> "
            + _dotnet_to_string(inner)
            + "\n   --- End of inner exception stack trace ---"
        )
    return text


class AggregateException(Exception):

    dotnet_name = "System.AggregateException"

    def __init__(
        self,
        message: str | list[Exception] | None = None,
        innerExceptions: Exception | list[Exception] | None = None,
    ) -> None:
        if isinstance(message, list):
            text: str | None = None
            exceptions = list(message)
        else:
            text = message
            if innerExceptions is None:
                exceptions = []
            elif isinstance(innerExceptions, list):
                exceptions = list(innerExceptions)
            else:
                exceptions = [innerExceptions]
        if text is None:
            text = _DEFAULT_MESSAGE
        first_inner = exceptions[0] if exceptions else None
        super().__init__(text, first_inner)
        self._inner_exceptions = tuple(exceptions)

    @property
    def inner_exceptions(self) -> ReadOnlyCollection[Exception]:
        return self._inner_exceptions

    def flatten(self) -> AggregateException:
        flattened: list[Exception] = []
        queue: list[AggregateException] = [self]
        index = 0
        while index < len(queue):
            current = queue[index]
            index += 1
            for inner in current.inner_exceptions:
                if inner is None:
                    continue
                if isinstance(inner, AggregateException):
                    queue.append(inner)
                else:
                    flattened.append(inner)
        return AggregateException(self.message, flattened)

    def get_base_exception(self) -> Exception:
        back: Exception = self
        current: AggregateException | None = self
        while current is not None and len(current.inner_exceptions) == 1:
            back = back.inner_exception
            current = back if isinstance(back, AggregateException) else None
        return back

    def handle(self, predicate: Callable[[Exception], bool]) -> None:
        unhandled: list[Exception] = []
        for inner in self._inner_exceptions:
            if not predicate(inner):
                unhandled.append(inner)
        if unhandled:
            raise AggregateException(self.message, unhandled)

    def to_string(self) -> str:
        text = _dotnet_to_string(self)
        for index, inner in enumerate(self._inner_exceptions):
            text += (
                "\n---> (Inner Exception #"
                + str(index)
                + ") "
                + _dotnet_to_string(inner)
                + "<---\n"
            )
        return text
