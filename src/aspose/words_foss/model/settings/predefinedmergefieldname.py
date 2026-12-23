# generated from process group predefinedmergefieldname
from __future__ import annotations
from enum import IntEnum

class PredefinedMergeFieldName(IntEnum):

    Invalid = -1
    UniqueIdentifier = 0
    CourtesyTitle = 1
    FirstName = 2
    MiddleName = 3
    LastName = 4
    Suffix = 5
    Nickname = 6
    JobTitle = 7
    Company = 8
    Address1 = 9
    Address2 = 10
    City = 11
    State = 12
    PostalCode = 13
    CountryOrRegion = 14
    BusinessPhone = 15
    BusinessFax = 16
    HomePhone = 17
    HomeFax = 18
    EmailAddress = 19
    WebPage = 20
    SpouseCourtesyTitle = 21
    SpouseFirstName = 22
    SpouseMiddleName = 23
    SpouseLastName = 24
    SpouseNickname = 25
    PhoneticGuideForFirstName = 26
    PhoneticGuideForLastName = 27
    Address3 = 28
    Department = 29

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
