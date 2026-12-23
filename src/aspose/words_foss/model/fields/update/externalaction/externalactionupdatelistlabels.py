from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.fields.update.externalaction.iexternalaction import IExternalAction


class ExternalActionUpdateListLabels(IExternalAction):
    def __init__(self, document: Document) -> None:
        self.__performed: bool = False
        self.__document: Document = document

    @property
    def id(self) -> type:
        return type(self)

    def perform(self) -> None:
        if self.__performed:
            return
        self.__document.update_list_labels()
        self.__performed = True