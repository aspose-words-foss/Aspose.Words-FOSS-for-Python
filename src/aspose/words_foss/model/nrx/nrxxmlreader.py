from __future__ import annotations
from aspose.words_foss.model.nrx.nrxxmlreader_partial_part_1 import NrxXmlReader_partial_part_1
import re
import typing
from typing import overload

from aspose.foundation.xml.anyxmlreader import AnyXmlReader
from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_nodes
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.model.fields.formfields.formfieldpr import FormFieldPr
    from aspose.words_foss.model.document.iwarningcallback import IWarningCallback
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.document import warningstrings
    from aspose.words_foss.model.document.warninginfo import WarningInfo
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    WarningInfo = _lazy_import(globals(), 'WarningInfo', 'aspose.words_foss.model.document.warninginfo', 'WarningInfo')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class NrxXmlReader(NrxXmlReader_partial_part_1, AnyXmlReader):
    __universal_measure_regex: re.Pattern[str] = None

    @overload
    def __init__(self, stream: typing.IO[bytes], /) -> None: ...

    @overload
    def __init__(self, stream: typing.IO[bytes], warningCallback: IWarningCallback, warningSource: WarningSource, /) -> None: ...

    @overload
    def __init__(self, xml: str, namespaces: dict[str, str], /) -> None: ...

    @overload
    def __init__(self, xml: str, namespaces: dict[str, str], warningCallback: IWarningCallback, /) -> None: ...

    @overload
    def __init__(self, xml: str, namespaces: dict[str, str], warningCallback: IWarningCallback, warningSource: WarningSource, /) -> None: ...

    def __init__(self, stream: typing.IO[bytes] | str, warningCallback: IWarningCallback | dict[str, str] = ..., warningSource: WarningSource | IWarningCallback = ..., warningSource_4: WarningSource = ..., /) -> None:
        if isinstance(stream, str):
            namespaces = warningCallback
            if warningSource_4 is not ...:
                callback = warningSource
                source = warningSource_4
            else:
                callback = None if warningSource is ... else warningSource
                source = WarningSource.Nrx
            super().__init__(stream, namespaces)
        else:
            callback = None if warningCallback is ... else warningCallback
            source = WarningSource.Nrx if warningSource is ... else warningSource
            super().__init__(stream)
        self.FieldData: str = None
        self.__run_text_builder: StringBuilder = StringBuilder()
        self.__field_nodes_stack: "list[FieldChar]" = []
        self.__rsid_r_default: int = 0
        self.__possible_sdt_end: Node = None
        self.__warning_callback: IWarningCallback = callback
        self.__warning_source: WarningSource = source
        self.__form_field_pr_stack: list[FormFieldPr] = []
        self.__fill_source_map: "dict[ShapeBase, str]" = {}

    @property
    def field_nodes_stack(self) -> "list[FieldChar]":
        return self.__field_nodes_stack

    @property
    def fill_source_map(self) -> "dict[ShapeBase, str]":
        return self.__fill_source_map

    @overload
    def ignore_element(self) -> None: ...

    @overload
    def ignore_element(self, warningType: WarningType, warningSource: WarningSource, description: str, /) -> None: ...

    def ignore_element(self, warningType: WarningType = ..., warningSource: WarningSource = ..., description: str = ..., /) -> None:
        if warningType is ...:
            # Create warning message.
            message = (
                "Import of element '{0}' is not supported in {1} format by Aspose.Words.".format(
                    self.local_name, WarningInfo.warning_source_to_string(self.__warning_source))
                if self.__warning_callback is not None
                else None
            )
            self.ignore_element(WarningType.MinorFormattingLoss, self.__warning_source, message)
        else:
            super().ignore_element()
            self.warn(warningType, warningSource, description)

    def ignore_element_no_warn(self) -> None:
        super().ignore_element()

    def ignore_element_unexpected(self, isDocx: bool) -> None:
        super().ignore_element()
        self.warn(
            WarningType.UnexpectedContent,
            WarningSource.Docx if isDocx else WarningSource.WordML,
            warningstrings.UnexpectedElement.format(self.local_name)
            if self.__warning_callback is not None
            else None,
        )

    @property
    def possible_sdt_end(self) -> Node:
        return self.__possible_sdt_end

    @possible_sdt_end.setter
    def possible_sdt_end(self, value: Node) -> None:
        self.__possible_sdt_end = value

    def read_attribute(self, *args) -> str:
        if _fast_paths.ENABLED:
            if len(args) == 2:
                value = _fast_paths.read_attribute(self, args[0], args[1])
            elif len(args) == 1:
                value = _fast_paths.read_attribute(self, "val", args[0])
            else:
                value = _fast_paths.DECLINED
            if value is not _fast_paths.DECLINED:
                return value
        return self._nrx_read_attribute_port(*args)

    def _nrx_read_attribute_port(self, *args) -> str:
        if len(args) == 2:
            return AnyXmlReader.read_attribute(self, *args)
        return AnyXmlReader.read_attribute(self, "val", args[0])

    def read_bool_attribute(self, *args) -> bool:
        if _fast_paths.ENABLED:
            value = _fast_nodes.read_bool_attribute(self, *args)
            if value is not _fast_paths.DECLINED:
                return value
        return self._nrx_read_bool_attribute_port(*args)

    def _nrx_read_bool_attribute_port(self, *args) -> bool:
        if len(args) == 2:
            return AnyXmlReader.read_bool_attribute(self, *args)
        return AnyXmlReader.read_bool_attribute(self, "val", args[0])

    def read_bool_string(self, defaultValue: bool) -> bool:
        value = self.read_string()
        if value in ("true", "t"):
            return True
        if value in ("false", "f"):
            return False
        return defaultValue

    def read_id(self) -> str:
        return AnyXmlReader.read_attribute(self, "id", None)

    def read_int_attribute(self, *args) -> int:
        if _fast_paths.ENABLED:
            value = _fast_nodes.read_int_attribute(self, *args)
            if value is not _fast_paths.DECLINED:
                return value
        return self._nrx_read_int_attribute_port(*args)

    def _nrx_read_int_attribute_port(self, *args) -> int:
        if len(args) == 2:
            return AnyXmlReader.read_int_attribute(self, *args)
        return AnyXmlReader.read_int_attribute(self, "val", args[0])

    def read_int_val(self) -> int:
        if _fast_paths.ENABLED:
            value = _fast_nodes.read_int_val(self)
            if value is not _fast_paths.DECLINED:
                return value
        return self._read_int_val_port()

    def _read_int_val_port(self) -> int:
        val = self.read_val()
        if stringutil.has_chars(val):
            return formatterpal.xml_to_int(val)
        else:
            return 0

    def read_symbol(self, runPr: RunPr) -> str:
        from aspose.words_foss.model.nrx import nrxxmlutil
        # MS Word considers document to be invalid if 'w:font' or 'w:char' attributes not set.
        # We are resilient and will just import default values.
        sym = '\uf0ff'  # 'empty square' sign
        font = "Symbol"
        while self.move_to_next_attribute():
            name = self.local_name
            if name == "font":
                font = self.value
            elif name == "char":
                sym = chr(nrxxmlutil.hex_to_int(self.value) & 0xFFFF)
            else:
                self.warn_of_unexpected_attribute()
        runPr.set_symbol_fonts(font)
        return sym

    def read_val(self) -> str:
        if _fast_paths.ENABLED:
            value = _fast_paths.read_attribute(self, "val", None)
            if value is not _fast_paths.DECLINED:
                return value
        return self._read_val_port()

    def _read_val_port(self) -> str:
        return AnyXmlReader.read_attribute(self, "val", None)

    @property
    def rsid_r_default(self) -> int:
        return self.__rsid_r_default

    @rsid_r_default.setter
    def rsid_r_default(self, value: int) -> None:
        self.__rsid_r_default = value

    @property
    def run_text_builder(self) -> StringBuilder:
        return self.__run_text_builder

    def warn(self, warningType: WarningType, warningSource: WarningSource, description: str) -> None:
        if self.__warning_callback is not None:
            self.__warning_callback.warning(WarningInfo(warningType, warningSource, description))

    def warn_of_unexpected_attribute(self) -> None:
        self.warn(
            WarningType.UnexpectedContent,
            WarningSource.Nrx,
            warningstrings.UnexpectedAttribute.format(self.local_name),
        )

    @property
    def warning_callback(self) -> IWarningCallback:
        return self.__warning_callback