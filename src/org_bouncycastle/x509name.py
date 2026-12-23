"""Org.BouncyCastle.Asn1.X509.X509Name — a distinguished name (DN) in encoding order."""
from __future__ import annotations

from org_bouncycastle import _util
from org_bouncycastle.asn1encodable import Asn1Encodable
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from org_bouncycastle.derobjectidentifier import DerObjectIdentifier
else:
    DerObjectIdentifier = _lazy_import(globals(), 'DerObjectIdentifier', 'org_bouncycastle.derobjectidentifier', 'DerObjectIdentifier')


def _oid(value: str) -> DerObjectIdentifier:
    return DerObjectIdentifier(value)


class X509Name(Asn1Encodable):
    C = _oid("2.5.4.6")
    O = _oid("2.5.4.10")
    OU = _oid("2.5.4.11")
    T = _oid("2.5.4.12")
    CN = _oid("2.5.4.3")
    Street = _oid("2.5.4.9")
    SerialNumber = _oid("2.5.4.5")
    L = _oid("2.5.4.7")
    ST = _oid("2.5.4.8")
    Surname = _oid("2.5.4.4")
    GivenName = _oid("2.5.4.42")
    Initials = _oid("2.5.4.43")
    Generation = _oid("2.5.4.44")
    UniqueIdentifier = _oid("2.5.4.45")
    BusinessCategory = _oid("2.5.4.15")
    PostalCode = _oid("2.5.4.17")
    DnQualifier = _oid("2.5.4.46")
    Pseudonym = _oid("2.5.4.65")
    DateOfBirth = _oid("1.3.6.1.5.5.7.9.1")
    PlaceOfBirth = _oid("1.3.6.1.5.5.7.9.2")
    Gender = _oid("1.3.6.1.5.5.7.9.3")
    CountryOfCitizenship = _oid("1.3.6.1.5.5.7.9.4")
    CountryOfResidence = _oid("1.3.6.1.5.5.7.9.5")
    NameAtBirth = _oid("1.3.36.8.3.14")
    PostalAddress = _oid("2.5.4.16")
    DmdName = _oid("2.5.4.54")
    TelephoneNumber = _oid("2.5.4.20")
    Name = _oid("2.5.4.41")
    EmailAddress = _oid("1.2.840.113549.1.9.1")
    UnstructuredName = _oid("1.2.840.113549.1.9.2")
    UnstructuredAddress = _oid("1.2.840.113549.1.9.8")
    E = EmailAddress
    DC = _oid("0.9.2342.19200300.100.1.25")
    UID = _oid("0.9.2342.19200300.100.1.1")

    def __init__(self, seq=None) -> None:
        """X509Name(Asn1Sequence seq)."""
        from org_bouncycastle import asn1types as t
        from org_bouncycastle.asn1sequence import Asn1Sequence

        self._ordering: list = []
        self._values: list = []
        self._added: list = []
        self._seq = seq
        if seq is None:
            return
        for rdn in Asn1Sequence.get_instance(seq):
            rdn_set = t.Asn1Set.get_instance(rdn.to_asn1_object())
            for i in range(rdn_set.count):
                pair = Asn1Sequence.get_instance(rdn_set[i].to_asn1_object())
                if pair.count != 2:
                    raise ValueError("badly sized pair")
                self._ordering.append(DerObjectIdentifier.get_instance(pair[0].to_asn1_object()))
                value = pair[1].to_asn1_object()
                if isinstance(value, t.DerStringBase) and not isinstance(value, t.DerUniversalString):
                    text = value.get_string()
                    if text.startswith("#"):
                        text = "\\" + text
                    self._values.append(text)
                else:
                    self._values.append("#" + bytes(value.get_encoded()).hex())
                self._added.append(i != 0)

    @staticmethod
    def get_instance(obj) -> "X509Name":
        if obj is None or isinstance(obj, X509Name):
            return obj
        from org_bouncycastle.asn1sequence import Asn1Sequence
        return X509Name(Asn1Sequence.get_instance(obj))

    def to_asn1_object(self):
        from org_bouncycastle import asn1types as t
        from org_bouncycastle.dersequence import DerSequence
        if self._seq is not None:
            return self._seq.to_asn1_object()
        rdns, current = [], []
        for oid, value, added in zip(self._ordering, self._values, self._added):
            if not added and current:
                rdns.append(t.DerSet(current))
                current = []
            current.append(DerSequence(oid, t.DerUtf8String(value)))
        if current:
            rdns.append(t.DerSet(current))
        return DerSequence(rdns)

    def get_oid_list(self) -> list:
        return list(self._ordering)

    def get_value_list(self, oid: DerObjectIdentifier | None = None) -> list:
        """GetValueList() and GetValueList(DerObjectIdentifier oid)."""
        out = []
        for ordering, value in zip(self._ordering, self._values):
            if oid is None or oid.equals(ordering):
                if value.startswith("\\#"):
                    value = value[1:]
                out.append(value)
        return out

    def to_string(self, reverse: bool = False, oid_symbols: dict | None = None) -> str:
        symbols = X509Name.DefaultSymbols if oid_symbols is None else oid_symbols
        components = []
        buf = None
        for i in range(len(self._ordering)):
            if self._added[i]:
                buf.append("+")
                buf.append(self._append_value(symbols, self._ordering[i], self._values[i]))
            else:
                buf = [self._append_value(symbols, self._ordering[i], self._values[i])]
                components.append(buf)
        if reverse:
            components.reverse()
        return ",".join("".join(part) for part in components)

    @staticmethod
    def _append_value(symbols: dict, oid: DerObjectIdentifier, value: str) -> str:
        symbol = symbols.get(oid.id) if symbols is X509Name.DefaultSymbols else None
        if symbol is None and symbols is not X509Name.DefaultSymbols:
            symbol = symbols.get(oid) or symbols.get(oid.id)
        out = (symbol if symbol is not None else oid.id) + "="
        start = 2 if value.startswith("\\#") else 0
        escaped = value[:start] + "".join("\\" + ch if ch in ',"\\+=<>;' else ch
                                          for ch in value[start:])
        return out + escaped

    def __str__(self) -> str:
        return self.to_string()

    def equivalent(self, other: "X509Name", in_order: bool = False) -> bool:
        if other is None or len(other._ordering) != len(self._ordering):
            return False
        pairs = list(zip((o.id for o in self._ordering), (v.lower().strip() for v in self._values)))
        others = list(zip((o.id for o in other._ordering), (v.lower().strip() for v in other._values)))
        return pairs == others if in_order else sorted(pairs) == sorted(others)


X509Name.DefaultSymbols = {
    X509Name.C.id: "C", X509Name.O.id: "O", X509Name.T.id: "T", X509Name.OU.id: "OU",
    X509Name.CN.id: "CN", X509Name.L.id: "L", X509Name.ST.id: "ST",
    X509Name.SerialNumber.id: "SERIALNUMBER", X509Name.EmailAddress.id: "E",
    X509Name.DC.id: "DC", X509Name.UID.id: "UID", X509Name.Street.id: "STREET",
    X509Name.Surname.id: "SURNAME", X509Name.GivenName.id: "GIVENNAME",
    X509Name.Initials.id: "INITIALS", X509Name.Generation.id: "GENERATION",
    X509Name.UnstructuredAddress.id: "unstructuredAddress",
    X509Name.UnstructuredName.id: "unstructuredName",
    X509Name.UniqueIdentifier.id: "UniqueIdentifier", X509Name.DnQualifier.id: "DN",
    X509Name.Pseudonym.id: "Pseudonym", X509Name.PostalAddress.id: "PostalAddress",
    X509Name.NameAtBirth.id: "NameAtBirth",
    X509Name.CountryOfCitizenship.id: "CountryOfCitizenship",
    X509Name.CountryOfResidence.id: "CountryOfResidence", X509Name.Gender.id: "Gender",
    X509Name.PlaceOfBirth.id: "PlaceOfBirth", X509Name.DateOfBirth.id: "DateOfBirth",
    X509Name.PostalCode.id: "PostalCode", X509Name.BusinessCategory.id: "BusinessCategory",
    X509Name.TelephoneNumber.id: "TelephoneNumber",
}
X509Name.default_symbols = X509Name.DefaultSymbols
_util.alias_fields(
    X509Name, "C", "O", "OU", "T", "CN", "Street", "SerialNumber", "L", "ST", "Surname",
    "GivenName", "Initials", "Generation", "UniqueIdentifier", "BusinessCategory", "PostalCode",
    "DnQualifier", "Pseudonym", "DateOfBirth", "PlaceOfBirth", "Gender", "CountryOfCitizenship",
    "CountryOfResidence", "NameAtBirth", "PostalAddress", "DmdName", "TelephoneNumber", "Name",
    "EmailAddress", "UnstructuredName", "UnstructuredAddress", "E", "DC", "UID")
