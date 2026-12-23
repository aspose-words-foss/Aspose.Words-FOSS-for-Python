from __future__ import annotations
from dotnet.encoding._shared import Shared, provide
from dotnet.encoding.encodingprovider import EncodingProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import _data
    from dotnet.encoding.encoding import Encoding
else:
    _data = _lazy_import(globals(), '_data', 'dotnet.encoding', '_data')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding.encoding', 'Encoding')


class CodePagesEncodingProvider(EncodingProvider):

    dotnet_name = "System.Text.CodePagesEncodingProvider"

    instance = Shared("CodePagesEncodingProvider.Instance")

    def get_encoding(self, *args):
        key = args[0]
        if isinstance(key, str):
            try:
                found = Encoding.get_encoding(key)
            except Exception:
                return None
            code_page = found.code_page
        else:
            code_page = key
        meta = _data.page(code_page)
        if meta is None or meta["builtIn"] or code_page == 0:
            return None
        found = Encoding.get_encoding(code_page)
        if len(args) == 3:
            found = found.clone()
            found.encoder_fallback = args[1]
            found.decoder_fallback = args[2]
        return found


provide("CodePagesEncodingProvider.Instance", CodePagesEncodingProvider)
