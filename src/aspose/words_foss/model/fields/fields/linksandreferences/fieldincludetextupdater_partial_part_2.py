from __future__ import annotations

import typing
from typing import TYPE_CHECKING, overload

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.xml import xmlutilpal
    from aspose.foundation.xml.xsltransform import XslTransform
    from aspose.words_foss.model.fields.fields.linksandreferences import xpathevaluator
else:
    xmlutilpal = _lazy_import(globals(), 'xmlutilpal', 'aspose.foundation.xml', 'xmlutilpal')
    XslTransform = _lazy_import(globals(), 'XslTransform', 'aspose.foundation.xml.xsltransform', 'XslTransform')
    xpathevaluator = _lazy_import(globals(), 'xpathevaluator', 'aspose.words_foss.model.fields.fields.linksandreferences', 'xpathevaluator')

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction


class FieldIncludeTextUpdater_partial_part_2:
    def evaluate_x_path(self, stream: typing.IO[bytes]) -> FieldUpdateAction:
        from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult import FieldUpdateActionApplyResult

        document = xmlutilpal.load_xml(stream, True)
        result = xpathevaluator.evaluate(
            document,
            self._FieldIncludeTextUpdater__field_code.x_path,
            self._FieldIncludeTextUpdater__field_code.namespace_mappings)
        return FieldUpdateActionApplyResult(self._FieldIncludeTextUpdater__field, result)

    def evaluate_xsl_transformation(self, stream: typing.IO[bytes], sourceFileName: str) -> FieldUpdateAction:
        transform = XslTransform()
        transform.load(self.load_xsl_transformation())
        with transform.transform(stream) as xsl_output:
            return self.update_from_xsl_transformed_document(xsl_output, sourceFileName)

    def get_source_file_name(self) -> str:
        # WORDSNET-11245 if SourceFullName parameter contains fields we should not normalize text in field argument
        argument = self._FieldIncludeTextUpdater__field.field_code_cache.get_argument(
            self._FieldIncludeTextUpdater__field_code.source_full_name_argument_index)
        if argument is None or not argument.contains_child_fields():
            return self._FieldIncludeTextUpdater__field_code.source_full_name
        # Mimic MS Word: escape \, if argument contains nested fields
        return argument.text.strip('"').replace("\\\\", "\\")

    @property
    def has_xsl_transformation(self) -> bool:
        return bool(self._FieldIncludeTextUpdater__field_code.xsl_transformation)

    def load_xsl_transformation(self) -> typing.IO[bytes]:
        from aspose.words_foss.model.fields import fieldutil

        try:
            return fieldutil.open_stream(
                self._FieldIncludeTextUpdater__field_code.xsl_transformation,
                self._FieldIncludeTextUpdater__field.document.resource_loading_callback)
        except Exception:
            return None

    @overload
    @staticmethod
    def update(field: Field, /) -> FieldUpdateAction: ...
    @overload
    @staticmethod
    def update(self) -> FieldUpdateAction: ...
    @staticmethod
    def update(field: Field = ..., /) -> FieldUpdateAction:
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldincludetextupdater import FieldIncludeTextUpdater
        from aspose.words_foss.model.fields import fieldutil

        updater = field if isinstance(field, FieldIncludeTextUpdater) else FieldIncludeTextUpdater(field, field)
        source_file_name = updater.get_source_file_name()
        try:
            stream = fieldutil.open_stream(
                source_file_name,
                updater._FieldIncludeTextUpdater__field.document.resource_loading_callback)
            try:
                if stream is None:
                    return updater.create_not_valid_file_name_error_message(source_file_name)

                if updater.has_x_path_expression:
                    return updater.evaluate_x_path(stream)

                if updater.has_xsl_transformation:
                    return updater.evaluate_xsl_transformation(stream, source_file_name)

                return updater.update_from_source_document(stream, source_file_name)
            finally:
                if stream is not None:
                    stream.close()
        except Exception:
            return updater.create_not_valid_file_name_error_message(source_file_name)

    def update_from_source_document(self, sourceDocStream: typing.IO[bytes], sourceFileName: str) -> FieldUpdateAction:
        source_doc = self.load_source_document(sourceDocStream)
        return self.update_from_document(source_doc, sourceFileName)

    def update_from_xsl_transformed_document(self, stream: typing.IO[bytes], sourceFileName: str) -> FieldUpdateAction:
        document = self.load_xsl_transformed_document(stream)
        return self.update_from_document(document, sourceFileName)