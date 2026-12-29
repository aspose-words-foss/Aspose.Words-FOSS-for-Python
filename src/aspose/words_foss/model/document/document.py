from __future__ import annotations

import datetime
import os
import typing
from typing import overload

from dotnet.exceptions import Exception

from aspose.foundation.base import debug


from aspose.words_foss.model.document.documentbase import DocumentBase
from aspose.words_foss.model.formatting.isectionattrsource import ISectionAttrSource
from aspose.words_foss.model.drawing.watermark.iwatermarkprovider import IWatermarkProvider
from aspose.words_foss.model.document.loadformat import LoadFormat
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.document.document_partial_part_1 import Document_partial_part_1
from aspose.words_foss.model.document.document_partial_part_2 import Document_partial_part_2
from aspose.words_foss.model.document.document_partial_part_3 import Document_partial_part_3
from aspose.words_foss.model.document.document_partial_part_4 import Document_partial_part_4
from aspose.words_foss.model.document.document_partial_part_5 import Document_partial_part_5
from aspose.words_foss.model.document.document_partial_part_6 import Document_partial_part_6
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import File
    from dotnet.encoding import MemoryStream
    from dotnet.encoding import streams
    from dotnet.exceptions import ArgumentNullException
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import encodingutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.base import uriutil
    from aspose.foundation.common import systempal
    from aspose.foundation.common import ziputilpal
    from aspose.foundation.ss.filesystem import FileSystem
    from aspose.words_foss.model.document import fileformatutil
    from aspose.words_foss.model.progress import progressutils
    from aspose.words_foss import resourceutil
    from aspose.words_foss.assemblyconstants import AssemblyConstants
    from aspose.words_foss.model.properties.builtindocumentproperties import BuiltInDocumentProperties
    from aspose.words_foss.model.progress.cancellationexception import CancellationException
    from aspose.words_foss.model.markup.custompartcollection import CustomPartCollection
    from aspose.words_foss.model.markup.customxmlpartcollection import CustomXmlPartCollection
    from aspose.words_foss.model.digitalsignatures.digitalsignaturecollection import DigitalSignatureCollection
    from aspose.words_foss.model.document.documentctormode import DocumentCtorMode
    from aspose.words_foss.model.loading.editinglanguage import EditingLanguage
    from aspose.words_foss.rw.factories.fileformatdetector import FileFormatDetector
    from aspose.words_foss.model.document.mappedcustomxmlupdater import MappedCustomXmlUpdater
    from aspose.words_foss.model.loading.resourceloadingaction import ResourceLoadingAction
    from aspose.words_foss.model.loading.resourceloadingargs import ResourceLoadingArgs
    from aspose.words_foss.model.loading.resourcetype import ResourceType
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.model.sections.sectioncollection import SectionCollection
    from aspose.words_foss.model.document.suspendmappedcustomxmlupdatedocument import SuspendMappedCustomXmlUpdateDocument
    from aspose.words_foss.model.webextensions.collections.taskpanecollection import TaskPaneCollection
    from aspose.words_foss.model.document.vbadocumentevents import VbaDocumentEvents
else:
    File = _lazy_import(globals(), 'File', 'dotnet.encoding', 'File')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    encodingutil = _lazy_import(globals(), 'encodingutil', 'aspose.foundation.base', 'encodingutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    uriutil = _lazy_import(globals(), 'uriutil', 'aspose.foundation.base', 'uriutil')
    systempal = _lazy_import(globals(), 'systempal', 'aspose.foundation.common', 'systempal')
    ziputilpal = _lazy_import(globals(), 'ziputilpal', 'aspose.foundation.common', 'ziputilpal')
    FileSystem = _lazy_import(globals(), 'FileSystem', 'aspose.foundation.ss.filesystem', 'FileSystem')
    fileformatutil = _lazy_import(globals(), 'fileformatutil', 'aspose.words_foss.model.document', 'fileformatutil')
    progressutils = _lazy_import(globals(), 'progressutils', 'aspose.words_foss.model.progress', 'progressutils')
    resourceutil = _lazy_import(globals(), 'resourceutil', 'aspose.words_foss', 'resourceutil')
    AssemblyConstants = _lazy_import(globals(), 'AssemblyConstants', 'aspose.words_foss.assemblyconstants', 'AssemblyConstants')
    BuiltInDocumentProperties = _lazy_import(globals(), 'BuiltInDocumentProperties', 'aspose.words_foss.model.properties.builtindocumentproperties', 'BuiltInDocumentProperties')
    CancellationException = _lazy_import(globals(), 'CancellationException', 'aspose.words_foss.model.progress.cancellationexception', 'CancellationException')
    CustomPartCollection = _lazy_import(globals(), 'CustomPartCollection', 'aspose.words_foss.model.markup.custompartcollection', 'CustomPartCollection')
    CustomXmlPartCollection = _lazy_import(globals(), 'CustomXmlPartCollection', 'aspose.words_foss.model.markup.customxmlpartcollection', 'CustomXmlPartCollection')
    DigitalSignatureCollection = _lazy_import(globals(), 'DigitalSignatureCollection', 'aspose.words_foss.model.digitalsignatures.digitalsignaturecollection', 'DigitalSignatureCollection')
    DocumentCtorMode = _lazy_import(globals(), 'DocumentCtorMode', 'aspose.words_foss.model.document.documentctormode', 'DocumentCtorMode')
    EditingLanguage = _lazy_import(globals(), 'EditingLanguage', 'aspose.words_foss.model.loading.editinglanguage', 'EditingLanguage')
    FileFormatDetector = _lazy_import(globals(), 'FileFormatDetector', 'aspose.words_foss.rw.factories.fileformatdetector', 'FileFormatDetector')
    MappedCustomXmlUpdater = _lazy_import(globals(), 'MappedCustomXmlUpdater', 'aspose.words_foss.model.document.mappedcustomxmlupdater', 'MappedCustomXmlUpdater')
    ResourceLoadingAction = _lazy_import(globals(), 'ResourceLoadingAction', 'aspose.words_foss.model.loading.resourceloadingaction', 'ResourceLoadingAction')
    ResourceLoadingArgs = _lazy_import(globals(), 'ResourceLoadingArgs', 'aspose.words_foss.model.loading.resourceloadingargs', 'ResourceLoadingArgs')
    ResourceType = _lazy_import(globals(), 'ResourceType', 'aspose.words_foss.model.loading.resourcetype', 'ResourceType')
    RevisionsView = _lazy_import(globals(), 'RevisionsView', 'aspose.words_foss.model.document.revisionsview', 'RevisionsView')
    SectionCollection = _lazy_import(globals(), 'SectionCollection', 'aspose.words_foss.model.sections.sectioncollection', 'SectionCollection')
    SuspendMappedCustomXmlUpdateDocument = _lazy_import(globals(), 'SuspendMappedCustomXmlUpdateDocument', 'aspose.words_foss.model.document.suspendmappedcustomxmlupdatedocument', 'SuspendMappedCustomXmlUpdateDocument')
    TaskPaneCollection = _lazy_import(globals(), 'TaskPaneCollection', 'aspose.words_foss.model.webextensions.collections.taskpanecollection', 'TaskPaneCollection')
    VbaDocumentEvents = _lazy_import(globals(), 'VbaDocumentEvents', 'aspose.words_foss.model.document.vbadocumentevents', 'VbaDocumentEvents')


class Document(Document_partial_part_1, Document_partial_part_2, Document_partial_part_3, Document_partial_part_4, Document_partial_part_5, Document_partial_part_6, DocumentBase, ISectionAttrSource, IWatermarkProvider):
    VbaSignaturePrefixLength: int = 8

    @classmethod
    def _static_init(cls) -> None:
        encodingutil.register_encodings()

    @overload
    def __init__(self, documentCtorMode: DocumentCtorMode, /) -> None: ...
    @overload
    def __init__(self, documentCtorMode: DocumentCtorMode, loadOptions: LoadOptions, /) -> None: ...
    @overload
    def __init__(self, stream: typing.IO[bytes], loadOptions: LoadOptions, increaseCredit: bool, /) -> None: ...
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, fileName: str, /) -> None: ...
    @overload
    def __init__(self, fileName: str, loadOptions: LoadOptions, /) -> None: ...
    @overload
    def __init__(self, stream: typing.IO[bytes], /) -> None: ...
    @overload
    def __init__(self, stream: typing.IO[bytes], loadOptions: LoadOptions, /) -> None: ...
    @overload
    def __init__(self, fileName: os.PathLike[str], loadOptions: LoadOptions = ..., /) -> None: ...
    def __init__(self, documentCtorMode: DocumentCtorMode | typing.IO[bytes] | str | os.PathLike[str] = ..., loadOptions: LoadOptions = ..., increaseCredit: bool = ..., /) -> None:
        from aspose.words_foss_bridge.routing import open_via_gateway
        if isinstance(documentCtorMode, os.PathLike):
            documentCtorMode = os.fspath(documentCtorMode)
        docx = open_via_gateway(documentCtorMode, loadOptions)
        if docx is not None:
            documentCtorMode, loadOptions, source_format = docx
        self._init_port(documentCtorMode, loadOptions, increaseCredit)
        if docx is not None:
            self._source_load_format = source_format  # why: original_load_format names the file's format, not DOCX

    def _init_port(self, documentCtorMode: DocumentCtorMode | typing.IO[bytes] | str = ..., loadOptions: LoadOptions = ..., increaseCredit: bool = ..., /) -> None:
        # Base constructor and field initializers run once, in the innermost constructor.
        DocumentBase.__init__(self)
        self.__built_in_document_properties = BuiltInDocumentProperties()
        self.__custom_document_properties = None
        self.__glossary = None
        self.__theme = None
        self.__custom_xml_parts = CustomXmlPartCollection()
        self.__package_custom_parts = CustomPartCollection()
        self.__digital_signatures = DigitalSignatureCollection()
        self.__frame = None
        self.__dropdown_strings = None
        self.__comp_obj = None
        self.__mso_envelope = None
        self.__attached_toolbars = None
        self.__allocated_commands = None
        self.__key_maps = None
        self.__vba_document_events = VbaDocumentEvents(0)
        self.__vba_project = None
        self.__original_file_name = None
        self.__saved_file_name = None
        self.__original_load_format = LoadFormat.Auto
        self.__base_uri = None
        self.__sections_cache = None
        self.__open_gl_graphics_context_cache = None
        self.__footnote_options_cache = None
        self.__endnote_options_cache = None
        self.__revisions_cache = None
        self.__field_num_list_labels = None
        self.__toc_entry_bookmark_index = 256000000
        self.__field_options_cache = None
        self.FixedPageFormatStoringMilliseconds = 0
        self.__track_revisions_enabled = False
        self.__revision_tracking_lock_count = 0
        self.__move_revision_tracking_lock_count = 0
        self.__edit_session = None
        self.__current_date_time_cache = datetime.datetime.min
        self.__font_settings = None
        self.__font_provider = None
        self.__revisions_view = RevisionsView.Original
        self.__web_extension_task_panes = TaskPaneCollection()
        self.__watermark = None
        self.__mapped_custom_xml_updater = None
        self.__bibliography = None
        self.__compliance_info = None
        self.__field_update_progress_context = None

        if documentCtorMode is ...:
            # Document(): this(BlankDocumentNode)
            self.load_blank(None)
            self.set_locale_defaults_for_new_document()
            return

        if isinstance(documentCtorMode, DocumentCtorMode):
            # Document(mode) and Document(mode, loadOptions)
            if loadOptions is ...:
                loadOptions = None
            if documentCtorMode == DocumentCtorMode.BlankDocumentNode:
                self.load_blank(None)
                self.set_locale_defaults_for_new_document()
            elif documentCtorMode == DocumentCtorMode.EmptyDocumentNode:
                if loadOptions is not None:
                    self.post_load_tasks(loadOptions)
            return

        if isinstance(documentCtorMode, str):
            # Document(fileName) and Document(fileName, loadOptions)
            file_name = documentCtorMode
            if loadOptions is ...:
                loadOptions = None
            argumentutil.check_has_chars(file_name, "fileName")
            self.__original_file_name = file_name
            self.__base_uri = self.get_base_uri_from_file_name(file_name)
            resource_loading_callback = loadOptions.resource_loading_callback if loadOptions is not None else None
            stream = self.open_document_stream(file_name, resource_loading_callback)
            if stream is None:
                return
            with stream:
                self.load(stream, loadOptions)
            self.attach_mapped_custom_xml_updater()
            return

        # Document(stream), Document(stream, loadOptions) and Document(stream, loadOptions, increaseCredit)
        stream = documentCtorMode
        if loadOptions is ...:
            loadOptions = None
        if stream is None:
            raise ArgumentNullException("stream")
        self.load(stream, loadOptions)
        if increaseCredit is ...:
            self.attach_mapped_custom_xml_updater()

    def attach_mapped_custom_xml_updater(self) -> None:
        self.__mapped_custom_xml_updater = MappedCustomXmlUpdater(self)
        self.add_internal_node_changing_callback(self.__mapped_custom_xml_updater)

    @property
    def built_in_document_properties(self) -> BuiltInDocumentProperties:
        return self.__built_in_document_properties

    @property
    def compliance_info(self) -> OoxmlComplianceInfo:
        return self.__compliance_info

    @compliance_info.setter
    def compliance_info(self, value: OoxmlComplianceInfo) -> None:
        self.__compliance_info = value

    @property
    def field_update_progress_context(self) -> FieldUpdateProgressContext:
        return self.__field_update_progress_context

    @field_update_progress_context.setter
    def field_update_progress_context(self, value: FieldUpdateProgressContext) -> None:
        self.__field_update_progress_context = value

    @property
    def first_section(self) -> Section:
        return self.get_child(NodeType.Section, 0, False)

    @property
    def font_settings(self) -> FontSettings:
        return self.__font_settings

    @font_settings.setter
    def font_settings(self, value: FontSettings) -> None:
        self.__font_settings = value

    @staticmethod
    def get_base_uri_from_file_name(fileName: str) -> str:
        has_file_scheme = uriutil.has_file_scheme(fileName)

        if has_file_scheme:
            fileName = uriutil.remove_file_scheme_prefix(fileName)

        # WORDSNET-26735 Correctly extract base URI in case when a document is loaded from a URI.
        if uriutil.is_href_with_scheme(fileName):
            return uriutil.get_directory_href_with_scheme(fileName)

        directory_name = os.path.dirname(fileName)

        if has_file_scheme:
            directory_name = uriutil.add_file_scheme_prefix(directory_name)

        return directory_name

    @staticmethod
    def get_base_uri_from_load_options(loadOptions: LoadOptions, originalFileName: str) -> str:
        if not stringutil.has_chars(loadOptions.base_uri):
            return ""

        if stringutil.has_chars(originalFileName):
            if uriutil.has_file_scheme(originalFileName):
                originalFileName = uriutil.remove_file_scheme_prefix(originalFileName)

            # WORDSNET-26575 If a document is loaded from a URI and base URI specified in load options
            # doesn't have a scheme and document's URI has a scheme, we append that scheme to base URI.
            if uriutil.is_href_with_scheme(originalFileName) and not uriutil.is_href_with_scheme(loadOptions.base_uri):
                scheme = uriutil.get_scheme(originalFileName)
                return scheme + "://" + loadOptions.base_uri

        return loadOptions.base_uri

    def load(self, stream: typing.IO[bytes], loadOptions: LoadOptions) -> None:

        # WORDSNET-8678 Some of customers are complaining because AW cannot load zero size file
        if streams.length(stream) <= 0:
            self.load_blank(loadOptions)
            self.set_locale_defaults_for_new_document()
            return

        # If the user gives us no load options, use default.
        if loadOptions is None:
            from aspose.words_foss.model.loading.loadoptions import LoadOptions
            loadOptions = LoadOptions()

        # Setup warning callback.
        if loadOptions.warning_callback is not None:
            self.warning_callback = loadOptions.warning_callback

        if loadOptions.load_format != LoadFormat.Auto:
            # The user has specified the format explicitly; attempt it, and on failure auto-detect.
            saved_pos = stream.tell()
            try:
                self.load_core(stream, loadOptions)
                return
            except Exception:
                # Original LoadOption object must not be changed during loading.
                loadOptions = loadOptions.clone()
                loadOptions.load_format = LoadFormat.Auto
                stream.seek(saved_pos)

                # WORDSNET-22014 Remove loaded nodes to avoid content duplication.
                self.reset_state()

        # Load with auto detection.
        self.load_core(stream, loadOptions)

    def load_blank(self, origLoadOptions: LoadOptions) -> None:
        from aspose.words_foss.model.loading.loadoptions import LoadOptions

        resource_name = "Aspose.Words.Resources.Blank.docx"
        with resourceutil.fetch_resource_stream(resource_name) as stream:
            # WORDSNET-19906 Specify LoadFormat.Docx explicitly to skip file format detection.
            blank_doc_load_options = LoadOptions()
            blank_doc_load_options.load_format = LoadFormat.Docx
            blank_doc_load_options.is_loading_blank_document = True

            # WORDSNET-23836 Notify about progress when blank document is loading.
            blank_doc_load_options.progress_callback = origLoadOptions.progress_callback if origLoadOptions is not None else None

            self.load(stream, blank_doc_load_options)

        # Make sure the new document does not have some rubbish in the properties.
        self.built_in_document_properties.author = ""
        self.built_in_document_properties.company = ""
        self.built_in_document_properties.created_time = datetime.datetime.min
        self.built_in_document_properties.last_saved_by = ""
        self.built_in_document_properties.last_saved_time = datetime.datetime.min
        # WORDSNET-969 Platform-specific Creator tag in PDF tests causes separate golds for Java. Use Family instead of Product.
        self.built_in_document_properties.name_of_application = AssemblyConstants.Family
        self.built_in_document_properties.revision_number = 1

        # Blank.docx contains some locale identifiers assigned to the styles that we don't want, remove them.
        self.styles.remove_locale_ids_from_styles()

        # WORDSNET-6478 We should set this props to false, because we load Doc file, where this prop is true.
        self.doc_pr.CompatibilityOptions.ui_compat_97_to_2003 = False

        # WORDSNET-16234 Reset EmbedSystemFonts in both places so they are synchronized.
        self.font_infos.embed_system_fonts = False
        self.doc_pr.EmbedSystemFonts = False

    def load_core(self, stream: typing.IO[bytes], loadOptions: LoadOptions) -> None:

        try:
            # Auto-recover from one frequent user's mistake - attempt to load from a memory stream
            # that was written to just before. Its position will be at the end, reset to start.
            if stream.tell() == streams.length(stream):
                stream.seek(0)

            # The lines copy the data we need from loadOptions into this document instance.
            self.setup_load_warning_callback(loadOptions)

            # WORDSNET-927 Use ResourceLoadingCallback specified in LoadOptions.
            self.resource_loading_callback = loadOptions.resource_loading_callback
            self.font_settings = loadOptions.font_settings

            base_uri_from_load_options = self.get_base_uri_from_load_options(loadOptions, self.__original_file_name)
            if stringutil.has_chars(base_uri_from_load_options):
                self.__base_uri = base_uri_from_load_options

            # Perform file format detection if required.
            file_format_info = None
            if loadOptions.load_format == LoadFormat.Auto:
                detector = FileFormatDetector()
                file_format_info = detector.detect(stream, loadOptions.encoding)

                # WORDSNET-26415 Fallback into WordDocument stream to get actual document content.
                if file_format_info.EmbeddedInWordDocument:
                    fs = FileSystem(stream)
                    stream = fs.root["WordDocument"]

                # WORDSNET-24408 Fallback unknown format to TXT depending on input file extension.
                # WORDSNET-24982, 25109. Word does not fallback to TXT for ZIP-archives.
                # WORDSNET-27211 Don't fallback to TXT when load format specified explicitly.
                if (file_format_info.load_format == LoadFormat.Unknown) and not ziputilpal.is_zip_file(stream) and (self.__original_load_format == LoadFormat.Auto):
                    # WORDSNET-24603, 24609. Fallback unknown format to TXT for all streams, but not only FileStream.
                    file_name = getattr(stream, "name", None)
                    ext = os.path.splitext(file_name)[1].lower() if isinstance(file_name, str) else ""

                    # .sxw is kept for backward compatibility, as in the C# code.
                    if (ext != ".docx") and (ext != ".odt") and (ext != ".sxw"):
                        file_format_info.set_load_format(LoadFormat.Text)
                        file_format_info.set_encoding(detector.encoding)

                self.__original_load_format = file_format_info.load_format
            else:
                # WORDSNET-27211 The customer set the load format explicitly. Let's just use it.
                self.__original_load_format = loadOptions.load_format

            progressutils.warn_when_progress_unsupported(
                self.__original_load_format, loadOptions.warning_callback, loadOptions.progress_callback)

            from aspose.words_foss.rw.factories import readerfactory

            document_reader = readerfactory.create_reader(
                stream, loadOptions, self.__original_load_format, file_format_info, self)

            with SuspendMappedCustomXmlUpdateDocument(self):

                if document_reader.is_encrypted:
                    decrypted_stream = document_reader.decrypt()
                    # The easiest way to proceed here is to recurse.
                    self.load_core(decrypted_stream, loadOptions)
                    # Return, to avoid executing the common code below second time.
                    return

                document_reader.read()

                if fileformatutil.is_page_setup_applicable(self.__original_load_format) and (loadOptions.language_preferences.default_editing_language != EditingLanguage.EnglishUS):
                    self.first_section.set_paper_size_by_language(loadOptions.language_preferences.default_editing_language)

                self.post_load_tasks(loadOptions)

                if loadOptions.update_dirty_fields:
                    from aspose.words_foss.model.fields.update.fieldupdater import FieldUpdater
                    FieldUpdater.update_dirty_fields(self)
        except Exception as e:
            # Cancellation was requested from the progress callback.
            cancellation_exception = e if isinstance(e, CancellationException) else None
            if cancellation_exception is not None and cancellation_exception.inner_exception is not None:
                raise cancellation_exception.inner_exception

            raise fileformatutil.convert_load_exception(e)

    @overload
    @staticmethod
    def open_document_stream(pathOrUri: str, resourceLoadingCallback: IResourceLoadingCallback, /) -> typing.IO[bytes]: ...
    @overload
    @staticmethod
    def open_document_stream(pathOrUri: str, resourceLoadingCallback: IResourceLoadingCallback, useCallbackIfHrefWithSchemeOnly: bool, /) -> typing.IO[bytes]: ...
    @staticmethod
    def open_document_stream(pathOrUri: str, resourceLoadingCallback: IResourceLoadingCallback, useCallbackIfHrefWithSchemeOnly: bool = ..., /) -> typing.IO[bytes]:
        if useCallbackIfHrefWithSchemeOnly is ...:
            useCallbackIfHrefWithSchemeOnly = True

        if not useCallbackIfHrefWithSchemeOnly or uriutil.is_href_with_scheme(pathOrUri):
            if resourceLoadingCallback is not None:
                args = ResourceLoadingArgs("", pathOrUri, ResourceType.Document)
                action = resourceLoadingCallback.resource_loading(args)
                if action == ResourceLoadingAction.Default:
                    return systempal.open_stream_from_href(pathOrUri)
                if action == ResourceLoadingAction.Skip:
                    return None
                if action == ResourceLoadingAction.UserProvided:
                    return MemoryStream(args.get_data()) if not args.is_data_empty else None
                return None

            return systempal.open_stream_from_href(pathOrUri)

        return File.open_read(pathOrUri)

    def post_load_tasks(self, loadOptions: LoadOptions) -> None:
        from aspose.words_foss.model.validation.documentpostloader import DocumentPostLoader
        post_loader = DocumentPostLoader()
        post_loader.execute(self, loadOptions, self.__original_load_format)

    @property
    def sections(self) -> SectionCollection:
        if self.__sections_cache is None:
            self.__sections_cache = SectionCollection(self)
        return self.__sections_cache

    def set_locale_defaults_for_new_document(self) -> None:
        for section in self.sections:
            section.sect_pr.set_locale_defaults_for_new_document()

    def setup_load_warning_callback(self, loadOptions: LoadOptions) -> None:
        if loadOptions is None:
            return

        # INSP DD This code deserves a comment.
        if loadOptions.warning_callback is not None:
            self.warning_callback = loadOptions.warning_callback
        elif self.warning_callback is not None:
            loadOptions.warning_callback = self.warning_callback

    page_count = _api.forward(['built_in_document_properties', 'pages'], 0)


Document._static_init()


from inspect import getattr_static as _static

Document.__init__ = _api.keywords(_static(Document, '__init__'), False, [['documentCtorMode'], ['documentCtorMode', 'loadOptions'], ['stream', 'loadOptions', 'increaseCredit'], [], ['fileName'], ['fileName', 'loadOptions'], ['stream'], ['stream', 'loadOptions']])
