from typing import overload

from dotnet.encoding import CodePagesEncodingProvider, Encoding
from dotnet.exceptions import Exception

__utf_7_code_page: int = 65000
__utf_7_encoding_name: str = "UTF-7"


@overload
def get_encoding(codepage: int, /) -> Encoding: ...
@overload
def get_encoding(name: str, /) -> Encoding: ...
def get_encoding(codepage: int | str, /) -> Encoding:
    if isinstance(codepage, int):
        if codepage == __utf_7_code_page:
            return Encoding.UTF7
    elif codepage == __utf_7_encoding_name:
        return Encoding.UTF7
    return Encoding.get_encoding(codepage)


def register_encodings() -> None:
    try:
        Encoding.get_encoding(1252)
    except Exception:
        # Register encodings supported in the desktop .NET Framework but not in .NET Standard.
        Encoding.register_provider(CodePagesEncodingProvider.instance)