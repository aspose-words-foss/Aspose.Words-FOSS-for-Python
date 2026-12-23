from __future__ import annotations
import os
from functools import cache

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.globalization import _data
else:
    _data = _lazy_import(globals(), '_data', 'dotnet.globalization', '_data')

INVARIANT = ""
UNDETERMINED = "und"
CUSTOM_LCID = 0x1000
CUSTOM_KEYBOARD = 1033
CUSTOM_WINDOWS_NAME = "ZZZ"
NEUTRAL = 1
SPECIFIC = 2
USER_CUSTOM = 8
MAX_NAME = 85
ENVIRONMENT = ("LC_ALL", "LC_MESSAGES", "LANG")
POSIX = ("C", "POSIX")
SORT_ORDER = "Sort Order="
LANGUAGE_ALIASES = {"iw": "he", "in": "id", "ji": "yi", "jw": "jv", "mo": "ro", "tl": "fil"}
UNKNOWN_LANGUAGE = "Unknown language"


@cache
def _keys():
    info = _data.cultures()
    return ({n.lower(): n for n in info["cultures"]}, {n.lower(): n for n in info["sorts"]})


def invariant():
    return _data.cultures()["cultures"][INVARIANT]


def enumerated():
    return _data.cultures()["enumerated"]


def by_name(name):
    if name == INVARIANT or name.lower() == UNDETERMINED or name in ("C", "c"):
        return invariant()
    cultures, sorts = _keys()
    key = name.lower()
    if key in cultures:
        return _data.cultures()["cultures"][cultures[key]]
    if key in sorts:
        return _data.cultures()["sorts"][sorts[key]]
    return _custom(name)


def is_predefined(name):
    if name in ("C", "c"):
        return False
    row = by_name(name)
    if row is None:
        return False
    if not row.get("custom"):
        return row["predefined"]
    base = name.replace("_", "-")
    language, _, rest = base.partition("-")
    alias = LANGUAGE_ALIASES.get(language.lower())
    resolved = by_name(f"{alias}-{rest}" if alias and rest else alias or base)
    return resolved is not None and not resolved.get("custom") and resolved["predefined"]


def by_lcid(lcid):
    entry = _data.cultures()["lcids"].get(str(lcid))
    if entry is None:
        return None
    if isinstance(entry, list):
        return _data.cultures()["sorts"][entry[1]]
    return _data.cultures()["cultures"][entry]


def is_valid_name(name):
    if name == INVARIANT:
        return True
    if len(name) == 1 or len(name) > MAX_NAME:
        return False
    underscore = False
    for i, c in enumerate(name):
        if (c.isascii() and c.isalnum()) or c == "\0":
            continue
        if c not in "_-":
            return False
        if i == 0 or i == len(name) - 1 or name[i - 1] in "_-":
            return False
        if c == "_":
            if underscore:
                return False
            underscore = True
    return True


def _subtags(base):
    parts = base.split("-")
    out, region = [parts[0].lower()], None
    for i, part in enumerate(parts[1:], 1):
        if part.lower() == "x":
            break
        if part.lower() in ("u", "t") and i < len(parts) - 1:
            out += [p.lower() for p in parts[i:]]
            break
        if i == 1 and len(part) == 4 and part.isalpha():
            out.append(part.title())
        elif region is None and ((len(part) == 2 and part.isalpha()) or (len(part) == 3 and part.isdigit())):
            region = part.upper()
            out.append(region)
        else:
            out.append(part.upper())
    return out, region


def _ancestor(subtags, script):
    cultures, _ = _keys()
    lookup = [LANGUAGE_ALIASES.get(subtags[0], subtags[0])] + subtags[1:]
    for n in range(len(lookup), 0, -1):
        if script and n == 1:
            break
        key = "-".join(lookup[:n]).lower()
        if key in cultures:
            return _data.cultures()["cultures"][cultures[key]]
    return None


@cache
def _regions():
    out = {}
    for name, row in sorted(_data.cultures()["cultures"].items(), key=lambda item: item[1]["lcid"]):
        parts = name.split("-")
        if len(parts) == 2 and len(parts[1]) in (2, 3) and parts[1].isupper() or parts[-1].isdigit():
            out.setdefault(parts[-1], row)
    return out


@cache
def _display_names():
    out = {}
    for name, row in _data.cultures()["cultures"].items():
        parts, english = name.split("-"), row["englishName"]
        if len(parts) == 2 and english.endswith(")") and " (" in english:
            out.setdefault(parts[1], english[english.index(" (") + 2:-1])
    return out


def _region_values(row, region, known):
    donor = _regions().get(region)
    if known is not None and known["name"].split("-")[-1] == region:
        return
    if donor is not None:
        row["numberFormat"] = dict(row["numberFormat"], currencyDecimalDigits=donor["numberFormat"]["currencyDecimalDigits"])
    source = donor if donor is not None else _data.cultures()["root"]
    culture = _first_dates(source)
    entries = []
    for entry in row["dateTimeFormats"]:
        entry = dict(entry, firstDayOfWeek=culture["firstDayOfWeek"], calendarWeekRule=culture["calendarWeekRule"])
        if donor is None:
            entry["shortTimePatterns"] = culture["shortTimePatterns"]
            entry["longTimePatterns"] = culture["longTimePatterns"]
        entries.append(entry)
    row["dateTimeFormats"] = entries


def _first_dates(row):
    for entry in row["dateTimeFormats"]:
        if entry["calendar"] == row["calendar"]:
            return entry
    return row["dateTimeFormats"][0]


def _custom(name):
    if not is_valid_name(name):
        return None
    base, _, sort = name.partition("_")
    subtags, region = _subtags(base)
    normal = "-".join(subtags)
    script = len(subtags) > 1 and len(subtags[1]) == 4 and subtags[1].isalpha()
    known = _ancestor(subtags, script)
    source = known if known is not None else _data.cultures()["root"]
    row = dict(source)
    language = subtags[0]
    neutral = not region
    if sort and known is not None and known["name"].lower() == normal.lower():
        compare = f"{known['name']}_{sort.lower()}"
        row["name"] = f"{known['name']}_{sort}" if known["isNeutralCulture"] else known["name"]
        row["parent"] = known["name"]
        row["ietfLanguageTag"] = row["name"]
        row["englishName"] = _with_sort(known["englishName"], sort)
        row["nativeName"] = row["englishName"]
        row["cultureTypes"] = (NEUTRAL if known["isNeutralCulture"] else SPECIFIC) | USER_CUSTOM
        culture_name = row["name"] if known["isNeutralCulture"] else compare
    else:
        row["name"] = normal
        row["ietfLanguageTag"] = normal
        variant_only = not region and not script and len(subtags) > 1
        row["parent"] = ("-".join(subtags[:-1]) if len(subtags) > 1 and language != UNDETERMINED and not variant_only
                         else INVARIANT)
        row["englishName"] = _english(subtags)
        row["nativeName"] = row["englishName"]
        row["displayName"] = row["englishName"]
        row["isNeutralCulture"] = neutral
        row["cultureTypes"] = (NEUTRAL if neutral else SPECIFIC) | USER_CUSTOM
        row["twoLetterISOLanguageName"] = "" if language == UNDETERMINED else language
        if known is None or known["twoLetterISOLanguageName"] != LANGUAGE_ALIASES.get(language, language):
            row["threeLetterISOLanguageName"] = _three_letters(language)
        if region:
            _region_values(row, region, known)
        compare = f"{normal}_{sort.lower()}" if sort else normal
        culture_name = compare
    row["specificCulture"] = INVARIANT if row["isNeutralCulture"] else row["name"]
    row["lcid"] = CUSTOM_LCID
    row["keyboardLayoutId"] = CUSTOM_KEYBOARD
    row["threeLetterWindowsLanguageName"] = CUSTOM_WINDOWS_NAME
    root_text = _data.cultures()["root"]["textInfo"]
    row["textInfo"] = dict(root_text, cultureName=culture_name, isRightToLeft=source["textInfo"]["isRightToLeft"])
    row["compareInfo"] = {"name": compare, "lcid": CUSTOM_LCID}
    row["cultureName"] = culture_name
    row["custom"] = True
    row["predefined"] = False
    return row


def _with_sort(english, sort):
    if english.endswith(")"):
        return f"{english[:-1]}, {SORT_ORDER}{sort})"
    return f"{english} ({SORT_ORDER}{sort})"


def _language(language):
    cultures, _ = _keys()
    entry = cultures.get(LANGUAGE_ALIASES.get(language, language))
    return _data.cultures()["cultures"][entry] if entry else None


def _three_letters(language):
    row = _language(language)
    return row["threeLetterISOLanguageName"] if row else ""


def _english(subtags):
    row = _language(subtags[0])
    head = UNKNOWN_LANGUAGE if subtags[0] == UNDETERMINED else row["englishName"] if row else subtags[0]
    if len(subtags) == 1:
        return head
    names = _display_names()
    return f"{head} ({', '.join(names.get(t, t) for t in subtags[1:])})"


def default_name():
    for variable in ENVIRONMENT:
        value = os.environ.get(variable)
        if value is not None:
            break
    else:
        return INVARIANT
    if value in POSIX:
        return INVARIANT
    base = value.split(".", 1)[0].split("@", 1)[0]
    if base in POSIX:
        return INVARIANT
    name = base.replace("_", "-")
    if "@" in value:
        modifier = value.rsplit("@", 1)[1].split(".", 1)[0]
        modifier = "NY" if modifier == "nynorsk" else modifier
        name = f"{name}-{modifier.upper()}"
    return name
