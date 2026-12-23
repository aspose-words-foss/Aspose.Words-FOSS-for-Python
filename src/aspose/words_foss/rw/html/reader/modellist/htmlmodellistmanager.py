from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.reader.modellist.htmlmodellist import HtmlModelList
else:
    HtmlModelList = _lazy_import(globals(), 'HtmlModelList', 'aspose.words_foss.rw.html.reader.modellist.htmlmodellist', 'HtmlModelList')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.document import Document
    from aspose.words_foss.model.lists.listtemplate import ListTemplate
    from aspose.words_foss.rw.html.reader.htmllistitembase import HtmlListItemBase


class HtmlModelListManager:
    def __init__(self, document: Document) -> None:

        self.__document: Document = document
        self.__model_lists: dict[int, list[HtmlModelList]] = {}

    def add_list_item(self, listTemplate: ListTemplate, listItem: HtmlListItemBase) -> HtmlModelList:
        model_list = self.get_list(listTemplate, listItem)
        listItem.add_to_list(model_list)

        return model_list

    def delete_all_lists(self) -> None:
        self.__model_lists.clear()

    def get_list(self, listTemplate: ListTemplate, listItem: HtmlListItemBase) -> HtmlModelList:
        nested_level = listItem.list_level_id.list_nested_level
        model_lists = self.__model_lists.get(nested_level)
        if model_lists is None:
            model_lists = []
            self.__model_lists[nested_level] = model_lists

        # Currently we aren't concerned about preserving list structure, when importing lists.
        # But using latest created list first should provide better result, so using reverse enumeration here.
        for i in range(len(model_lists) - 1, -1, -1):
            model_list = model_lists[i]
            if (listItem.list_level_id.list_level_number >= model_list.started_at_list_level_number
                    and listItem.can_add_to_list(model_list)):
                # WORDSNET-27415 - Raise priority of the last used list.
                model_lists.remove(model_list)
                model_lists.append(model_list)

                return model_list

        new_list = self.__document.lists.add(listTemplate)
        new_model_list = HtmlModelList(new_list, listItem.list_level_id.list_level_number)
        model_lists.append(new_model_list)

        return new_model_list