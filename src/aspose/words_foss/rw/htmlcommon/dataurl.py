from __future__ import annotations

from dotnet.exceptions import ArgumentException
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.base import uriutil
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.rw.markdown import markdownutil
    from dotnet.encoding import Encoding
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    uriutil = _lazy_import(globals(), 'uriutil', 'aspose.foundation.base', 'uriutil')
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    markdownutil = _lazy_import(globals(), 'markdownutil', 'aspose.words_foss.rw.markdown', 'markdownutil')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')


class DataUrl:
    __empty_data_url: DataUrl

    @classmethod
    def _static_init(cls) -> None:
        cls.__empty_data_url = cls([], "", "")

    def __init__(self, data: list[int], charset: str, mediaType: str) -> None:
        self.__data = data
        self.__charset = charset
        self.__media_type = mediaType

    @property
    def charset(self) -> str:
        return self.__charset

    @property
    def data(self) -> list[int]:
        return self.__data

    @staticmethod
    def decode_base_64_data(dataString: str, charset: str, mediaType: str) -> DataUrl:
        # Decode Base64.
        # Please notice that we mimic behavior of modern browsers and correct some errors here. For example, we restore
        # trailing padding characters and ignore whitespace.
        data_bytes = stringutil.convert_from_base_64_safe(dataString)
        if len(data_bytes) == 0:
            # Base64 decode error.
            return DataUrl.__empty_data_url

        return DataUrl(data_bytes, charset, mediaType)

    @staticmethod
    def decode_plain_text_data(dataString: str, charset: str, mediaType: str) -> DataUrl:
        # Get binary data by treating items of the source string as octets and not as characters (or code points).
        data_bytes: list[int] = []
        for c in dataString:
            if ord(c) > 255:
                # Parsing error. Plain text data must consist of single-byte characters (octets) only.
                # WORDSNET-18341 Excluded MarkdownUtil.SoftLineBreakChar to detect SVG properly in Markdown.
                # I've added it here for speed reasons. If it will be necessary to exclude this character
                # from here, then it should be replaced in LinkDestinationBlock.IsValidSvgDataUrl().
                if c != markdownutil.SoftLineBreakChar:
                    return DataUrl.__empty_data_url

                c = controlchar.LineBreakChar
            data_bytes.append(ord(c))

        return DataUrl(data_bytes, charset, mediaType)

    def get_data_in_utf_8(self) -> list[int]:
        result = self.__data
        if stringutil.has_chars(self.__charset):
            encoding = DataUrl.get_encoding(self.__charset)
            if encoding is not None and not encoding.equals(Encoding.UTF8):
                result = Encoding.convert(encoding, Encoding.UTF8, result)
        return result

    @staticmethod
    def get_encoding(charset: str) -> Encoding:
        try:
            return Encoding.get_encoding(charset)
        except ArgumentException:
            return None

    @property
    def media_type(self) -> str:
        return self.__media_type

    @staticmethod
    def parse(uri: str) -> DataUrl:
        if uri is None:
            return None

        uri = uri.strip()

        # The scheme name is case-insensitive.
        data_scheme = "data:"
        if uri[:len(data_scheme)].upper() != data_scheme.upper():
            return None

        comma_position = uri.find(",", len(data_scheme))
        if comma_position < 0:
            # No comma delimiter.
            return DataUrl.__empty_data_url

        data = uri[comma_position + 1:]
        if len(data) == 0:
            # A data URL with no data.
            return DataUrl.__empty_data_url
        # The data part might be percent-encoded. Let's decode it.
        data = uriutil.unescape_href(data)

        # Extract the metadata part. Note that it may be empty.
        metadata = uri[len(data_scheme):comma_position]

        media_type = ""
        charset = ""
        is_base_64 = False

        parameters = metadata.split(";")

        # Parse parameters to determine the charset and whether the data is base64-encoded.
        # The first parameter is the MIME type.
        if len(parameters) > 0 and "/" in parameters[0]:
            media_type = parameters[0]

        for parameter in parameters[1:]:
            # Parameter names are case-insensitive. Notice that percent-encoded variants of "base64" are not recognized
            # by browsers.
            # WORDSNET-21500 The "base64" parameter may be surrounded by optional whitespace.
            trimmed = parameter.strip()
            if trimmed.isascii() and trimmed.lower() == "base64":
                is_base_64 = True
                continue

            equals_sign_position = parameter.find("=")
            if equals_sign_position < 0:
                # Ignore parameters without values. We don't support any of them besides "base64", which is processed
                # individually.
                continue

            if equals_sign_position > 0 and equals_sign_position == len(parameter) - 1:
                # The value of a parameter must be non-empty. Otherwise, it's a parsing error.
                # Please notice that a parameter can consist of just a single equals character, which becomes its name.
                return DataUrl.__empty_data_url

            # Search for the "charset" parameter. Please notice that only the first such parameter is taken into account.
            if charset == "":
                # Extract the parameter name. Parameter names are case-insensitive and can be percent-encoded.
                parameter_name = parameter[:equals_sign_position]
                parameter_name = uriutil.unescape_href(parameter_name)
                parameter_name = parameter_name.lower()

                if parameter_name == "charset":
                    # Extract the charset name. Charset names are case-insensitive and can be percent-encoded.
                    charset = parameter[equals_sign_position + 1:]
                    charset = uriutil.unescape_href(charset)
                    charset = charset.lower()

        if is_base_64:
            return DataUrl.decode_base_64_data(data, charset, media_type)
        return DataUrl.decode_plain_text_data(data, charset, media_type)


DataUrl._static_init()