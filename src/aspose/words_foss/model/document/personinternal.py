from __future__ import annotations

import copy

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document.contactidentityprovider import ContactIdentityProvider
else:
    ContactIdentityProvider = _lazy_import(globals(), 'ContactIdentityProvider', 'aspose.words_foss.model.document.contactidentityprovider', 'ContactIdentityProvider')


class PersonInternal:
    def __init__(self) -> None:
        self.__author: str = None
        self.__identity_provider: ContactIdentityProvider = ContactIdentityProvider.None_
        self.__user_id: str = None

    @property
    def author(self) -> str:
        return self.__author

    @author.setter
    def author(self, value: str) -> None:
        self.__author = value

    def clone(self) -> PersonInternal:
        return copy.copy(self)

    @property
    def identity_provider(self) -> ContactIdentityProvider:
        return self.__identity_provider

    @identity_provider.setter
    def identity_provider(self, value: ContactIdentityProvider) -> None:
        self.__identity_provider = value

    @property
    def user_id(self) -> str:
        return self.__user_id

    @user_id.setter
    def user_id(self, value: str) -> None:
        self.__user_id = value