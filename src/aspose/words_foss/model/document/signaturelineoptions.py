class SignatureLineOptions:
    def __init__(self) -> None:
        self.__signer: str = ''
        self.__signer_title: str = ''
        self.__email: str = ''
        self.__default_instructions: bool = True
        self.__instructions: str = ''
        self.__allow_comments: bool = False
        self.__show_date: bool = True

    @property
    def allow_comments(self) -> bool:
        return self.__allow_comments

    @allow_comments.setter
    def allow_comments(self, value: bool) -> None:
        self.__allow_comments = value

    @property
    def default_instructions(self) -> bool:
        return self.__default_instructions

    @default_instructions.setter
    def default_instructions(self, value: bool) -> None:
        self.__default_instructions = value
        if value:
            self.__instructions = ''

    @property
    def email(self) -> str:
        return self.__email

    @email.setter
    def email(self, value: str) -> None:
        self.__email = value

    @property
    def instructions(self) -> str:
        return self.__instructions

    @instructions.setter
    def instructions(self, value: str) -> None:
        self.__instructions = value

    @property
    def show_date(self) -> bool:
        return self.__show_date

    @show_date.setter
    def show_date(self, value: bool) -> None:
        self.__show_date = value

    @property
    def signer(self) -> str:
        return self.__signer

    @signer.setter
    def signer(self, value: str) -> None:
        self.__signer = value

    @property
    def signer_title(self) -> str:
        return self.__signer_title

    @signer_title.setter
    def signer_title(self, value: str) -> None:
        self.__signer_title = value