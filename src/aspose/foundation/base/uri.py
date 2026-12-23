from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import uriutil
else:
    uriutil = _lazy_import(globals(), 'uriutil', 'aspose.foundation.base', 'uriutil')


class URI:
    @overload
    def __init__(self, uri: str, /) -> None: ...
    @overload
    def __init__(self, address: str, subAddress: str, /) -> None: ...
    def __init__(self, uri: str, subAddress: str = ..., /) -> None:
        # An omitted subAddress is the one-argument form: the href is split.
        if subAddress is ...:
            address = uriutil.get_address(uri)
            sub_address = uriutil.get_sub_address(uri)
        else:
            address = uri
            sub_address = subAddress
        self.__address: str = address if address is not None else ""
        self.__sub_address: str = sub_address if sub_address is not None else ""
        self.__full_uri: str | None = None
        self.__full_uri_escaped: str | None = None

    def __str__(self) -> str:
        # ToString takes the escape flag; str() gives the unescaped URI.
        return self.to_string(False)

    @property
    def address(self) -> str:
        return self.__address

    @property
    def sub_address(self) -> str:
        return self.__sub_address

    @property
    def full_uri(self) -> str:
        if self.__full_uri is None:
            self.__full_uri = uriutil.append_sub_address(self.address, self.sub_address)
        return self.__full_uri

    @property
    def full_uri_escaped(self) -> str:
        if self.__full_uri_escaped is None:
            if (uriutil.is_href_that_needs_escaping(self.address)
                    or uriutil.is_href_that_needs_escaping(self.sub_address)):
                self.__full_uri_escaped = uriutil.append_sub_address(
                    uriutil.escape_href_anyway(self.address),
                    uriutil.escape_href_anyway(self.sub_address))
            else:
                self.__full_uri_escaped = self.full_uri
        return self.__full_uri_escaped

    @property
    def is_file_path(self) -> bool:
        return uriutil.is_file_path(self.address)

    @property
    def is_href_with_scheme(self) -> bool:
        return uriutil.is_href_with_scheme(self.address)

    @property
    def is_sub_address_only(self) -> bool:
        return self.address is None or self.address == ""

    def to_absolute_uri(self, baseUri: str) -> URI:
        return URI(uriutil.construct_absolute_uri(baseUri, self.address), self.sub_address)

    def to_string(self, escape: bool) -> str:
        return self.full_uri_escaped if escape else self.full_uri

    def with_file_scheme_prefix(self) -> URI:
        return URI(uriutil.add_file_scheme_prefix(self.address), self.sub_address)