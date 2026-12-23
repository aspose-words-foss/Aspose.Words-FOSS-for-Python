from __future__ import annotations
from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.ss.memorystorage import MemoryStorage
    from aspose.words_foss.model.markup.custompartcollection import CustomPartCollection
    from aspose.words_foss.model.markup.customxmlpartcollection import CustomXmlPartCollection
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.fonts.documentfontprovider import DocumentFontProvider
    from aspose.words_foss.model.revisions.editsession import EditSession
    from aspose.words_foss.model.footnotes.endnoteoptions import EndnoteOptions
    from aspose.words_foss.model.footnotes.footnoteoptions import FootnoteOptions
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.saving.ooxmlcompliance import OoxmlCompliance
    from aspose.words_foss.rw.ole.vba.vbaproject import VbaProject
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    DocumentBase = _lazy_import(globals(), 'DocumentBase', 'aspose.words_foss.model.document.documentbase', 'DocumentBase')
    DocumentFontProvider = _lazy_import(globals(), 'DocumentFontProvider', 'aspose.words_foss.model.fonts.documentfontprovider', 'DocumentFontProvider')
    EditSession = _lazy_import(globals(), 'EditSession', 'aspose.words_foss.model.revisions.editsession', 'EditSession')
    EndnoteOptions = _lazy_import(globals(), 'EndnoteOptions', 'aspose.words_foss.model.footnotes.endnoteoptions', 'EndnoteOptions')
    FootnoteOptions = _lazy_import(globals(), 'FootnoteOptions', 'aspose.words_foss.model.footnotes.footnoteoptions', 'FootnoteOptions')
    OoxmlCompliance = _lazy_import(globals(), 'OoxmlCompliance', 'aspose.words_foss.model.saving.ooxmlcompliance', 'OoxmlCompliance')
    VbaProject = _lazy_import(globals(), 'VbaProject', 'aspose.words_foss.rw.ole.vba.vbaproject', 'VbaProject')

if TYPE_CHECKING:
    from aspose.words_foss.model.bibliography.bibliography import Bibliography
    from aspose.words_foss.model.properties.customdocumentproperties import CustomDocumentProperties
    from aspose.words_foss.model.document.document import Document


class Document_partial_part_6:
    @property
    def bibliography(self) -> "Bibliography":
        from aspose.words_foss.model.bibliography.bibliography import Bibliography

        if self._Document__bibliography is None:
            self._Document__bibliography = Bibliography(self)
        return self._Document__bibliography

    @overload
    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener, /) -> Node: ...

    @overload
    def clone(self) -> "Document": ...

    @overload
    def clone(self, isCloneChildren: bool, /) -> Node: ...

    def clone(self, isCloneChildren: bool = ..., cloningListener: INodeCloningListener = ..., /) -> "Node | Document":
        if isCloneChildren is ...:
            new_doc = self.clone(True)
            return new_doc
        if cloningListener is ...:
            cloningListener = None

        lhs = DocumentBase.clone(self, isCloneChildren, cloningListener)

        # Clone only objects that can be changed during the document lifetime.
        lhs._Document__built_in_document_properties = self._Document__built_in_document_properties.clone()

        lhs._Document__custom_document_properties = self.custom_document_properties.clone()
        lhs._Document__custom_document_properties.set_document(lhs)

        if self._Document__glossary is not None:
            lhs.glossary_document = self._Document__glossary.clone(True, cloningListener)

        if self._Document__theme is not None:
            lhs._Document__theme = self._Document__theme.clone()

        if self.compliance_info is not None:
            lhs.compliance_info = self.compliance_info.clone()

        lhs._Document__custom_xml_parts = self._Document__custom_xml_parts.clone()
        lhs._Document__package_custom_parts = self._Document__package_custom_parts.clone()

        if self._Document__bibliography is not None:
            lhs._Document__bibliography = self._Document__bibliography.clone(lhs)

        # Create a copy of CompObj to save a cloned document in a thread-safe manner.
        if self._Document__comp_obj is not None:
            self.clone_comp_obj(lhs)

        if self._Document__vba_project is not None:
            lhs._Document__vba_project = self._Document__vba_project.clone()

        # Facade objects are reset to null.
        lhs._Document__sections_cache = None
        lhs._Document__footnote_options_cache = None
        lhs._Document__endnote_options_cache = None
        lhs._Document__revisions_cache = None

        # DEBUG build: the font provider cache is cloned.
        if lhs._Document__font_provider is not None:
            lhs._Document__font_provider = self._Document__font_provider.clone()

        lhs._Document__field_num_list_labels = None

        if self._Document__edit_session is not None:
            lhs._Document__edit_session = EditSession(
                self._Document__edit_session.author,
                self._Document__edit_session.date_time,
            )

        # SDT nodes are cloned before cloning custom XML parts, so parts are reassigned here.
        lhs.resolve_sdt_xml_mapping()

        lhs.doc_pr.Rsids = self.doc_pr.Rsids.clone()

        if lhs._Document__mapped_custom_xml_updater is not None:
            lhs.attach_mapped_custom_xml_updater()

        return lhs

    @property
    def compliance(self) -> OoxmlCompliance:
        if self.compliance_info is None:
            return OoxmlCompliance.Ecma376_2006

        core = self.compliance_info.compliance
        if core == OoxmlComplianceCore.Ecma376:
            return OoxmlCompliance.Ecma376_2006
        if core == OoxmlComplianceCore.IsoTransitional:
            return OoxmlCompliance.Iso29500_2008_Transitional
        if core == OoxmlComplianceCore.IsoStrict:
            return OoxmlCompliance.Iso29500_2008_Strict
        return OoxmlCompliance.Ecma376_2006

    @property
    def custom_document_properties(self) -> "CustomDocumentProperties":
        from aspose.words_foss.model.properties.customdocumentproperties import CustomDocumentProperties

        if self._Document__custom_document_properties is None:
            self._Document__custom_document_properties = CustomDocumentProperties(self)
        return self._Document__custom_document_properties

    @property
    def custom_xml_parts(self) -> CustomXmlPartCollection:
        return self._Document__custom_xml_parts

    @custom_xml_parts.setter
    def custom_xml_parts(self, value: CustomXmlPartCollection) -> None:
        argumentutil.check_not_null(value, "customXmlParts")
        self._Document__custom_xml_parts = value

    @property
    def endnote_options(self) -> EndnoteOptions:
        if self._Document__endnote_options_cache is None:
            self._Document__endnote_options_cache = EndnoteOptions(self)
        return self._Document__endnote_options_cache

    @property
    def font_provider(self) -> DocumentFontProvider:
        if self._Document__font_provider is None:
            self._Document__font_provider = DocumentFontProvider(self)
        return self._Document__font_provider

    @property
    def footnote_options(self) -> FootnoteOptions:
        if self._Document__footnote_options_cache is None:
            self._Document__footnote_options_cache = FootnoteOptions(self)
        return self._Document__footnote_options_cache

    @property
    def package_custom_parts(self) -> CustomPartCollection:
        return self._Document__package_custom_parts

    @package_custom_parts.setter
    def package_custom_parts(self, value: CustomPartCollection) -> None:
        argumentutil.check_not_null(value, "packageCustomParts")
        self._Document__package_custom_parts = value

    def read_vba_project(self, storage: MemoryStorage, signature: list[int]) -> None:
        if storage is not None:
            self._Document__vba_project = VbaProject(storage)
            self._Document__vba_project.signature = signature


from inspect import getattr_static as _static

Document_partial_part_6.clone = _api.keywords(_static(Document_partial_part_6, 'clone'), False, [['isCloneChildren', 'cloningListener'], [], ['isCloneChildren']])
