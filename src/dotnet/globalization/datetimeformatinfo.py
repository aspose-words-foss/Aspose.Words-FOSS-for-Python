from __future__ import annotations
import copy


from dotnet.globalization._static import StaticMeta, StaticProperty
from dotnet.globalization.iformatprovider import IFormatProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.globalization import _chars
    from dotnet.globalization import _culturedata
    from dotnet.globalization import _datewords
    from dotnet.globalization import _errors
    from dotnet.globalization import _hebrewnumber
    from dotnet.globalization import cultureinfo
    from dotnet.globalization import gregoriancalendar
    from dotnet.globalization import japanesecalendar
    from dotnet.globalization import taiwancalendar
    from dotnet.globalization._dtstring import TokenType
    from dotnet.globalization.calendar import Calendar
    from dotnet.globalization.calendarweekrule import CalendarWeekRule
    from dotnet.globalization.dayofweek import DayOfWeek
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    _chars = _lazy_import(globals(), '_chars', 'dotnet.globalization', '_chars')
    _culturedata = _lazy_import(globals(), '_culturedata', 'dotnet.globalization', '_culturedata')
    _datewords = _lazy_import(globals(), '_datewords', 'dotnet.globalization', '_datewords')
    _errors = _lazy_import(globals(), '_errors', 'dotnet.globalization', '_errors')
    _hebrewnumber = _lazy_import(globals(), '_hebrewnumber', 'dotnet.globalization', '_hebrewnumber')
    cultureinfo = _lazy_import(globals(), 'cultureinfo', 'dotnet.globalization', 'cultureinfo')
    gregoriancalendar = _lazy_import(globals(), 'gregoriancalendar', 'dotnet.globalization', 'gregoriancalendar')
    japanesecalendar = _lazy_import(globals(), 'japanesecalendar', 'dotnet.globalization', 'japanesecalendar')
    taiwancalendar = _lazy_import(globals(), 'taiwancalendar', 'dotnet.globalization', 'taiwancalendar')
    TokenType = _lazy_import(globals(), 'TokenType', 'dotnet.globalization._dtstring', 'TokenType')
    Calendar = _lazy_import(globals(), 'Calendar', 'dotnet.globalization.calendar', 'Calendar')
    CalendarWeekRule = _lazy_import(globals(), 'CalendarWeekRule', 'dotnet.globalization.calendarweekrule', 'CalendarWeekRule')
    DayOfWeek = _lazy_import(globals(), 'DayOfWeek', 'dotnet.globalization.dayofweek', 'DayOfWeek')

RFC1123 = "ddd, dd MMM yyyy HH':'mm':'ss 'GMT'"
SORTABLE = "yyyy'-'MM'-'dd'T'HH':'mm':'ss"
UNIVERSAL_SORTABLE = "yyyy'-'MM'-'dd HH':'mm':'ss'Z'"
ROUNDTRIP = "yyyy'-'MM'-'dd'T'HH':'mm':'ss.fffffffK"
ALL_STANDARD_FORMATS = "dDfFgGmMoOrRstTuUyY"
INVALID_CALENDAR = "Not a valid calendar for the given culture."
ARRAY_LENGTH = "Length of the array must be {0}."
NULL_IN_ARRAY = "Found a null value within an array."
EMPTY_ARRAY = "Array must not be of length zero."
BAD_FORMAT = "Format specifier '{0}' was invalid."
INVALID_STYLES = "An undefined DateTimeStyles value is being used."
CONFLICTING_STYLES = "The DateTimeStyles values AssumeLocal and AssumeUniversal cannot be used together."
CONFLICTING_ROUNDTRIP = ("The DateTimeStyles value RoundtripKind cannot be used with the values AssumeLocal, "
                         "AssumeUniversal or AdjustToUniversal.")
VALID_STYLES = 0xFF
ASSUME_LOCAL_UNIVERSAL = 0x60
ROUNDTRIP_KIND = 0x80
ADJUST_TO_UNIVERSAL = 0x10
TOKEN_HASH_SIZE = 199
SECOND_PRIME = 197
DATE_SEPARATOR_OR_OFFSET = "-"
INVARIANT_DATE_SEPARATOR = "/"
INVARIANT_TIME_SEPARATOR = ":"
IGNORABLE_PERIOD = "."
IGNORABLE_COMMA = ","
CJK_YEAR = "\u5e74"
CJK_MONTH = "\u6708"
CJK_DAY = "\u65e5"
KOREAN_YEAR = "\ub144"
KOREAN_MONTH = "\uc6d4"
KOREAN_DAY = "\uc77c"
KOREAN_HOUR = "\uc2dc"
KOREAN_MINUTE = "\ubd84"
KOREAN_SECOND = "\ucd08"
CJK_HOUR = "\u6642"
CHINESE_HOUR = "\u65f6"
CJK_MINUTE = "\u5206"
CJK_SECOND = "\u79d2"
JAPANESE_ERA_START = "\u5143"
LOCAL_TIME_MARK = "T"
GMT = "GMT"
ZULU = "Z"
JAPAN = 3
TAIWAN = 4
_special = {}


def _current_info():
    culture = cultureinfo.CultureInfo.current_culture
    if type(culture) is cultureinfo.CultureInfo:
        return culture.date_time_format
    return culture.get_format(DateTimeFormatInfo)


def _invariant_info():
    return cultureinfo.CultureInfo.invariant_culture.date_time_format


def _combined(first, second):
    return [a + " " + b for a in first for b in second]


def _merged(patterns, default):
    if default == patterns[0]:
        return list(patterns)
    out = list(patterns)
    if default in out:
        out[out.index(default)] = out[0]
    else:
        out.insert(0, None)
    out[0] = default
    return out


def _calendar_name(value):
    return f"System.Globalization.{type(value).__name__}"


def _japanese_dtfi():
    if "ja" not in _special:
        info = cultureinfo.CultureInfo("ja-JP", False).date_time_format
        info.calendar = japanesecalendar.JapaneseCalendar()
        _special["ja"] = info
    return _special["ja"]


def _taiwan_dtfi():
    if "tw" not in _special:
        info = cultureinfo.CultureInfo("zh-TW", False).date_time_format
        info.calendar = taiwancalendar.TaiwanCalendar()
        _special["tw"] = info
    return _special["tw"]


class _Token:

    def __init__(self, text, kind, value):
        self.text = text
        self.kind = kind
        self.value = value


class DateTimeFormatInfo(IFormatProvider, metaclass=StaticMeta):

    current_info = StaticProperty(_current_info)
    invariant_info = StaticProperty(_invariant_info)

    def __init__(self):
        self._setup(_culturedata.invariant(), gregoriancalendar.default_instance())

    @classmethod
    def _create(cls, row, calendar, read_only=False):
        info = cls.__new__(cls)
        info._setup(row, calendar)
        info._is_read_only = read_only
        return info

    def _setup(self, row, calendar):
        self._row = row
        self._calendar = calendar
        self._is_read_only = False
        self._am_designator = None
        self._pm_designator = None
        self._date_separator = None
        self._time_separator = None
        self._month_day_pattern = None
        self._first_day_of_week = -1
        self._calendar_week_rule = -1
        self._full_date_time_pattern = None
        self._abbreviated_day_names = None
        self._super_short_day_names = None
        self._day_names = None
        self._abbreviated_month_names = None
        self._month_names = None
        self._genitive_month_names = None
        self._genitive_abbreviated_month_names = None
        self._long_date_pattern = None
        self._short_date_pattern = None
        self._year_month_pattern = None
        self._long_time_pattern = None
        self._short_time_pattern = None
        self._all_year_month_patterns = None
        self._all_short_date_patterns = None
        self._all_long_date_patterns = None
        self._all_short_time_patterns = None
        self._all_long_time_patterns = None
        self._era_names = None
        self._abbrev_era_names = None
        self._abbrev_english_era_names = None
        self._leap_year_month_names = None
        self._token_hash = None
        self._flags = None
        self._culture_cache = None
        self._initialize_overridable(calendar._id())

    def _here(self):
        for entry in self._row["dateTimeFormats"]:
            if entry["calendar"] == self._calendar._id():
                return entry
        return self._row["dateTimeFormats"][0]

    def _culture_value(self, key):
        for entry in self._row["dateTimeFormats"]:
            if entry["calendar"] == self._row["calendar"]:
                return entry[key]
        return self._row["dateTimeFormats"][0][key]

    def _calendar_value(self, key):
        return self._here()[key]

    def _initialize_overridable(self, calendar_id):
        if self._first_day_of_week == -1:
            self._first_day_of_week = self._culture_value("firstDayOfWeek")
        if self._calendar_week_rule == -1:
            self._calendar_week_rule = self._culture_value("calendarWeekRule")
        if self._am_designator is None:
            self._am_designator = self._culture_value("amDesignator")
        if self._pm_designator is None:
            self._pm_designator = self._culture_value("pmDesignator")
        if self._time_separator is None:
            self._time_separator = self._culture_value("timeSeparator")
        if self._date_separator is None:
            self._date_separator = self._calendar_value("dateSeparator")
        self._all_long_time_patterns = list(self._culture_value("longTimePatterns"))
        self._all_short_time_patterns = list(self._culture_value("shortTimePatterns"))
        self._all_long_date_patterns = list(self._calendar_value("longDatePatterns"))
        self._all_short_date_patterns = list(self._calendar_value("shortDatePatterns"))
        self._all_year_month_patterns = list(self._calendar_value("yearMonthPatterns"))

    def _verify_writable(self):
        if self._is_read_only:
            raise _errors.read_only()

    @staticmethod
    def get_instance(provider):
        if provider is None:
            return _current_info()
        if isinstance(provider, DateTimeFormatInfo):
            return provider
        found = provider.get_format(DateTimeFormatInfo)
        return found if isinstance(found, DateTimeFormatInfo) else _current_info()

    def get_format(self, formatType):
        return self if formatType is DateTimeFormatInfo else None

    def clone(self):
        n = copy.copy(self)
        n._calendar = self.calendar.clone()
        n._is_read_only = False
        return n

    @staticmethod
    def read_only(dtfi):
        if dtfi is None:
            raise ArgumentNullException("dtfi")
        if dtfi.is_read_only:
            return dtfi
        n = copy.copy(dtfi)
        n._calendar = Calendar.read_only(dtfi.calendar)
        n._is_read_only = True
        return n

    @property
    def is_read_only(self):
        return self._is_read_only

    def _set_string(self, field, value, clear=True):
        self._verify_writable()
        if value is None:
            raise ArgumentNullException("value")
        if clear:
            self._clear_token_hash_table()
        setattr(self, field, value)

    @property
    def am_designator(self):
        if self._am_designator is None:
            self._am_designator = self._culture_value("amDesignator")
        return self._am_designator

    @am_designator.setter
    def am_designator(self, value):
        self._set_string("_am_designator", value)

    @property
    def pm_designator(self):
        if self._pm_designator is None:
            self._pm_designator = self._culture_value("pmDesignator")
        return self._pm_designator

    @pm_designator.setter
    def pm_designator(self, value):
        self._set_string("_pm_designator", value)

    @property
    def calendar(self):
        return self._calendar

    @calendar.setter
    def calendar(self, value):
        self._verify_writable()
        if value is None:
            raise ArgumentNullException("value")
        if value is self._calendar:
            return
        if value._id() in self._optional_calendars():
            if self._calendar is not None:
                self._era_names = None
                self._abbrev_era_names = None
                self._abbrev_english_era_names = None
                self._month_day_pattern = None
                self._day_names = None
                self._abbreviated_day_names = None
                self._super_short_day_names = None
                self._month_names = None
                self._abbreviated_month_names = None
                self._genitive_month_names = None
                self._genitive_abbreviated_month_names = None
                self._all_short_date_patterns = None
                self._all_long_date_patterns = None
                self._all_year_month_patterns = None
                self._long_date_pattern = None
                self._short_date_pattern = None
                self._year_month_pattern = None
                self._full_date_time_pattern = None
                self._date_separator = None
                self._leap_year_month_names = None
                self._clear_token_hash_table()
            self._calendar = value
            self._initialize_overridable(value._id())
            return
        raise ArgumentOutOfRangeException("value", _calendar_name(value), INVALID_CALENDAR)

    def _optional_calendars(self):
        return [c["id"] for c in self._row["optionalCalendars"]]

    def _names(self, field, key):
        if getattr(self, field) is None:
            setattr(self, field, list(self._calendar_value(key)))
        return getattr(self, field)

    def _ignore_case(self, culture, a, b):
        text = culture.text_info
        return text.to_upper(a) == text.to_upper(b)

    def get_era(self, eraName):
        if eraName is None:
            raise ArgumentNullException("eraName")
        if eraName == "":
            return -1
        culture = cultureinfo.CultureInfo.get_culture_info(self._row["name"])
        for i, name in enumerate(self._era()):
            if name and self._ignore_case(culture, eraName, name):
                return i + 1
        for i, name in enumerate(self._abbreviated_era()):
            if self._ignore_case(culture, eraName, name):
                return i + 1
        invariant = cultureinfo.CultureInfo.invariant_culture
        for i, name in enumerate(self._names("_abbrev_english_era_names", "abbreviatedEnglishEraNames")):
            if self._ignore_case(invariant, eraName, name):
                return i + 1
        return -1

    def _era(self):
        return self._names("_era_names", "eraNames")

    def _abbreviated_era(self):
        return self._names("_abbrev_era_names", "abbreviatedEraNames")

    def get_era_name(self, era):
        if era == Calendar.current_era:
            era = self._calendar._current_era_value()
        names = self._era()
        if not 0 <= era - 1 < len(names):
            raise ArgumentOutOfRangeException("era", era, _errors.INVALID_ERA)
        return names[era - 1]

    def get_abbreviated_era_name(self, era):
        if len(self._abbreviated_era()) == 0:
            return self.get_era_name(era)
        if era == Calendar.current_era:
            era = self._calendar._current_era_value()
        names = self._abbreviated_era()
        if not 0 <= era - 1 < len(names):
            raise ArgumentOutOfRangeException("era", era, _errors.INVALID_ERA)
        return names[era - 1]

    @property
    def date_separator(self):
        if self._date_separator is None:
            self._date_separator = self._calendar_value("dateSeparator")
        return self._date_separator

    @date_separator.setter
    def date_separator(self, value):
        self._set_string("_date_separator", value)

    @property
    def first_day_of_week(self):
        if self._first_day_of_week == -1:
            self._first_day_of_week = self._culture_value("firstDayOfWeek")
        return DayOfWeek(self._first_day_of_week)

    @first_day_of_week.setter
    def first_day_of_week(self, value):
        self._verify_writable()
        if value < DayOfWeek.Sunday or value > DayOfWeek.Saturday:
            raise _errors.out_of_range("value", DayOfWeek(value), DayOfWeek.Sunday, DayOfWeek.Saturday)
        self._first_day_of_week = int(value)

    @property
    def calendar_week_rule(self):
        if self._calendar_week_rule == -1:
            self._calendar_week_rule = self._culture_value("calendarWeekRule")
        return CalendarWeekRule(self._calendar_week_rule)

    @calendar_week_rule.setter
    def calendar_week_rule(self, value):
        self._verify_writable()
        if value < CalendarWeekRule.FirstDay or value > CalendarWeekRule.FirstFourDayWeek:
            raise _errors.out_of_range("value", CalendarWeekRule(value), CalendarWeekRule.FirstDay,
                                       CalendarWeekRule.FirstFourDayWeek)
        self._calendar_week_rule = int(value)

    @property
    def full_date_time_pattern(self):
        if self._full_date_time_pattern is None:
            self._full_date_time_pattern = self.long_date_pattern + " " + self.long_time_pattern
        return self._full_date_time_pattern

    @full_date_time_pattern.setter
    def full_date_time_pattern(self, value):
        self._set_string("_full_date_time_pattern", value, False)

    @property
    def long_date_pattern(self):
        if self._long_date_pattern is None:
            self._long_date_pattern = self._uncloned_long_date_patterns()[0]
        return self._long_date_pattern

    @long_date_pattern.setter
    def long_date_pattern(self, value):
        self._set_string("_long_date_pattern", value)
        self._full_date_time_pattern = None

    @property
    def long_time_pattern(self):
        if self._long_time_pattern is None:
            self._long_time_pattern = self._uncloned_long_time_patterns()[0]
        return self._long_time_pattern

    @long_time_pattern.setter
    def long_time_pattern(self, value):
        self._set_string("_long_time_pattern", value)
        self._full_date_time_pattern = None

    @property
    def month_day_pattern(self):
        if self._month_day_pattern is None:
            self._month_day_pattern = self._calendar_value("monthDayPattern")
        return self._month_day_pattern

    @month_day_pattern.setter
    def month_day_pattern(self, value):
        self._set_string("_month_day_pattern", value, False)

    @property
    def rfc_1123_pattern(self):
        return RFC1123

    @property
    def short_date_pattern(self):
        if self._short_date_pattern is None:
            self._short_date_pattern = self._uncloned_short_date_patterns()[0]
        return self._short_date_pattern

    @short_date_pattern.setter
    def short_date_pattern(self, value):
        self._set_string("_short_date_pattern", value)

    @property
    def short_time_pattern(self):
        if self._short_time_pattern is None:
            self._short_time_pattern = self._uncloned_short_time_patterns()[0]
        return self._short_time_pattern

    @short_time_pattern.setter
    def short_time_pattern(self, value):
        self._set_string("_short_time_pattern", value)

    @property
    def sortable_date_time_pattern(self):
        return SORTABLE

    @property
    def time_separator(self):
        if self._time_separator is None:
            self._time_separator = self._culture_value("timeSeparator")
        return self._time_separator

    @time_separator.setter
    def time_separator(self, value):
        self._set_string("_time_separator", value)

    @property
    def universal_sortable_date_time_pattern(self):
        return UNIVERSAL_SORTABLE

    @property
    def year_month_pattern(self):
        if self._year_month_pattern is None:
            self._year_month_pattern = self._uncloned_year_month_patterns()[0]
        return self._year_month_pattern

    @year_month_pattern.setter
    def year_month_pattern(self, value):
        self._set_string("_year_month_pattern", value)

    def _set_names(self, field, value, length, checked, clear=True):
        self._verify_writable()
        if value is None:
            raise ArgumentNullException("value")
        if len(value) != length:
            raise ArgumentException(ARRAY_LENGTH.format(length), "value")
        if any(v is None for v in value[:checked]):
            raise ArgumentNullException("value", NULL_IN_ARRAY)
        if clear:
            self._clear_token_hash_table()
        setattr(self, field, list(value))

    @property
    def abbreviated_day_names(self):
        return list(self._names("_abbreviated_day_names", "abbreviatedDayNames"))

    @abbreviated_day_names.setter
    def abbreviated_day_names(self, value):
        self._set_names("_abbreviated_day_names", value, 7, 7)

    @property
    def shortest_day_names(self):
        return list(self._names("_super_short_day_names", "shortestDayNames"))

    @shortest_day_names.setter
    def shortest_day_names(self, value):
        self._set_names("_super_short_day_names", value, 7, 7, False)

    @property
    def day_names(self):
        return list(self._names("_day_names", "dayNames"))

    @day_names.setter
    def day_names(self, value):
        self._set_names("_day_names", value, 7, 7)

    @property
    def abbreviated_month_names(self):
        return list(self._names("_abbreviated_month_names", "abbreviatedMonthNames"))

    @abbreviated_month_names.setter
    def abbreviated_month_names(self, value):
        self._set_names("_abbreviated_month_names", value, 13, 12)

    @property
    def month_names(self):
        return list(self._names("_month_names", "monthNames"))

    @month_names.setter
    def month_names(self, value):
        self._set_names("_month_names", value, 13, 12)

    @property
    def abbreviated_month_genitive_names(self):
        return list(self._names("_genitive_abbreviated_month_names", "abbreviatedMonthGenitiveNames"))

    @abbreviated_month_genitive_names.setter
    def abbreviated_month_genitive_names(self, value):
        self._set_names("_genitive_abbreviated_month_names", value, 13, 12)

    @property
    def month_genitive_names(self):
        return list(self._names("_genitive_month_names", "monthGenitiveNames"))

    @month_genitive_names.setter
    def month_genitive_names(self, value):
        self._set_names("_genitive_month_names", value, 13, 12)

    def _day(self, names, value, param):
        if not 0 <= value < len(names):
            raise _errors.out_of_range(param, DayOfWeek(value), DayOfWeek.Sunday, DayOfWeek.Saturday)
        return names[value]

    def get_abbreviated_day_name(self, dayofweek):
        return self._day(self._names("_abbreviated_day_names", "abbreviatedDayNames"), dayofweek, "dayofweek")

    def get_shortest_day_name(self, dayOfWeek):
        return self._day(self._names("_super_short_day_names", "shortestDayNames"), dayOfWeek, "dayOfWeek")

    def get_day_name(self, dayofweek):
        return self._day(self._names("_day_names", "dayNames"), dayofweek, "dayofweek")

    def _month(self, names, month):
        if not 0 <= month - 1 < len(names):
            raise _errors.out_of_range("month", month, 1, 13)
        return names[month - 1]

    def get_abbreviated_month_name(self, month):
        return self._month(self._names("_abbreviated_month_names", "abbreviatedMonthNames"), month)

    def get_month_name(self, month):
        return self._month(self._names("_month_names", "monthNames"), month)

    def _uncloned_year_month_patterns(self):
        if self._all_year_month_patterns is None:
            self._all_year_month_patterns = list(self._calendar_value("yearMonthPatterns"))
        return self._all_year_month_patterns

    def _uncloned_short_date_patterns(self):
        if self._all_short_date_patterns is None:
            self._all_short_date_patterns = list(self._calendar_value("shortDatePatterns"))
        return self._all_short_date_patterns

    def _uncloned_long_date_patterns(self):
        if self._all_long_date_patterns is None:
            self._all_long_date_patterns = list(self._calendar_value("longDatePatterns"))
        return self._all_long_date_patterns

    def _uncloned_short_time_patterns(self):
        if self._all_short_time_patterns is None:
            self._all_short_time_patterns = list(self._culture_value("shortTimePatterns"))
        return self._all_short_time_patterns

    def _uncloned_long_time_patterns(self):
        if self._all_long_time_patterns is None:
            self._all_long_time_patterns = list(self._culture_value("longTimePatterns"))
        return self._all_long_time_patterns

    def _all(self, format):
        if format == "d":
            return _merged(self._uncloned_short_date_patterns(), self.short_date_pattern)
        if format == "D":
            return _merged(self._uncloned_long_date_patterns(), self.long_date_pattern)
        if format == "t":
            return _merged(self._uncloned_short_time_patterns(), self.short_time_pattern)
        if format == "T":
            return _merged(self._uncloned_long_time_patterns(), self.long_time_pattern)
        if format in ("y", "Y"):
            return _merged(self._uncloned_year_month_patterns(), self.year_month_pattern)
        return None

    def get_all_date_time_patterns(self, format=None):
        if format is None:
            return [p for f in ALL_STANDARD_FORMATS for p in self.get_all_date_time_patterns(f)]
        if format == "f":
            return _combined(self._all("D"), self._all("t"))
        if format in ("F", "U"):
            return _combined(self._all("D"), self._all("T"))
        if format == "g":
            return _combined(self._all("d"), self._all("t"))
        if format == "G":
            return _combined(self._all("d"), self._all("T"))
        if format in ("m", "M"):
            return [self.month_day_pattern]
        if format in ("o", "O"):
            return [ROUNDTRIP]
        if format in ("r", "R"):
            return [RFC1123]
        if format == "s":
            return [SORTABLE]
        if format == "u":
            return [UNIVERSAL_SORTABLE]
        found = self._all(format)
        if found is None:
            raise ArgumentException(BAD_FORMAT.format(format), "format")
        return found

    @property
    def native_calendar_name(self):
        return self._calendar_value("nativeCalendarName")

    def set_all_date_time_patterns(self, patterns, format):
        self._verify_writable()
        if patterns is None:
            raise ArgumentNullException("patterns")
        if len(patterns) == 0:
            raise ArgumentException(EMPTY_ARRAY, "patterns")
        for i, pattern in enumerate(patterns):
            if pattern is None:
                raise ArgumentNullException(f"patterns[{i}]", NULL_IN_ARRAY)
        patterns = list(patterns)
        if format in ("d", "D", "t", "T", "y", "Y"):
            self._clear_token_hash_table()
        if format == "d":
            self._all_short_date_patterns = patterns
            self._short_date_pattern = patterns[0]
        elif format == "D":
            self._all_long_date_patterns = patterns
            self._long_date_pattern = patterns[0]
            self._full_date_time_pattern = None
        elif format == "t":
            self._all_short_time_patterns = patterns
            self._short_time_pattern = patterns[0]
        elif format == "T":
            self._all_long_time_patterns = patterns
            self._long_time_pattern = patterns[0]
            self._full_date_time_pattern = None
        elif format in ("y", "Y"):
            self._all_year_month_patterns = patterns
            self._year_month_pattern = patterns[0]
        else:
            raise ArgumentException(BAD_FORMAT.format(format), "format")

    def _clear_token_hash_table(self):
        self._token_hash = None
        self._flags = None

    @staticmethod
    def _validate_styles(style, styles=False):
        style = int(style)
        if (style & ~VALID_STYLES or style & ASSUME_LOCAL_UNIVERSAL == ASSUME_LOCAL_UNIVERSAL
                or style & (ROUNDTRIP_KIND | ASSUME_LOCAL_UNIVERSAL | ADJUST_TO_UNIVERSAL) > ROUNDTRIP_KIND):
            message = (INVALID_STYLES if style & ~VALID_STYLES else CONFLICTING_STYLES
                       if style & ASSUME_LOCAL_UNIVERSAL == ASSUME_LOCAL_UNIVERSAL else CONFLICTING_ROUNDTRIP)
            raise ArgumentException(message, "styles" if styles else "style")

    def _culture_info(self):
        if self._culture_cache is None:
            self._culture_cache = cultureinfo.CultureInfo.get_culture_info(self._row["cultureName"])
        return self._culture_cache

    def _ignore_case_equal(self, a, b):
        text = self._culture_info().text_info
        return text.to_lower(a).casefold() == text.to_lower(b).casefold()

    def _genitive(self, abbreviated):
        if abbreviated:
            return self._names("_genitive_abbreviated_month_names", "abbreviatedMonthGenitiveNames")
        return self._names("_genitive_month_names", "monthGenitiveNames")

    def _leap_year_names(self):
        if self._leap_year_month_names is None:
            names = self._here().get("leapYearMonthNames")
            names = names if names and names[0] else self._calendar_value("monthNames")
            self._leap_year_month_names = list(names)
        return self._leap_year_month_names

    def _format_flags(self):
        if self._flags is None:
            months = self._names("_month_names", "monthNames")
            abbreviated = self._names("_abbreviated_month_names", "abbreviatedMonthNames")
            genitive, abbreviated_genitive = self._genitive(False), self._genitive(True)
            self._flags = (_datewords.genitive_month(months, genitive, abbreviated, abbreviated_genitive)
                           | _datewords.space_in_month_names(months, genitive, abbreviated, abbreviated_genitive)
                           | _datewords.space_in_day_names(self._names("_day_names", "dayNames"),
                                                           self._names("_abbreviated_day_names", "abbreviatedDayNames"))
                           | _datewords.hebrew_calendar(self._calendar._id()))
        return self._flags

    def _has_force_two_digit_years(self):
        return self._calendar._id() in (JAPAN, TAIWAN)

    def _year_month_adjustment(self, year, month, parsed_month_name):
        if self._format_flags() & _datewords.USE_HEBREW_PARSING:
            if year < 1000:
                year += 5000
            calendar = self._calendar
            if (year < calendar.get_year(calendar.min_supported_date_time)
                    or year > calendar.get_year(calendar.max_supported_date_time)):
                return False, year, month
            if parsed_month_name and not calendar.is_leap_year(year):
                if month >= 8:
                    month -= 1
                elif month == 7:
                    return False, year, month
        return True, year, month

    def _lower(self, ch):
        return self._culture_info().text_info.to_lower(ch)

    def _insert_at_current_hash_node(self, table, text, ch, kind, value, pos, hashcode, probe):
        previous = table[hashcode]
        table[hashcode] = _Token(text, kind, value)
        pos += 1
        while pos < TOKEN_HASH_SIZE:
            hashcode += probe
            if hashcode >= TOKEN_HASH_SIZE:
                hashcode -= TOKEN_HASH_SIZE
            temp = table[hashcode]
            if temp is not None and self._lower(temp.text[0]) != ch:
                pos += 1
                continue
            table[hashcode] = previous
            if temp is None:
                return
            previous = temp
            pos += 1

    def _insert_hash(self, table, text, kind, value):
        if not text:
            return
        if _chars.is_white_space(text[0]) or _chars.is_white_space(text[-1]):
            text = _chars.trim(text)
            if not text:
                return
        ch = self._lower(text[0])
        hashcode = ord(ch) % TOKEN_HASH_SIZE
        probe = 1 + ord(ch) % SECOND_PRIME
        i = 0
        while i < TOKEN_HASH_SIZE:
            current = table[hashcode]
            if current is None:
                table[hashcode] = _Token(text, kind, value)
                return
            if len(text) >= len(current.text) and self._starts_equal(text, current.text):
                if len(text) > len(current.text):
                    self._insert_at_current_hash_node(table, text, ch, kind, value, i, hashcode, probe)
                    return
                if ((current.kind & TokenType.RegularTokenMask) == 0 and (kind & TokenType.RegularTokenMask) != 0
                        or (current.kind & TokenType.SeparatorTokenMask) == 0
                        and (kind & TokenType.SeparatorTokenMask) != 0):
                    current.kind |= kind
                    if value != 0:
                        current.value = value
                return
            i += 1
            hashcode += probe
            if hashcode >= TOKEN_HASH_SIZE:
                hashcode -= TOKEN_HASH_SIZE

    def _starts_equal(self, text, prefix):
        if len(prefix) == 1 and text[0] == prefix[0]:
            return True
        return self._ignore_case_equal(text[:len(prefix)], prefix)

    def _add_month_names(self, table, postfix=""):
        for i in range(1, 14):
            name = self.get_month_name(i)
            if name:
                self._insert_hash(table, name + postfix if postfix else name, TokenType.MonthToken, i)
            self._insert_hash(table, self.get_abbreviated_month_name(i), TokenType.MonthToken, i)

    def _create_token_hash_table(self):
        if self._token_hash is not None:
            return self._token_hash
        table = [None] * TOKEN_HASH_SIZE
        name = self._row["cultureName"]
        language = self._row["twoLetterISOLanguageName"]
        separator = _chars.trim(self.time_separator)
        if IGNORABLE_COMMA != separator:
            self._insert_hash(table, IGNORABLE_COMMA, TokenType.IgnorableSymbol, 0)
        if IGNORABLE_PERIOD != separator:
            self._insert_hash(table, IGNORABLE_PERIOD, TokenType.IgnorableSymbol, 0)
        if separator not in (KOREAN_HOUR, CJK_HOUR, CHINESE_HOUR):
            self._insert_hash(table, self.time_separator, TokenType.SEP_Time, 0)
        if name == "fr-CA":
            for text, kind in ((" h", TokenType.SEP_HourSuff), (" h ", TokenType.SEP_HourSuff),
                               (" min", TokenType.SEP_MinuteSuff), (" min ", TokenType.SEP_MinuteSuff),
                               (" s", TokenType.SEP_SecondSuff), (" s ", TokenType.SEP_SecondSuff)):
                self._insert_hash(table, text, kind, 0)
        self._insert_hash(table, self.am_designator, TokenType.SEP_Am | TokenType.Am, 0)
        self._insert_hash(table, self.pm_designator, TokenType.SEP_Pm | TokenType.Pm, 1)
        if language == "sq":
            self._insert_hash(table, IGNORABLE_PERIOD + self.am_designator, TokenType.SEP_Am | TokenType.Am, 0)
            self._insert_hash(table, IGNORABLE_PERIOD + self.pm_designator, TokenType.SEP_Pm | TokenType.Pm, 1)
        for text, kind in ((CJK_YEAR, TokenType.SEP_YearSuff), (KOREAN_YEAR, TokenType.SEP_YearSuff),
                           (CJK_MONTH, TokenType.SEP_MonthSuff), (KOREAN_MONTH, TokenType.SEP_MonthSuff),
                           (CJK_DAY, TokenType.SEP_DaySuff), (KOREAN_DAY, TokenType.SEP_DaySuff),
                           (CJK_HOUR, TokenType.SEP_HourSuff), (CHINESE_HOUR, TokenType.SEP_HourSuff),
                           (CJK_MINUTE, TokenType.SEP_MinuteSuff), (CJK_SECOND, TokenType.SEP_SecondSuff)):
            self._insert_hash(table, text, kind, 0)
        if self._calendar._id() == JAPAN:
            self._insert_hash(table, JAPANESE_ERA_START, TokenType.YearNumberToken, 1)
            self._insert_hash(table, "(", TokenType.IgnorableSymbol, 0)
            self._insert_hash(table, ")", TokenType.IgnorableSymbol, 0)
        if language == "ko":
            self._insert_hash(table, KOREAN_HOUR, TokenType.SEP_HourSuff, 0)
            self._insert_hash(table, KOREAN_MINUTE, TokenType.SEP_MinuteSuff, 0)
            self._insert_hash(table, KOREAN_SECOND, TokenType.SEP_SecondSuff, 0)
        if language == "ky":
            self._insert_hash(table, DATE_SEPARATOR_OR_OFFSET, TokenType.IgnorableSymbol, 0)
        else:
            self._insert_hash(table, DATE_SEPARATOR_OR_OFFSET, TokenType.SEP_DateOrOffset, 0)
        words = _datewords.date_words(self)
        self._format_flags()
        date_separator_ignorable = False
        for word in words or ():
            if word[0] == _datewords.MONTH_POSTFIX:
                self._add_month_names(table, word[1:])
            elif word[0] == _datewords.IGNORABLE_SYMBOL:
                symbol = word[1:]
                self._insert_hash(table, symbol, TokenType.IgnorableSymbol, 0)
                if _chars.trim(self.date_separator) == symbol:
                    date_separator_ignorable = True
            else:
                self._insert_hash(table, word, TokenType.DateWordToken, 0)
                if language == "eu":
                    self._insert_hash(table, IGNORABLE_PERIOD + word, TokenType.DateWordToken, 0)
        if not date_separator_ignorable:
            self._insert_hash(table, self.date_separator, TokenType.SEP_Date, 0)
        self._add_month_names(table)
        for i in range(1, 14):
            self._insert_hash(table, self.get_abbreviated_month_name(i), TokenType.MonthToken, i)
        if self._format_flags() & _datewords.USE_GENITIVE_MONTH:
            genitive, abbreviated = self._genitive(False), self._genitive(True)
            for i in range(1, 14):
                self._insert_hash(table, genitive[i - 1], TokenType.MonthToken, i)
                self._insert_hash(table, abbreviated[i - 1], TokenType.MonthToken, i)
        if self._format_flags() & _datewords.USE_LEAP_YEAR_MONTH:
            leap = self._leap_year_names()
            for i in range(1, 14):
                self._insert_hash(table, leap[i - 1], TokenType.MonthToken, i)
        for i in range(7):
            self._insert_hash(table, self.get_day_name(i), TokenType.DayOfWeekToken, i)
            self._insert_hash(table, self.get_abbreviated_day_name(i), TokenType.DayOfWeekToken, i)
        for i in range(1, len(self._calendar.eras) + 1):
            self._insert_hash(table, self.get_era_name(i), TokenType.EraToken, i)
            self._insert_hash(table, self.get_abbreviated_era_name(i), TokenType.EraToken, i)
        if language == "ja":
            for i in range(7):
                self._insert_hash(table, "(" + self.get_abbreviated_day_name(i) + ")", TokenType.DayOfWeekToken, i)
            if type(self._calendar) is not japanesecalendar.JapaneseCalendar:
                japanese = _japanese_dtfi()
                english = japanese._names("_abbrev_english_era_names", "abbreviatedEnglishEraNames")
                for i in range(1, len(japanese.calendar.eras) + 1):
                    self._insert_hash(table, japanese.get_era_name(i), TokenType.JapaneseEraToken, i)
                    self._insert_hash(table, japanese.get_abbreviated_era_name(i), TokenType.JapaneseEraToken, i)
                    self._insert_hash(table, english[i - 1], TokenType.JapaneseEraToken, i)
        elif name == "zh-TW":
            taiwan = _taiwan_dtfi()
            for i in range(1, len(taiwan.calendar.eras) + 1):
                if len(taiwan.get_era_name(i)) > 0:
                    self._insert_hash(table, taiwan.get_era_name(i), TokenType.TEraToken, i)
        invariant = DateTimeFormatInfo.invariant_info
        self._insert_hash(table, invariant.am_designator, TokenType.SEP_Am | TokenType.Am, 0)
        self._insert_hash(table, invariant.pm_designator, TokenType.SEP_Pm | TokenType.Pm, 1)
        for i in range(1, 13):
            self._insert_hash(table, invariant.get_month_name(i), TokenType.MonthToken, i)
            self._insert_hash(table, invariant.get_abbreviated_month_name(i), TokenType.MonthToken, i)
        for i in range(7):
            self._insert_hash(table, invariant.get_day_name(i), TokenType.DayOfWeekToken, i)
            self._insert_hash(table, invariant.get_abbreviated_day_name(i), TokenType.DayOfWeekToken, i)
        english = self._names("_abbrev_english_era_names", "abbreviatedEnglishEraNames")
        for i, era in enumerate(english):
            self._insert_hash(table, era, TokenType.EraToken, i + 1)
        self._insert_hash(table, LOCAL_TIME_MARK, TokenType.SEP_LocalTimeMark, 0)
        self._insert_hash(table, GMT, TokenType.TimeZoneToken, 0)
        self._insert_hash(table, ZULU, TokenType.TimeZoneToken, 0)
        self._insert_hash(table, INVARIANT_DATE_SEPARATOR, TokenType.SEP_Date, 0)
        self._insert_hash(table, INVARIANT_TIME_SEPARATOR, TokenType.SEP_Time, 0)
        self._token_hash = table
        return table

    @staticmethod
    def _try_parse_hebrew_number(dtstr):
        i = dtstr.index
        if not _hebrewnumber.is_digit(dtstr.value[i]):
            return False, -1
        context = _hebrewnumber.Context(0)
        while True:
            state = _hebrewnumber.parse_by_char(dtstr.value[i], context)
            i += 1
            if state in (_hebrewnumber.INVALID_HEBREW_NUMBER, _hebrewnumber.NOT_HEBREW_DIGIT):
                return False, -1
            if not (i < len(dtstr.value) and state != _hebrewnumber.FOUND_END):
                break
        if state != _hebrewnumber.FOUND_END:
            return False, -1
        dtstr.advance(i - dtstr.index)
        return True, context.result

    def _allowed_japanese_token(self, text, next_ch):
        return self._calendar._id() == JAPAN and (next_ch == JAPANESE_ERA_START
                                                  or (text == JAPANESE_ERA_START and next_ch == CJK_YEAR))

    def _tokenize(self, mask, dtstr):
        ch = dtstr.current
        letter = _chars.is_letter(ch)
        if letter:
            ch = self._lower(ch)
            if "\u0590" <= ch <= "\u05ff" and mask == TokenType.RegularTokenMask:
                found, value = self._try_parse_hebrew_number(dtstr)
                if found:
                    return True, TokenType.HebrewNumber, value
        hashcode = ord(ch) % TOKEN_HASH_SIZE
        probe = 1 + ord(ch) % SECOND_PRIME
        remaining = len(dtstr.value) - dtstr.index
        table = self._token_hash or self._create_token_hash_table()
        i = 0
        while i < TOKEN_HASH_SIZE:
            value = table[hashcode]
            if value is None:
                break
            if (value.kind & mask) > 0 and len(value.text) <= remaining:
                compare = True
                if letter:
                    next_index = dtstr.index + len(value.text)
                    if next_index > len(dtstr.value):
                        compare = False
                    elif next_index < len(dtstr.value):
                        next_ch = dtstr.value[next_index]
                        compare = not _chars.is_letter(next_ch) or self._allowed_japanese_token(value.text, next_ch)
                start = dtstr.index
                if compare and ((len(value.text) == 1 and dtstr.value[start] == value.text[0])
                                or self._ignore_case_equal(dtstr.value[start:start + len(value.text)], value.text)):
                    dtstr.advance(len(value.text))
                    return True, value.kind & mask, value.value
                if ((value.kind == TokenType.MonthToken and self._format_flags() & _datewords.USE_SPACES_IN_MONTH_NAMES)
                        or (value.kind == TokenType.DayOfWeekToken
                            and self._format_flags() & _datewords.USE_SPACES_IN_DAY_NAMES)):
                    matched, length = dtstr.match_specified_words(value.text, True)
                    if matched:
                        dtstr.advance(length)
                        return True, value.kind & mask, value.value
            i += 1
            hashcode += probe
            if hashcode >= TOKEN_HASH_SIZE:
                hashcode -= TOKEN_HASH_SIZE
        return False, TokenType.UnknownToken, 0
