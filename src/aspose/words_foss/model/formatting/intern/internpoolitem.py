class InternPoolItem:
    def __init__(self, internManager: "InternManager") -> None:
        self.Pr: "AttrCollection" = None
        self.RefCount: int = 0
        self.Id: int = 0
        self.__intern_manager: "InternManager" = internManager

    @property
    def intern_manager(self) -> "InternManager":
        return self.__intern_manager