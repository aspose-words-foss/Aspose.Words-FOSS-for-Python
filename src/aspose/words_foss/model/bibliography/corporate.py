from aspose.words_foss.model.bibliography.contributor import Contributor


class Corporate(Contributor):
    def __init__(self, name: str) -> None:
        super().__init__()
        self.__name = name

    def clone(self) -> Contributor:
        return Corporate(self.name)

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        self.__name = value