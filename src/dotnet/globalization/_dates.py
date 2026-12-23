def _format(time, invariant):
    from dotnet.globalization import cultureinfo, datetimeformatting
    provider = cultureinfo.CultureInfo.invariant_culture if invariant else None
    return datetimeformatting.DateTimeFormatting.format(time, None, provider)


def general(time):
    return _format(time, False)


def invariant(time):
    return _format(time, True)
