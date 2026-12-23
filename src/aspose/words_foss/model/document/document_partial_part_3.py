from __future__ import annotations
import os
from typing import TYPE_CHECKING

from aspose.words_foss.model.settings.mailmergesettings import MailMergeSettings
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
    from aspose.words_foss.model.document.allocatedcommand import AllocatedCommand
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from aspose.words_foss.model.sections.headerfootertype import HeaderFooterType
    from aspose.words_foss.model.document.keymap import KeyMap
    from aspose.words_foss.model.nodes.nodecollection import NodeCollection
    from aspose.words_foss.model.settings.proofstate import ProofState
    from aspose.words_foss.model.document.protectiontype import ProtectionType
    from aspose.words_foss.model.formatting import sectattr
    from aspose.words_foss.model.document.vbadocumentevents import VbaDocumentEvents
    from aspose.words_foss.rw.ole.vba.vbaproject import VbaProject
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    StringToObjDictionary = _lazy_import(globals(), 'StringToObjDictionary', 'aspose.foundation.collections.auto.stringtoobjdictionary', 'StringToObjDictionary')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    HeaderFooterType = _lazy_import(globals(), 'HeaderFooterType', 'aspose.words_foss.model.sections.headerfootertype', 'HeaderFooterType')
    NodeCollection = _lazy_import(globals(), 'NodeCollection', 'aspose.words_foss.model.nodes.nodecollection', 'NodeCollection')
    ProofState = _lazy_import(globals(), 'ProofState', 'aspose.words_foss.model.settings.proofstate', 'ProofState')
    ProtectionType = _lazy_import(globals(), 'ProtectionType', 'aspose.words_foss.model.document.protectiontype', 'ProtectionType')
    sectattr = _lazy_import(globals(), 'sectattr', 'aspose.words_foss.model.formatting', 'sectattr')
    VbaDocumentEvents = _lazy_import(globals(), 'VbaDocumentEvents', 'aspose.words_foss.model.document.vbadocumentevents', 'VbaDocumentEvents')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.shape import Shape


class Document_partial_part_3:
    def add(self, watermark: "Shape") -> None:
        # If a section has no headers, it will be linked with the headers of the first section.
        # So, the first section should have headers, and other sections may not have headers.
        self.first_section.add_watermark(watermark, True)
        i = 1
        while i < self.sections.count:
            self.sections[i].add_watermark(watermark, False)
            i += 1

    @property
    def allocated_commands(self) -> list[AllocatedCommand]:
        return self._Document__allocated_commands

    @allocated_commands.setter
    def allocated_commands(self, value: list[AllocatedCommand]) -> None:
        self._Document__allocated_commands = value

    @property
    def attached_toolbars(self) -> list[int]:
        return self._Document__attached_toolbars

    @attached_toolbars.setter
    def attached_toolbars(self, value: list[int]) -> None:
        self._Document__attached_toolbars = value

    def auto_update_track_revisions(self) -> None:
        # Do not turn off tracking if it already is turned on.
        if not self.track_revisions:
            self.track_revisions = (self.protection_type == ProtectionType.AllowOnlyRevisions)

    @property
    def base_uri(self) -> str:
        return self._Document__base_uri

    @base_uri.setter
    def base_uri(self, value: str) -> None:
        self._Document__base_uri = value

    def ensure_minimum(self) -> None:
        from aspose.words_foss.model.sections.section import Section

        self.styles.ensure_minimum()

        # Ensure a section.
        section = self.first_section
        if section is None:
            section = self.append_child(Section(self))

        section.ensure_minimum()

    def expand_table_styles_to_direct_formatting(self) -> None:
        from aspose.words_foss.model.tables.tableformattingexpander import TableFormattingExpander

        expander = TableFormattingExpander()
        for table in self.get_child_nodes(NodeType.Table, True):
            expander.expand(table)

    def get(self) -> "Shape":
        # WORDSNET-28260 Resilience against completely empty document.
        section = self.first_section
        if section is None:
            return None

        # WORDSNET-24516 Resilience when primary header is missing.
        header_primary = section.headers_footers[HeaderFooterType.HeaderPrimary]
        if header_primary is None:
            return None

        shapes = header_primary.shapes
        for shape in shapes:
            if shape.is_watermark:
                return shape

        return None

    @property
    def grammar_checked(self) -> bool:
        return self.doc_pr.ProofStateGrammar != ProofState.None_

    @grammar_checked.setter
    def grammar_checked(self, value: bool) -> None:
        self.doc_pr.ProofStateGrammar = ProofState.Clean if value else ProofState.None_

    def has_cover_page(self) -> bool:
        stds = self.get_child_nodes(NodeType.StructuredDocumentTag, True)
        for std in stds:
            if not std.is_sdt_doc_part:
                continue

            if std.control_properties is None:
                continue

            if std.building_block_gallery != StructuredDocumentTag.CoverPageBuildingBlockGallery:
                continue

            return True

        return False

    @property
    def has_macros(self) -> bool:
        return self._Document__vba_project is not None

    @property
    def include_textboxes_footnotes_endnotes_in_stat(self) -> bool:
        return not self.doc_pr.DoNotIncludeSubDocsInStats

    @include_textboxes_footnotes_endnotes_in_stat.setter
    def include_textboxes_footnotes_endnotes_in_stat(self, value: bool) -> None:
        self.doc_pr.DoNotIncludeSubDocsInStats = not value

    @property
    def key_maps(self) -> list[KeyMap]:
        return self._Document__key_maps

    @key_maps.setter
    def key_maps(self, value: list[KeyMap]) -> None:
        self._Document__key_maps = value

    @property
    def mail_merge_settings(self) -> MailMergeSettings:
        return self.doc_pr.MailMergeSettings

    @mail_merge_settings.setter
    def mail_merge_settings(self, value: MailMergeSettings) -> None:
        argumentutil.check_not_null(value, "value")
        self.doc_pr.MailMergeSettings = value

    def map_file_name(self, fileName: str) -> str:
        # Path.Combine returns fileName without changes if it is an absolute path.
        base_folder = self._Document__base_uri if self._Document__base_uri is not None else ""
        if fileName is None:
            raise ArgumentNullException("path2")
        combined = os.path.join(base_folder, fileName)
        if combined == "":
            raise ArgumentException("The value cannot be an empty string. (Parameter 'path')")
        return os.path.abspath(combined)

    @property
    def open_gl_graphics_context_cache(self) -> StringToObjDictionary[object]:
        if self._Document__open_gl_graphics_context_cache is None:
            self._Document__open_gl_graphics_context_cache = StringToObjDictionary()

        return self._Document__open_gl_graphics_context_cache

    def remove(self) -> None:
        for section in self.sections:
            section.remove_watermark()

    def remove_macros(self) -> None:
        # We always had this behavior for removing toolbar and command customizations too.
        self._Document__attached_toolbars = None
        self._Document__allocated_commands = None
        self._Document__key_maps = None

        self._Document__vba_project = None
        self._Document__vba_document_events = VbaDocumentEvents(0)

    def remove_section_unlock(self, type: ProtectionType) -> None:
        if type != ProtectionType.AllowOnlyFormFields:
            return

        # MSW unconditionally removes Unlocked attribute for single section document only.
        if self.sections.count == 1:
            self.first_section.sect_pr.remove(sectattr.Unlocked)

    def resolve_sdt_xml_mapping(self) -> None:
        sdts = self.get_child_nodes(NodeType.StructuredDocumentTag, True)
        for sdt in sdts:
            sdt.xml_mapping.resolve_custom_xml_part()

    @property
    def spelling_checked(self) -> bool:
        return self.doc_pr.ProofStateSpelling != ProofState.None_

    @spelling_checked.setter
    def spelling_checked(self, value: bool) -> None:
        self.doc_pr.ProofStateSpelling = ProofState.Clean if value else ProofState.None_

    @property
    def track_revisions(self) -> bool:
        return self.doc_pr.TrackRevisions

    @track_revisions.setter
    def track_revisions(self, value: bool) -> None:
        self.doc_pr.TrackRevisions = value

    def update_table_layout(self) -> None:
        # WORDSNET-749 Word seems to store incorrect width values if the preferred widths
        # of the cells are percents. In this case, we should recalculate the widths.
        tables = NodeCollection(self, NodeType.Table, True)
        for table in tables:
            # Only invoke topmost tables because nested tables are handled by their parent tables.
            if not table.is_nested:
                table.update_layout()

    @property
    def vba_document_events(self) -> VbaDocumentEvents:
        return self._Document__vba_document_events

    @vba_document_events.setter
    def vba_document_events(self, value: VbaDocumentEvents) -> None:
        self._Document__vba_document_events = value

    @property
    def vba_project(self) -> VbaProject:
        return self._Document__vba_project

    @vba_project.setter
    def vba_project(self, value: VbaProject) -> None:
        self._Document__vba_project = value