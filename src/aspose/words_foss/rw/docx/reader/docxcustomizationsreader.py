from __future__ import annotations

import base64
from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.reader import docxcustomizationsenum
    from aspose.words_foss.model.nrx import nrxxmlutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections import dictionaryextension
    from aspose.foundation.io import streamutil
    from aspose.words_foss.model.document.allocatedcommand import AllocatedCommand
    from aspose.words_foss.rw.docx.reader.docxxmlreader import DocxXmlReader
    from aspose.words_foss.model.document.fixedcommandidentifier import FixedCommandIdentifier
    from aspose.words_foss.model.document.keymap import KeyMap
    from aspose.words_foss.model.document.keymaptype import KeyMapType
else:
    docxcustomizationsenum = _lazy_import(globals(), 'docxcustomizationsenum', 'aspose.words_foss.rw.docx.reader', 'docxcustomizationsenum')
    nrxxmlutil = _lazy_import(globals(), 'nrxxmlutil', 'aspose.words_foss.model.nrx', 'nrxxmlutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    AllocatedCommand = _lazy_import(globals(), 'AllocatedCommand', 'aspose.words_foss.model.document.allocatedcommand', 'AllocatedCommand')
    DocxXmlReader = _lazy_import(globals(), 'DocxXmlReader', 'aspose.words_foss.rw.docx.reader.docxxmlreader', 'DocxXmlReader')
    FixedCommandIdentifier = _lazy_import(globals(), 'FixedCommandIdentifier', 'aspose.words_foss.model.document.fixedcommandidentifier', 'FixedCommandIdentifier')
    KeyMap = _lazy_import(globals(), 'KeyMap', 'aspose.words_foss.model.document.keymap', 'KeyMap')
    KeyMapType = _lazy_import(globals(), 'KeyMapType', 'aspose.words_foss.model.document.keymaptype', 'KeyMapType')

if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.reader.docxdocumentreader import DocxDocumentReader


class DocxCustomizationsReader:
    def __init__(self) -> None:
        self.__doc_reader: DocxDocumentReader = None
        self.__xml_reader: DocxXmlReader = None
        self.__acd_manifest: list[str] = []
        self.__acds: dict[str, AllocatedCommand] = {}
        self.__key_maps_with_acd: dict[str, KeyMap] = {}

    def build_allocated_commands(self) -> None:
        if len(self.__acd_manifest) == 0 or len(self.__acds) == 0:
            return

        doc = self.__doc_reader.document
        doc.allocated_commands = []

        # The entries in the acdManifest have the correct order for the binary data. Our allocated commands in the model
        # match the binary data too. So loop through the acdManifest and fetch the corresponding acd from the acds collection
        # to build the collection for the model.
        for acd_name in self.__acd_manifest:
            acd = dictionaryextension.get_value_or_null(self.__acds, acd_name)

            # If we cannot find an acd for some reason we should use the "unused" command. These can occur in binary.
            # This code is not really tested as I could not find any documents with unused commands.
            if acd is None:
                acd = AllocatedCommand()

            doc.allocated_commands.append(acd)

    def find_acd_index_in_manifest(self, acdName: str) -> int:
        for i in range(len(self.__acd_manifest)):
            if self.__acd_manifest[i] == acdName:
                return i
        return -1

    @staticmethod
    def read(docReader: DocxDocumentReader) -> None:
        customizations_reader = DocxCustomizationsReader()
        customizations_reader.read_core(docReader)

    def read_acd(self) -> None:
        acd_name = None
        acd = AllocatedCommand()

        while self.__xml_reader.move_to_next_attribute():
            local_name = self.__xml_reader.local_name
            if local_name == "acdName":
                acd_name = self.__xml_reader.value
            elif local_name == "argValue":
                acd.ArgValue = list(base64.b64decode(self.__xml_reader.value))
            elif local_name == "fciBasedOn":
                acd.FciBasedOn = docxcustomizationsenum.docx_to_fixed_command_identifier(
                    self.__xml_reader.value)
            elif local_name == "fciIndexBasedOn":
                acd.FciBasedOn = FixedCommandIdentifier(nrxxmlutil.hex_to_int(self.__xml_reader.value))

        # Store the acd in the temporary list. We build the collection of allocated commands for the model later on.
        if acd_name is not None and stringutil.has_chars(acd_name):
            self.__acds[acd_name] = acd

    def read_acd_entry(self) -> None:
        while self.__xml_reader.move_to_next_attribute():
            if self.__xml_reader.local_name == "acdName":
                # Add the acdName to our internal list. We build the data for the model from this later on.
                self.__acd_manifest.append(self.__xml_reader.value)

    def read_acd_manifest(self) -> None:
        while self.__xml_reader.read_child("acdManifest"):
            if self.__xml_reader.local_name == "acdEntry":
                self.read_acd_entry()
            else:
                self.__xml_reader.ignore_element()

    def read_acds(self) -> None:
        while self.__xml_reader.read_child("acds"):
            if self.__xml_reader.local_name == "acd":
                self.read_acd()
            else:
                self.__xml_reader.ignore_element()

    def read_core(self, reader: DocxDocumentReader) -> None:
        # If there is no customization part there is nothing to read.
        customizations_part = reader.get_part_by_relationship_type(
            reader.document_part, reader.rel_types.customizations)
        if customizations_part is None:
            return

        self.__doc_reader = reader
        self.__xml_reader = DocxXmlReader(customizations_part, self.__doc_reader.compliance_info)
        while self.__xml_reader.read_child("tcg"):
            local_name = self.__xml_reader.local_name
            if local_name in ("keymaps", "keymapsBad"):
                # RK We read both of these elements into one keymap collection for the time being.
                # I do not really understand the difference between them well and have never seen keymapsBad.
                self.read_keymaps()
            elif local_name == "toolbars":
                self.read_toolbars()
            elif local_name == "acds":
                self.read_acds()
            else:
                self.__xml_reader.ignore_element()

        self.build_allocated_commands()
        self.resolve_key_maps_with_acd_names()

    def read_key_map_fci(self, keyMap: KeyMap) -> None:
        while self.__xml_reader.move_to_next_attribute():
            local_name = self.__xml_reader.local_name
            if local_name == "fciIndex":
                keyMap.KeymapType = KeyMapType.FixedCommand
                keyMap.FixedCommandIdentifier = FixedCommandIdentifier(
                    nrxxmlutil.hex_to_int(self.__xml_reader.value))
            elif local_name == "fciName":
                keyMap.KeymapType = KeyMapType.FixedCommand
                keyMap.FixedCommandIdentifier = docxcustomizationsenum.docx_to_fixed_command_identifier(
                    self.__xml_reader.value)
            elif local_name == "swArg":
                keyMap.FixedCommandArgument = nrxxmlutil.hex_to_int(self.__xml_reader.value)

    def read_keymap(self) -> None:
        key_map = KeyMap()
        self.__doc_reader.document.key_maps.append(key_map)

        # Read attributes.
        while self.__xml_reader.move_to_next_attribute():
            local_name = self.__xml_reader.local_name
            if local_name == "chmPrimary":
                key_map.ChmPrimary = nrxxmlutil.hex_to_int(self.__xml_reader.value)
            elif local_name == "chmSecondary":
                key_map.ChmSecondary = nrxxmlutil.hex_to_int(self.__xml_reader.value)
            elif local_name == "kcmPrimary":
                key_map.KcmPrimary = nrxxmlutil.hex_to_int(self.__xml_reader.value)
            elif local_name == "kcmSecondary":
                key_map.KcmSecondary = nrxxmlutil.hex_to_int(self.__xml_reader.value)
            elif local_name == "mask":
                if self.__xml_reader.value_as_bool:
                    key_map.KeymapType = KeyMapType.Mask

        # Read elements.
        while self.__xml_reader.read_child("keymap"):
            local_name = self.__xml_reader.local_name
            if local_name == "acd":
                # A keymap with an acdName requires resolution into acd index, store it in the temporary list.
                key_map.KeymapType = KeyMapType.AllocatedCommand
                acd_name = self.__xml_reader.read_attribute("acdName", "")
                self.__key_maps_with_acd[acd_name] = key_map
            elif local_name == "fci":
                self.read_key_map_fci(key_map)
            elif local_name == "macro":
                key_map.KeymapType = KeyMapType.Macro
                key_map.MacroName = self.__xml_reader.read_attribute("macroName", "")
            elif local_name == "wch":
                key_map.KeymapType = KeyMapType.InsertCharacter
                # This is an element with the "val" attribute.
                key_map.CharacterCode = nrxxmlutil.hex_to_int(self.__xml_reader.read_val())
            elif local_name == "wll":
                key_map.KeymapType = KeyMapType.LegacyMacro
                key_map.MacroName = self.__xml_reader.read_attribute("macroName", "")
            else:
                self.__xml_reader.ignore_element()

    def read_keymaps(self) -> None:
        # Check for null because can be invoked twice.
        if self.__doc_reader.document.key_maps is None:
            self.__doc_reader.document.key_maps = []

        parent_name = self.__xml_reader.local_name
        while self.__xml_reader.read_child(parent_name):
            if self.__xml_reader.local_name == "keymap":
                self.read_keymap()
            else:
                self.__xml_reader.ignore_element()

    def read_toolbar_data(self) -> None:
        rel_id = self.__xml_reader.read_id()
        target = self.__xml_reader.part.get_relationship_target(rel_id)
        attached_toolbars_part = self.__doc_reader.fetch_part_by_name(target)
        self.__doc_reader.document.attached_toolbars = streamutil.copy_stream_to_byte_array(
            attached_toolbars_part.stream)

    def read_toolbars(self) -> None:
        while self.__xml_reader.read_child("toolbars"):
            local_name = self.__xml_reader.local_name
            if local_name == "acdManifest":
                self.read_acd_manifest()
            elif local_name == "toolbarData":
                self.read_toolbar_data()
            else:
                self.__xml_reader.ignore_element()

    def resolve_key_maps_with_acd_names(self) -> None:
        for acd_name, key_map in self.__key_maps_with_acd.items():
            key_map.AllocatedCommandIndex = self.find_acd_index_in_manifest(acd_name)