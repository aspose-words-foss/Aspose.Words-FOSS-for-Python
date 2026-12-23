from dotnet.globalization.gregoriancalendar import GregorianCalendar
from dotnet.globalization.gregoriancalendartypes import GregorianCalendarTypes
from dotnet.globalization.hebrewcalendar import HebrewCalendar
from dotnet.globalization.hijricalendar import HijriCalendar
from dotnet.globalization.japanesecalendar import JapaneseCalendar
from dotnet.globalization.koreancalendar import KoreanCalendar
from dotnet.globalization.persiancalendar import PersianCalendar
from dotnet.globalization.taiwancalendar import TaiwanCalendar
from dotnet.globalization.thaibuddhistcalendar import ThaiBuddhistCalendar
from dotnet.globalization.umalquracalendar import UmAlQuraCalendar

GREGORIAN_TYPES = frozenset(int(t) for t in GregorianCalendarTypes)
OTHERS = {3: JapaneseCalendar, 4: TaiwanCalendar, 5: KoreanCalendar, 6: HijriCalendar, 7: ThaiBuddhistCalendar,
          8: HebrewCalendar, 22: PersianCalendar, 23: UmAlQuraCalendar}


def create(calendar_id):
    if calendar_id in GREGORIAN_TYPES:
        return GregorianCalendar(GregorianCalendarTypes(calendar_id))
    return OTHERS.get(calendar_id, GregorianCalendar)()
