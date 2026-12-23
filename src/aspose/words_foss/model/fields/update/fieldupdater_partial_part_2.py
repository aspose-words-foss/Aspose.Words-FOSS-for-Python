from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.fieldoptions import FieldOptions
    from aspose.words_foss.model.fields.update.fieldupdater import FieldUpdater
    from aspose.words_foss.model.fields.update.fieldupdatecontext import FieldUpdateContext
    from aspose.words_foss.model.fields.update.fieldupdateresults import FieldUpdateResults


class FieldUpdater_partial_part_2:

    @staticmethod
    def end_update_field(context: 'FieldUpdateContext', updater: 'FieldUpdater') -> None:
        from aspose.words_foss.model.fields.update.fieldupdater import FieldUpdater
        from aspose.words_foss.model.fields.update.fieldupdatecontextcontainer import FieldUpdateContextContainer

        # Notify the context.
        context.notify_update_performed()

        FieldUpdater.perform_cleanup(context, updater)

        # If the context is topmost, then everything is done at this point and we can safely remove all of
        # the references to the context and its children, so GC could eat them.
        if not context.has_parent_context:
            FieldUpdater.release_context_references(context)
            FieldUpdateContextContainer.remove_child(context)

    def ensure_field_update_progress_context(self) -> None:
        from aspose.words_foss.model.fields.fieldupdateprogresscontext import FieldUpdateProgressContext

        if self.document.field_update_progress_context is None:
            self.document.field_update_progress_context = FieldUpdateProgressContext(
                self.document.field_options.field_updating_progress_callback,
                self)

    @staticmethod
    def get_field_update_culture_name(options: 'FieldOptions', field: 'Field') -> str:
        from aspose.words_foss.model.fields.fieldupdateculturesource import FieldUpdateCultureSource
        from aspose.words_foss.model.text.runpr import RunPr
        from aspose.foundation.base import localeconverter

        if options.field_update_culture_source == FieldUpdateCultureSource.CurrentThread:
            return None

        # It looks like MS Word uses field's language for explicit date formatting only, except of date/time fields.
        # WORDSNET-6333 Use field's language for cardinal and ordinal number formatting
        if FieldUpdater_partial_part_2.ignore_field_locale(field):
            return None

        # WORDSNET-4241 Use the culture specified in the first character of the field code.
        language_id = field.locale_id
        if language_id == RunPr.ProcessOrUserDefaultLanguageId:
            return None

        # RK I convert LCID to culture name here at this level because such conversion is not easily available
        # in Java at the framework level.
        return localeconverter.locale_to_docx_tag(language_id)

    @staticmethod
    def ignore_field_locale(field: 'Field') -> bool:
        from aspose.words_foss.model.fields.format.generalformat import GeneralFormat
        from aspose.words_foss.model.fields import fieldutil

        if field.field_code_cache.has_switch("\\@"):
            return False

        if fieldutil.always_considers_locale(field.type_):
            return False

        numeric_format = field.format.general_formats.get_numeric_format()
        if numeric_format in (GeneralFormat.CardText, GeneralFormat.OrdText,
                              GeneralFormat.Ordinal, GeneralFormat.DollarText):
            return False
        return True

    @staticmethod
    def insert_field_result_fields_if_needed(sourceContext: 'FieldUpdateContext') -> bool:
        from aspose.words_foss.model.fields import fieldutil
        from aspose.words_foss.model.fields.update.fieldupdater import FieldUpdater

        if not fieldutil.requires_update_fields_in_result(sourceContext.field.type_):
            return False

        helper = FieldUpdater.InsertFieldResultFieldHelper(sourceContext)
        helper.extract(sourceContext.field.get_field_result_range())
        return True

    def need_request_update_field_by_layout(self, context: 'FieldUpdateContext') -> bool:
        from aspose.words_foss.model.fields import fieldutil

        # No display context - can not request an update through layout.
        if self.display_context is None:
            return False

        # If the update session is initiated by layout, then the topmost fields are updated by layout from the beginning,
        # so do not request their update through layout one more time.
        return (not self.is_update_initiated_by_layout
                or context.has_parent_context
                or context.is_in_field_result
                or fieldutil.requires_update_fields_in_result(context.field.type_))

    def need_skip_field_update(self, context: 'FieldUpdateContext') -> bool:
        return self.need_skip_field_update_in_header_footer(context) or self.need_skip_field_update_before_save(context)

    def need_skip_field_update_before_save(self, context: 'FieldUpdateContext') -> bool:
        from aspose.words_foss.model.fields.update import fieldsautoupdateutils

        if not self._FieldUpdater__is_update_before_save:
            return False

        return not fieldsautoupdateutils.is_field_updated_before_save(context)

    def need_skip_field_update_in_header_footer(self, context: 'FieldUpdateContext') -> bool:
        from aspose.words_foss.model.fields import fieldutil
        from aspose.words_foss.model.fields.update.fieldupdater import FieldUpdater

        # Some fields located in header/footer can not be updated if the update was not initiated by layout.
        # Skip them here.
        if (context.field.is_in_header_footer
                and not self.is_update_initiated_by_layout
                and not fieldutil.is_updated_without_layout_in_header_footer(context.field.type_)):
            return True

        # WORDSNET-5457 Do not update fields that MS Word does not update.
        return (self.is_update_initiated_by_layout
                and not FieldUpdater.is_updated_with_layout_in_header_footer(context))

    def notify_field_replaced(self, field: 'Field', isFieldResultRemoved: bool) -> None:
        from aspose.words_foss.model.fields.fieldarea import FieldArea

        # Notify the context.
        context = field.update_context
        context.notify_field_area_changed(FieldArea.Code)

        if isFieldResultRemoved:
            self.process_field_result_change(context, True)

        # If the field could not be replaced safely (see FieldUpdateContext.IsSafeReplacingPossible for details),
        # then its replacing invalidates its parent field's code (if any).
        if context.has_parent_context and not context.is_safe_replacing_possible:
            context.parent_context.field.invalidate_field_code_cache()

    def process_field_result_change(self, context: 'FieldUpdateContext', notifyFieldResultChanged: bool) -> None:
        from aspose.words_foss.model.fields.fieldarea import FieldArea
        from aspose.words_foss.model.fields import fieldutil

        self.reflow_layout_or_defer(context.field)

        # Notify the context.
        if notifyFieldResultChanged:
            context.notify_field_area_changed(FieldArea.Result)

        if context.has_parent_context:
            # If the field is nested to another field's code, then its result affects string representation of
            # the corresponding field argument. Invalidate it, it to be re-read on the next demand if any.
            if not fieldutil.is_field_result_invisible(context.field):
                context.parent_argument.invalidate_text()

            context.parent_context.notify_child_field_updated(context)

    def reflow_layout_or_defer(self, field: 'Field') -> None:
        # FOSS
        pass

    @staticmethod
    def update_field_core(context: 'FieldUpdateContext') -> 'FieldUpdateResults':
        from aspose.words_foss.model.fields.update.fieldupdater import FieldUpdater
        from aspose.words_foss.model.fields.update.fieldupdateresults import FieldUpdateResults

        updater = context.updater
        if updater.document.field_update_progress_context is not None:
            updater.document.field_update_progress_context.notify_internal()

        if context.field.is_removed:
            context.notify_update_progress_current_field_is_updated()

            return FieldUpdateResults.None_

        if not updater.need_skip_field_update(context):
            context.field.store_old_result_nodes_if_needed()

            FieldUpdater.raise_field_updating_event(context.field, updater)

            if updater.listeners.notify_update(context) or FieldUpdater_partial_part_2.update_field_culture_aware(context.field):
                updater.process_field_result_change(context, True)

            FieldUpdater.raise_field_updated_event(context.field, updater)

            context.field.remove_stored_old_result_nodes()

        context.notify_update_progress_current_field_is_updated()

        # If the field requires fields in its result to be updated, update them regardless of whether
        # the field itself was updated or not.
        if FieldUpdater_partial_part_2.insert_field_result_fields_if_needed(context):
            updater.process_field_result_change(context, context.field.is_in_header_footer)

        FieldUpdater_partial_part_2.end_update_field(context, updater)

        return context.update_results

    @staticmethod
    def update_field_culture_aware(field: 'Field') -> bool:
        from aspose.foundation.common import systempal
        from aspose.words_foss.model.fields.update.fieldupdater import FieldUpdater

        options = field.fetch_document().field_options

        field_update_culture_name = FieldUpdater_partial_part_2.get_field_update_culture_name(options, field)
        if field_update_culture_name is None:
            return FieldUpdater.update_field_using_current_culture(field)

        culture = None
        if options.field_update_culture_provider is not None:
            culture = options.field_update_culture_provider.get_culture(field_update_culture_name, field)

        if culture is None:
            culture = systempal.get_culture(field_update_culture_name)

        current_culture = systempal.get_current_culture()
        try:
            systempal.set_culture(culture)
            return FieldUpdater.update_field_using_current_culture(field)
        finally:
            systempal.set_culture(current_culture)