"""Org.BouncyCastle.Security exceptions that the package's types raise, besides the ones the project uses."""
from __future__ import annotations

from org_bouncycastle.generalsecurityexception import GeneralSecurityException
from org_bouncycastle.keyexception import KeyException


class InvalidKeyException(KeyException):
    pass


class SecurityUtilityException(Exception):
    pass


class SignatureException(GeneralSecurityException):
    pass
