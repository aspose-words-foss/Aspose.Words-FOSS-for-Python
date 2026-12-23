"""PublicKeyFactory and PrivateKeyFactory: cryptography keys -> BouncyCastle parameters."""
from __future__ import annotations

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import dsa, ec, rsa

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from org_bouncycastle import _ec
else:
    _ec = _lazy_import(globals(), '_ec', 'org_bouncycastle', '_ec')


def _big(value: int):
    from org_bouncycastle.biginteger import BigInteger
    return BigInteger(value)


def domain_by_oid(oid: str):
    from org_bouncycastle.ecdomainparameters import ECDomainParameters
    for name, spec in _ec.NAMED_CURVES.items():
        if spec["oid"] == oid:
            return ECDomainParameters.from_name(name)
    raise NotImplementedError("EC curve with OID " + oid + " is not supported by this package")


def _dsa_parameters(numbers):
    from org_bouncycastle.dsaparameters import DsaParameters
    return DsaParameters(_big(numbers.p), _big(numbers.q), _big(numbers.g))


def from_public_key(key):
    from org_bouncycastle.dsapublickeyparameters import DsaPublicKeyParameters
    from org_bouncycastle.ecdomainparameters import ECDomainParameters
    from org_bouncycastle.ecpublickeyparameters import ECPublicKeyParameters
    from org_bouncycastle.rsakeyparameters import RsaKeyParameters
    if isinstance(key, rsa.RSAPublicKey):
        numbers = key.public_numbers()
        return RsaKeyParameters(False, _big(numbers.n), _big(numbers.e))
    if isinstance(key, dsa.DSAPublicKey):
        numbers = key.public_numbers()
        return DsaPublicKeyParameters(_big(numbers.y), _dsa_parameters(numbers.parameter_numbers))
    if isinstance(key, ec.EllipticCurvePublicKey):
        domain = ECDomainParameters.from_name(key.curve.name)
        numbers = key.public_numbers()
        return ECPublicKeyParameters("EC", domain.curve.create_point(numbers.x, numbers.y), domain)
    raise NotImplementedError("algorithm identifier in public key not recognised: " + type(key).__name__)


def from_private_key(key):
    from org_bouncycastle.dsaprivatekeyparameters import DsaPrivateKeyParameters
    from org_bouncycastle.ecdomainparameters import ECDomainParameters
    from org_bouncycastle.ecprivatekeyparameters import ECPrivateKeyParameters
    from org_bouncycastle.rsaprivatecrtkeyparameters import RsaPrivateCrtKeyParameters
    if isinstance(key, rsa.RSAPrivateKey):
        n = key.private_numbers()
        return RsaPrivateCrtKeyParameters(_big(n.public_numbers.n), _big(n.public_numbers.e), _big(n.d),
                                          _big(n.p), _big(n.q), _big(n.dmp1), _big(n.dmq1), _big(n.iqmp))
    if isinstance(key, dsa.DSAPrivateKey):
        n = key.private_numbers()
        return DsaPrivateKeyParameters(_big(n.x), _dsa_parameters(n.public_numbers.parameter_numbers))
    if isinstance(key, ec.EllipticCurvePrivateKey):
        return ECPrivateKeyParameters("EC", _big(key.private_numbers().private_value),
                                      ECDomainParameters.from_name(key.curve.name))
    raise NotImplementedError("algorithm identifier in private key not recognised: " + type(key).__name__)


def from_subject_public_key_info(der: bytes):
    return from_public_key(serialization.load_der_public_key(bytes(der)))


def from_private_key_info(der: bytes):
    return from_private_key(serialization.load_der_private_key(bytes(der), password=None))
