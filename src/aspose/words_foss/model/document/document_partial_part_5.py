from __future__ import annotations

import os
import typing
from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.document.saveformat import SaveFormat
from aspose.words_foss.foss_saving import PdfSaveOptions
import io
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import datetimeutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import systempal
    from dotnet.encoding import File
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.rw.factories.fileformatdetector import FileFormatDetector
    from aspose.words_foss.model.saving.ooxmlsaveoptions import OoxmlSaveOptions
    from aspose.words_foss.model.saving.saveoptions import SaveOptions
    from aspose.words_foss.model.saving.saveoutputparameters import SaveOutputParameters
    from aspose.words_foss.model.progress import progressutils
    from aspose.words_foss.model.document import warningsource
    from aspose.words_foss.model.document import warningstrings
    from aspose.words_foss.model.document import warningtype
    from aspose.words_foss.model.warnings import warningutil
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    datetimeutil = _lazy_import(globals(), 'datetimeutil', 'aspose.foundation.base', 'datetimeutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    systempal = _lazy_import(globals(), 'systempal', 'aspose.foundation.common', 'systempal')
    File = _lazy_import(globals(), 'File', 'dotnet.encoding', 'File')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    FileFormatDetector = _lazy_import(globals(), 'FileFormatDetector', 'aspose.words_foss.rw.factories.fileformatdetector', 'FileFormatDetector')
    OoxmlSaveOptions = _lazy_import(globals(), 'OoxmlSaveOptions', 'aspose.words_foss.model.saving.ooxmlsaveoptions', 'OoxmlSaveOptions')
    SaveOptions = _lazy_import(globals(), 'SaveOptions', 'aspose.words_foss.model.saving.saveoptions', 'SaveOptions')
    progressutils = _lazy_import(globals(), 'progressutils', 'aspose.words_foss.model.progress', 'progressutils')
    warningsource = _lazy_import(globals(), 'warningsource', 'aspose.words_foss.model.document', 'warningsource')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    warningtype = _lazy_import(globals(), 'warningtype', 'aspose.words_foss.model.document', 'warningtype')
    warningutil = _lazy_import(globals(), 'warningutil', 'aspose.words_foss.model.warnings', 'warningutil')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.document import Document
    from aspose.words_foss.model.document.saveinfo import SaveInfo


class Document_partial_part_5:
    @property
    def attached_template(self) -> str:
        return self.doc_pr.AttachedTemplate

    @attached_template.setter
    def attached_template(self, value: str) -> None:
        argumentutil.check_not_null(value, "value")
        self.doc_pr.AttachedTemplate = value

    @overload
    def copy_styles_from_template(self, template: str, /) -> None: ...
    @overload
    def copy_styles_from_template(self, template: Document, /) -> None: ...
    def copy_styles_from_template(self, template: str | Document, /) -> None:
        if isinstance(template, str):
            from aspose.words_foss.model.document.document import Document
            # WORDSNET-20391 This resource is defined by user, there is no need to use IResourceLoadingCallback.
            with systempal.open_stream_from_href(template) as stream:
                template_doc = Document(stream, None, False)
                self.copy_styles_from_template(template_doc)
        else:
            self.styles.copy_styles_from_template(template.styles)

    @overload
    def save(self, fileName: str, /) -> SaveOutputParameters: ...
    @overload
    def save(self, fileName: str, saveFormat: SaveFormat, /) -> SaveOutputParameters: ...
    @overload
    def save(self, fileName: str, saveOptions: SaveOptions, /) -> SaveOutputParameters: ...
    @overload
    def save(self, stream: typing.IO[bytes], fileName: str, saveOptions: SaveOptions, /) -> SaveOutputParameters: ...
    @overload
    def save(self, stream: typing.IO[bytes], saveFormat: SaveFormat, /) -> SaveOutputParameters: ...
    @overload
    def save(self, stream: typing.IO[bytes], saveOptions: SaveOptions, /) -> SaveOutputParameters: ...
    @overload
    def save(self, fileName: str, saveOptions: PdfSaveOptions, /) -> SaveOutputParameters: ...
    @overload
    def save(self, stream: typing.IO[bytes], saveOptions: PdfSaveOptions, /) -> SaveOutputParameters: ...
    @overload
    def save(self, fileName: os.PathLike[str], saveFormat: SaveFormat | SaveOptions | PdfSaveOptions = ..., /) -> SaveOutputParameters: ...
    @overload
    def save(self, stream: typing.IO[bytes], fileName: os.PathLike[str], saveOptions: SaveOptions, /) -> SaveOutputParameters: ...
    def save(self, fileName: str | os.PathLike[str] | typing.IO[bytes], saveFormat: SaveFormat | SaveOptions | PdfSaveOptions | str | os.PathLike[str] = ..., saveOptions: SaveOptions = ..., /) -> SaveOutputParameters:
        from aspose.words_foss_bridge.routing import save_via_bridge
        if isinstance(fileName, os.PathLike):
            fileName = os.fspath(fileName)
        if isinstance(saveFormat, os.PathLike):
            saveFormat = os.fspath(saveFormat)
        result = save_via_bridge(self, fileName, saveFormat)
        if result is not None:
            return result
        if not isinstance(fileName, str) or not fileName:  # why: the port reports an empty name before it opens anything
            return self._save_port(fileName, saveFormat, saveOptions)
        if saveFormat is ...:
            saveFormat = None
        elif isinstance(saveFormat, SaveFormat):
            saveFormat = SaveOptions.create_save_options(saveFormat)
        stream = io.BytesIO()
        result = self._save_port(stream, fileName, saveFormat)
        directory = os.path.dirname(fileName)
        if directory:
            os.makedirs(directory, exist_ok=True)
        data = stream.getvalue()
        with File.create(fileName) as file:
            file.write(data, 0, len(data))
        return result

    def _save_port(self, fileName: str | typing.IO[bytes], saveFormat: SaveFormat | SaveOptions | str = ..., saveOptions: SaveOptions = ..., /) -> SaveOutputParameters:
        from aspose.words_foss.model.document.saveinfo import SaveInfo

        if isinstance(fileName, str):
            # Save(string, ...): the public overloads, which check the file name
            stream = None
            file_name = fileName
            if saveFormat is ...:
                save_options = None
            elif isinstance(saveFormat, SaveFormat):
                save_options = SaveOptions.create_save_options(saveFormat)
            else:
                save_options = saveFormat
            if save_options is not None and not save_options.is_multiple_main_parts_allowed:
                argumentutil.check_has_chars(fileName, "fileName")
        else:
            # Save(Stream, ...): the stream overloads
            stream = fileName
            if isinstance(saveFormat, str):
                # Save(Stream, string, SaveOptions): the private overload, unchecked
                file_name = saveFormat
                save_options = saveOptions
            else:
                file_name = None
                if saveFormat is ...:
                    save_options = None
                elif isinstance(saveFormat, SaveFormat):
                    save_options = SaveOptions.create_save_options(saveFormat)
                else:
                    save_options = saveFormat
                if save_options is not None and not save_options.is_multiple_main_parts_allowed and stream is None:
                    raise ArgumentNullException("stream")

        if save_options is None:
            save_options = OoxmlSaveOptions() if file_name is None else SaveOptions.create_save_options(file_name)

        save_info = SaveInfo(self, stream, file_name, save_options)

        # FOSS
        validator = None
        if save_options.is_flow_format:
            from aspose.words_foss.model.validation.documentvalidator import DocumentValidator
            # We call validator here only when saving into flow formats because for
            # fixed page formats the validator has already been called by the layout engine.
            validator = DocumentValidator()
            validator.execute(save_info)
            save_info.shape_to_converted_office_math = validator.shape_to_converted_office_math

        result = None
        if not save_options.is_multiple_main_parts_allowed:
            # "Classic" mode with one main output file.
            if stream is None and (file_name is None or not stringutil.has_chars(file_name)):
                raise ArgumentException("The arguments Stream and fileName cannot be null or empty string.")

            if stream is None:
                directory = os.path.dirname(file_name)
                if stringutil.has_chars(directory) and not os.path.isdir(directory):
                    os.makedirs(directory, exist_ok=True)

                # FOSS
                with File.create(file_name) as file_stream:
                    save_info.Stream = file_stream
                    result = self.save_core(save_info)
            else:
                result = self.save_core(save_info)
        else:
            result = self.save_core(save_info)

        if validator is not None:
            validator.revert()

        return result

    def save_core(self, saveInfo: SaveInfo) -> SaveOutputParameters:
        save_options = saveInfo.SaveOptions

        # FOSS

        progressutils.warn_when_progress_unsupported(saveInfo.save_format, self.warning_callback, save_options.progress_callback)

        self._Document__saved_file_name = saveInfo.file_name

        # WORDSNET-19842 Use UTC time to update properties.
        if save_options.update_last_saved_time_property:
            self.built_in_document_properties.last_saved_time = datetimeutil.to_universal_time(datetimeutil.get_now())

        if save_options.update_last_printed_property:
            self.built_in_document_properties.last_printed = datetimeutil.to_universal_time(datetimeutil.get_now())

        if save_options.update_created_time_property:
            self.built_in_document_properties.created_time = datetimeutil.to_universal_time(datetimeutil.get_now())

        if save_options.set_built_in_theme_if_null:
            # WORDSNET-6886 Use built-in theme if theme is null.
            self.initialize_theme_if_needed()

        if not save_options.is_flow_format and save_options.update_fields:
            self.update_fields_before_save()

        if self._Document__bibliography is not None:
            self._Document__bibliography.save()

        from aspose.words_foss.rw.factories import writerfactory

        # FOSS
        writer = writerfactory.create_writer(save_options.save_format)

        # FOSS
        result = writer.save_to_stream(saveInfo)

        return result

    @property
    def saved_file_name(self) -> str:
        return self._Document__saved_file_name

    def update_styles(self, so: SaveOptions) -> None:
        from aspose.words_foss.model.document.document import Document

        path = so.default_template if stringutil.has_chars(so.default_template) else self.doc_pr.AttachedTemplate

        if not stringutil.has_chars(path):
            warningutil.warn(
                self.warning_callback,
                warningtype.WarningType.DataLoss,
                warningsource.WarningSource.Validator,
                warningstrings.EmptyTemplatePath)
            return

        template = None
        try:
            # Resiliently open template to update styles from.
            with Document.open_document_stream(path, self.resource_loading_callback) as stream:
                detector = FileFormatDetector()
                fi = detector.detect(stream)

                # Log warning when template type is not allowed.
                if not fi.is_document_template:
                    raise InvalidOperationException()

                template = Document(stream, None, False)
        except Exception:
            warningutil.warn(
                self.warning_callback,
                warningtype.WarningType.DataLoss,
                warningsource.WarningSource.Validator,
                warningstrings.FailedTemplateLoad,
                path)

        if template is not None:
            self.styles.update_from_template(template)


from inspect import getattr_static as _static

Document_partial_part_5.copy_styles_from_template = _api.keywords(_static(Document_partial_part_5, 'copy_styles_from_template'), False, [['template'], ['template']])
Document_partial_part_5.save = _api.keywords(_static(Document_partial_part_5, 'save'), False, [['fileName'], ['fileName', 'saveFormat'], ['fileName', 'saveOptions'], ['stream', 'fileName', 'saveOptions'], ['stream', 'saveFormat'], ['stream', 'saveOptions']])
