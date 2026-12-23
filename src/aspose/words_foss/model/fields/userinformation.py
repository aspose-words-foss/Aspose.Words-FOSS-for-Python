from __future__ import annotations
from aspose.words_foss import _public_api as _api  # integrate_port public_api


class UserInformation:
    def __init__(self) -> None:
        self.__name = None
        self.__initials = None
        self.__address = None

    @classmethod
    def _static_init(cls) -> None:
        UserInformation.__default_user = UserInformation()

    @property
    def address(self) -> str:
        return self.__address

    @address.setter
    def address(self, value: str) -> None:
        self.__address = value

    @staticmethod
    def default_user() -> UserInformation:
        return UserInformation.__default_user

    @property
    def initials(self) -> str:
        return self.__initials

    @initials.setter
    def initials(self, value: str) -> None:
        self.__initials = value

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        self.__name = value

    default_user = _api.static_property(default_user)


UserInformation._static_init()
