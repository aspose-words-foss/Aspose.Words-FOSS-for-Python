class InternableComplexAttr:
    def __init__(self) -> None:
        self.__pr: "AttrCollection" = None

    def attach(self, pr: "AttrCollection") -> None:
        from aspose.words_foss.model.formatting.attrcollection import AttrCollection  # noqa: F401

        self.__pr = pr

    def detach(self) -> None:
        self.__pr = None

    @property
    def is_attached(self) -> bool:
        return self.__pr is not None

    def notify_changing(self) -> None:
        if self.__pr is not None:
            self.__pr.before_change()
            self.detach()