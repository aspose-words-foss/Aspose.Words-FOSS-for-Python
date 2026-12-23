from __future__ import annotations
import copy
import threading
from contextvars import ContextVar

from dotnet.exceptions import ArgumentException

from dotnet.globalization._static import StaticMeta, StaticProperty
from dotnet.globalization.culturetypes import CultureTypes
from dotnet.globalization.iformatprovider import IFormatProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import CultureNotFoundException
    from dotnet.globalization import _calendars
    from dotnet.globalization import _culturedata
    from dotnet.globalization import _errors
    from dotnet.globalization import datetimeformatinfo
    from dotnet.globalization import numberformatinfo
    from dotnet.globalization.calendar import Calendar
    from dotnet.globalization.compareinfo import CompareInfo
    from dotnet.globalization.textinfo import TextInfo
else:
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    CultureNotFoundException = _lazy_import(globals(), 'CultureNotFoundException', 'dotnet.exceptions', 'CultureNotFoundException')
    _calendars = _lazy_import(globals(), '_calendars', 'dotnet.globalization', '_calendars')
    _culturedata = _lazy_import(globals(), '_culturedata', 'dotnet.globalization', '_culturedata')
    _errors = _lazy_import(globals(), '_errors', 'dotnet.globalization', '_errors')
    datetimeformatinfo = _lazy_import(globals(), 'datetimeformatinfo', 'dotnet.globalization', 'datetimeformatinfo')
    numberformatinfo = _lazy_import(globals(), 'numberformatinfo', 'dotnet.globalization', 'numberformatinfo')
    Calendar = _lazy_import(globals(), 'Calendar', 'dotnet.globalization.calendar', 'Calendar')
    CompareInfo = _lazy_import(globals(), 'CompareInfo', 'dotnet.globalization.compareinfo', 'CompareInfo')
    TextInfo = _lazy_import(globals(), 'TextInfo', 'dotnet.globalization.textinfo', 'TextInfo')

NOT_SUPPORTED = "Culture is not supported."
NOT_PREDEFINED = "Culture name '{0}' is not a predefined culture."
ONE_NOT_SUPPORTED = "Culture name {0} or {1} is not supported."
RESOURCE_NAME = ("The given culture name '{0}' cannot be used to locate a resource file. Resource filenames must "
                 "consist of only letters, numbers, hyphens or underscores.")
LOCALE_NEUTRAL = 0x0000
LOCALE_USER_DEFAULT = 0x0400
LOCALE_SYSTEM_DEFAULT = 0x0800
LOCALE_CUSTOM_DEFAULT = 0x0C00
LOCALE_CUSTOM_UNSPECIFIED = 0x1000
LOCALE_INVARIANT = 0x007F
UNSUPPORTED_LCIDS = (LOCALE_CUSTOM_DEFAULT, LOCALE_SYSTEM_DEFAULT, LOCALE_NEUTRAL, LOCALE_USER_DEFAULT,
                     LOCALE_CUSTOM_UNSPECIFIED)
ENUMERABLE = (CultureTypes.NeutralCultures | CultureTypes.SpecificCultures | CultureTypes.InstalledWin32Cultures
              | CultureTypes.UserCustomCulture | CultureTypes.ReplacementCultures | CultureTypes.WindowsOnlyCultures
              | CultureTypes.FrameworkCultures)

_UNSET = object()
_current = ContextVar("dotnet.globalization.current_culture", default=None)
_current_ui = ContextVar("dotnet.globalization.current_ui_culture", default=None)
_shared = {"default_thread": None, "default_thread_ui": None, "user": None, "invariant": None}
_by_name = {}
_by_lcid = {}
_lock = threading.RLock()


def _user_default():
    with _lock:
        if _shared["user"] is None:
            try:
                culture = CultureInfo(_culturedata.default_name())
            except ArgumentException:
                culture = _invariant()
            culture._is_read_only = True
            _shared["user"] = culture
        return _shared["user"]


def _invariant():
    with _lock:
        if _shared["invariant"] is None:
            culture = CultureInfo._from_data(_culturedata.invariant(), False)
            culture._is_read_only = True
            _shared["invariant"] = culture
        return _shared["invariant"]


def _get_current():
    return _current.get() or _shared["default_thread"] or _user_default()


def _set_current(value):
    if value is None:
        raise ArgumentNullException("value")
    _current.set(value)


def _get_current_ui():
    return _current_ui.get() or _shared["default_thread_ui"] or _user_default()


def _set_current_ui(value):
    if value is None:
        raise ArgumentNullException("value")
    _verify_culture_name(value)
    _current_ui.set(value)


def _get_default_thread():
    return _shared["default_thread"]


def _set_default_thread(value):
    _shared["default_thread"] = value


def _get_default_thread_ui():
    return _shared["default_thread_ui"]


def _set_default_thread_ui(value):
    if value is not None:
        _verify_culture_name(value)
    _shared["default_thread_ui"] = value


def _verify_culture_name(culture):
    if not culture._is_inherited:
        return
    for c in culture.name:
        if not (c.isalnum() or c in "-_"):
            raise ArgumentException(RESOURCE_NAME.format(culture.name))


def _ansi_lower(name):
    return "".join(chr(ord(c) + 32) if "A" <= c <= "Z" else c for c in name)


def _not_found(param, value):
    return CultureNotFoundException(param, value, NOT_SUPPORTED)


class CultureInfo(IFormatProvider, metaclass=StaticMeta):

    current_culture = StaticProperty(_get_current, _set_current)
    current_ui_culture = StaticProperty(_get_current_ui, _set_current_ui)
    invariant_culture = StaticProperty(_invariant)
    installed_ui_culture = StaticProperty(_user_default)
    default_thread_current_culture = StaticProperty(_get_default_thread, _set_default_thread)
    default_thread_current_ui_culture = StaticProperty(_get_default_thread_ui, _set_default_thread_ui)

    def __init__(self, name, useUserOverride=True):
        if isinstance(name, int) and not isinstance(name, bool):
            row = self._lcid_data(name)
        else:
            if name is None:
                raise ArgumentNullException("name")
            row = _culturedata.by_name(name)
            if row is None:
                raise _not_found("name", name)
        self._setup(row, useUserOverride)

    @staticmethod
    def _lcid_data(culture):
        if culture < 0:
            raise _errors.negative("culture", culture)
        if culture in UNSUPPORTED_LCIDS:
            raise _not_found("culture", culture)
        if culture == LOCALE_INVARIANT:
            return _culturedata.invariant()
        row = _culturedata.by_lcid(culture)
        if row is None:
            raise _not_found("culture", culture)
        return row

    @classmethod
    def _from_data(cls, row, use_user_override):
        culture = cls.__new__(cls)
        culture._setup(row, use_user_override)
        return culture

    def _setup(self, row, use_user_override):
        self._row = row
        self._use_user_override = bool(use_user_override) and row["name"] != _culturedata.INVARIANT
        self._is_read_only = False
        self._is_inherited = type(self) is not CultureInfo
        self._num_info = None
        self._date_time_info = None
        self._calendar = None
        self._text_info = None
        self._compare_info = None
        self._parent = None

    @staticmethod
    def get_culture_info(name, altName=_UNSET):
        if isinstance(name, int) and not isinstance(name, bool):
            return CultureInfo._by_lcid(name)
        if name is None:
            raise ArgumentNullException("name")
        if isinstance(altName, bool):
            if altName and not _culturedata.is_predefined(name):
                raise CultureNotFoundException("name", name, NOT_PREDEFINED.format(name))
            return CultureInfo._by_name(name)
        if altName is not _UNSET:
            return CultureInfo._by_names(name, altName)
        return CultureInfo._by_name(name)

    @staticmethod
    def _by_name(name):
        key = _ansi_lower(name)
        with _lock:
            found = _by_name.get(key)
            if found is not None:
                return found
        row = _culturedata.by_name(key)
        if row is None:
            raise _not_found("name", key)
        culture = CultureInfo._from_data(row, False)
        culture._is_read_only = True
        with _lock:
            _by_name.setdefault(_ansi_lower(culture._row["cultureName"]), culture)
        return culture

    @staticmethod
    def _by_lcid(culture):
        if culture <= 0:
            raise ArgumentOutOfRangeException("culture", culture,
                                              f"culture ('{culture}') must be a non-negative and non-zero value.")
        with _lock:
            found = _by_lcid.get(culture)
            if found is not None:
                return found
        try:
            result = CultureInfo(culture, False)
        except ArgumentException:
            raise _not_found("culture", culture) from None
        result._is_read_only = True
        with _lock:
            _by_lcid[culture] = result
        return result

    @staticmethod
    def _by_names(name, alt_name):
        if alt_name is None:
            raise ArgumentNullException("altName")
        name, alt_name = _ansi_lower(name), _ansi_lower(alt_name)
        key = name + "\ufffd" + alt_name
        with _lock:
            found = _by_name.get(key)
            if found is not None:
                return found
        try:
            row = _culturedata.by_name(name)
            if row is None:
                raise _not_found("cultureName", name)
            result = CultureInfo._from_data(row, False)
            alt = CultureInfo.get_culture_info(alt_name)
            result._compare_info = alt.compare_info
            result._text_info = alt.text_info
        except ArgumentException:
            raise CultureNotFoundException("name/altName", ONE_NOT_SUPPORTED.format(name, alt_name)) from None
        result._is_read_only = True
        result._text_info = TextInfo.read_only(result._text_info)
        with _lock:
            _by_name[key] = result
        return result

    @staticmethod
    def create_specific_culture(name):
        try:
            culture = CultureInfo(name)
        except ArgumentException:
            culture = None
            for i, c in enumerate(name):
                if c == "-":
                    culture = CultureInfo(name[:i])
                    break
            if culture is None:
                raise
        if not culture.is_neutral_culture:
            return culture
        return CultureInfo(culture._row["specificCulture"] or "")

    @staticmethod
    def get_cultures(types):
        flags = int(types)
        if flags <= 0 or flags & ~int(ENUMERABLE):
            raise ArgumentOutOfRangeException("types", _errors.RANGE.format("NeutralCultures", "FrameworkCultures"))
        neutrals = bool(flags & CultureTypes.NeutralCultures)
        specifics = bool(flags & CultureTypes.SpecificCultures)
        if not neutrals and not specifics:
            return []
        out = [CultureInfo.invariant_culture] if neutrals else []
        for name in _culturedata.enumerated():
            if name == _culturedata.INVARIANT:
                continue
            culture = CultureInfo.get_culture_info(name)
            if (neutrals and culture.is_neutral_culture) or (specifics and not culture.is_neutral_culture):
                out.append(culture)
        return out

    @staticmethod
    def read_only(ci):
        if ci is None:
            raise ArgumentNullException("ci")
        if ci.is_read_only:
            return ci
        info = copy.copy(ci)
        if not ci.is_neutral_culture:
            if not ci._is_inherited:
                if ci._date_time_info is not None:
                    info._date_time_info = datetimeformatinfo.DateTimeFormatInfo.read_only(ci._date_time_info)
                if ci._num_info is not None:
                    info._num_info = numberformatinfo.NumberFormatInfo.read_only(ci._num_info)
            else:
                info._date_time_info = datetimeformatinfo.DateTimeFormatInfo.read_only(ci.date_time_format)
                info._num_info = numberformatinfo.NumberFormatInfo.read_only(ci.number_format)
        if ci._text_info is not None:
            info._text_info = TextInfo.read_only(ci._text_info)
        if ci._calendar is not None:
            info._calendar = Calendar.read_only(ci._calendar)
        info._is_read_only = True
        return info

    def clone(self):
        ci = copy.copy(self)
        ci._is_read_only = False
        if not self._is_inherited:
            if self._date_time_info is not None:
                ci._date_time_info = self._date_time_info.clone()
            if self._num_info is not None:
                ci._num_info = self._num_info.clone()
        else:
            ci._date_time_info = self.date_time_format.clone()
            ci._num_info = self.number_format.clone()
        if self._text_info is not None:
            ci._text_info = self._text_info.clone()
        if self._date_time_info is not None and self._date_time_info.calendar is self._calendar:
            ci._calendar = ci.date_time_format.calendar
        elif self._calendar is not None:
            ci._calendar = self._calendar.clone()
        return ci

    def _verify_writable(self):
        if self._is_read_only:
            raise _errors.read_only()

    @property
    def is_read_only(self):
        return self._is_read_only

    @property
    def parent(self):
        if self._parent is None:
            name = self._row["parent"]
            culture = None
            if name:
                row = _culturedata.by_name(name)
                culture = CultureInfo._from_data(row, self._use_user_override) if row is not None else None
            self._parent = culture if culture is not None else CultureInfo.invariant_culture
        return self._parent

    @property
    def LCID(self):
        return self._row["lcid"]

    @property
    def keyboard_layout_id(self):
        return self._row["keyboardLayoutId"]

    @property
    def name(self):
        return self._row["name"]

    @property
    def ietf_language_tag(self):
        return self._row["ietfLanguageTag"]

    @property
    def display_name(self):
        return self._row["displayName"]

    @property
    def native_name(self):
        return self._row["nativeName"]

    @property
    def english_name(self):
        return self._row["englishName"]

    @property
    def two_letter_iso_language_name(self):
        return self._row["twoLetterISOLanguageName"]

    @property
    def three_letter_iso_language_name(self):
        return self._row["threeLetterISOLanguageName"]

    @property
    def three_letter_windows_language_name(self):
        return self._row["threeLetterWindowsLanguageName"]

    @property
    def compare_info(self):
        if self._compare_info is None:
            if self._use_user_override:
                self._compare_info = CultureInfo.get_culture_info(self._row["cultureName"]).compare_info
            else:
                self._compare_info = CompareInfo(self._row["compareInfo"])
        return self._compare_info

    @property
    def text_info(self):
        if self._text_info is None:
            self._text_info = TextInfo(self._row["textInfo"], self._row["cultureName"], self._is_read_only)
        return self._text_info

    @property
    def is_neutral_culture(self):
        return self._row["isNeutralCulture"]

    @property
    def culture_types(self):
        return CultureTypes(self._row["cultureTypes"])

    @property
    def number_format(self):
        if self._num_info is None:
            self._num_info = numberformatinfo.NumberFormatInfo._from_data(self._row["numberFormat"], self._is_read_only)
        return self._num_info

    @number_format.setter
    def number_format(self, value):
        if value is None:
            raise ArgumentNullException("value")
        self._verify_writable()
        self._num_info = value

    @property
    def date_time_format(self):
        if self._date_time_info is None:
            self._date_time_info = datetimeformatinfo.DateTimeFormatInfo._create(self._row, self.calendar,
                                                                                 self._is_read_only)
        return self._date_time_info

    @date_time_format.setter
    def date_time_format(self, value):
        if value is None:
            raise ArgumentNullException("value")
        self._verify_writable()
        self._date_time_info = value

    @property
    def calendar(self):
        if self._calendar is None:
            calendar = _calendars.create(self._row["calendar"])
            calendar._is_read_only = self._is_read_only
            self._calendar = calendar
        return self._calendar

    @property
    def optional_calendars(self):
        return [_calendars.create(c["id"]) for c in self._row["optionalCalendars"]]

    @property
    def use_user_override(self):
        return self._use_user_override

    def get_format(self, formatType):
        if formatType is numberformatinfo.NumberFormatInfo:
            return self.number_format
        if formatType is datetimeformatinfo.DateTimeFormatInfo:
            return self.date_time_format
        return None

    def equals(self, value):
        if self is value:
            return True
        return isinstance(value, CultureInfo) and self.name == value.name and self.compare_info == value.compare_info

    def get_hash_code(self):
        return hash(self.name) + hash(self.compare_info)

    def to_string(self):
        return self._row["cultureName"]

    def __eq__(self, other):
        return self.equals(other)

    def __hash__(self):
        return self.get_hash_code()

    def __str__(self):
        return self.to_string()

    def __repr__(self):
        return f"CultureInfo({self.name!r})"
