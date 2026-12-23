import math

from dotnet.globalization import _ticks

FULL_CIRCLE_OF_ARC = 360.0
HALF_CIRCLE_OF_ARC = 180
TWELVE_HOURS = 0.5
NOON_2000_JAN_01 = 730120.5
MEAN_TROPICAL_YEAR_IN_DAYS = 365.242189
MEAN_SPEED_OF_SUN = MEAN_TROPICAL_YEAR_IN_DAYS / FULL_CIRCLE_OF_ARC
LONGITUDE_SPRING = 0.0
TWO_DEGREES_AFTER_SPRING = 2.0
DAYS_IN_UNIFORM_LENGTH_CENTURY = 36525
SECONDS_PER_DAY = 86400
COEFFICIENTS_1900_TO_1987 = (-0.00002, 0.000297, 0.025184, -0.181133, 0.553040, -0.861938, 0.677066, -0.212591)
COEFFICIENTS_1800_TO_1899 = (-0.000009, 0.003844, 0.083563, 0.865736, 4.867575, 15.845535, 31.332267, 38.291999,
                             28.316289, 11.636204, 2.043794)
COEFFICIENTS_1700_TO_1799 = (8.118780842, -0.005092142, 0.003336121, -0.0000266484)
COEFFICIENTS_1620_TO_1699 = (196.58333, -4.0675, 0.0219167)
LAMBDA_COEFFICIENTS = (280.46645, 36000.76983, 0.0003032)
ANOMALY_COEFFICIENTS = (357.52910, 35999.05030, -0.0001559, -0.00000048)
ECCENTRICITY_COEFFICIENTS = (0.016708617, -0.000042037, -0.0000001236)
COEFFICIENTS_A = (124.90, -1934.134, 0.002063)
COEFFICIENTS_B = (201.11, 72001.5377, 0.00057)
COEFFICIENTS = (23.43929111111111, -0.013004166666666667, -1.638888888888889E-07, 5.03611111111111E-07)
PERIODIC_TERMS = (
    (403406, 270.54861, 0.9287892), (195207, 340.19128, 35999.1376958), (119433, 63.91854, 35999.4089666),
    (112392, 331.2622, 35998.7287385), (3891, 317.843, 71998.20261), (2819, 86.631, 71998.4403),
    (1721, 240.052, 36000.35726), (660, 310.26, 71997.4812), (350, 247.23, 32964.4678), (334, 260.87, -19.441),
    (314, 297.82, 445267.1117), (268, 343.14, 45036.884), (242, 166.79, 3.1008), (234, 81.53, 22518.4434),
    (158, 3.5, -19.9739), (132, 132.75, 65928.9345), (129, 182.95, 9038.0293), (114, 162.03, 3034.7684),
    (99, 29.8, 33718.148), (93, 266.4, 3034.448), (86, 249.2, -2280.773), (78, 157.6, 29929.992),
    (72, 257.8, 31556.493), (68, 185.1, 149.588), (64, 69.9, 9037.75), (46, 8.0, 107997.405),
    (38, 197.1, -4444.176), (37, 250.4, 151.771), (32, 65.3, 67555.316), (29, 162.7, 31556.08),
    (28, 341.5, -4561.54), (27, 291.6, 107996.706), (27, 98.5, 1221.655), (25, 146.7, 62894.167),
    (24, 110.0, 31437.369), (21, 5.2, 14578.298), (21, 342.6, -31931.757), (20, 230.9, 34777.243),
    (18, 256.1, 1221.999), (17, 45.3, 62894.511), (14, 242.9, -4442.039), (13, 115.2, 107997.909),
    (13, 151.8, 119.066), (13, 285.3, 16859.071), (12, 53.3, -4.578), (10, 126.6, 26895.292),
    (10, 205.7, -39.127), (10, 85.9, 12297.536), (10, 146.1, 90073.778),
)


def number_of_days(ticks):
    return ticks // _ticks.PER_DAY


START_OF_1810 = number_of_days(_ticks.date_to_ticks(1810, 1, 1))
START_OF_1900_CENTURY = number_of_days(_ticks.date_to_ticks(1900, 1, 1))


def _radians(degree):
    return degree * math.pi / 180


def _sin(degree):
    return math.sin(_radians(degree))


def _cos(degree):
    return math.cos(_radians(degree))


def _tan(degree):
    return math.tan(_radians(degree))


def _polynomial(coefficients, indeterminate):
    total = coefficients[0]
    raised = 1
    for c in coefficients[1:]:
        raised *= indeterminate
        total += c * raised
    return total


def _obliquity(centuries):
    return _polynomial(COEFFICIENTS, centuries)


def _gregorian_year(days):
    ticks = min(int(math.floor(days) * _ticks.PER_DAY), _ticks.MAX_TICKS)
    return _ticks.from_ticks(ticks).year


def _reminder(divisor, dividend):
    whole = math.floor(divisor / dividend)
    return divisor - dividend * whole


def _normalize_longitude(longitude):
    longitude = _reminder(longitude, FULL_CIRCLE_OF_ARC)
    if longitude < 0:
        longitude += FULL_CIRCLE_OF_ARC
    return longitude


def as_day_fraction(longitude):
    return longitude / FULL_CIRCLE_OF_ARC


def _centuries_from_1900(year):
    july_1st = number_of_days(_ticks.date_to_ticks(year, 7, 1))
    return (july_1st - START_OF_1900_CENTURY) / DAYS_IN_UNIFORM_LENGTH_CENTURY


def _default_correction(year):
    january_1st = number_of_days(_ticks.date_to_ticks(year, 1, 1))
    x = TWELVE_HOURS + float(january_1st - START_OF_1810)
    return (math.pow(x, 2) / 41048480 - 15) / SECONDS_PER_DAY


def _ephemeris_correction(time):
    year = _gregorian_year(time)
    if year >= 2020:
        return _default_correction(year)
    if year >= 1988:
        return (year - 1933) / SECONDS_PER_DAY
    if year >= 1900:
        return _polynomial(COEFFICIENTS_1900_TO_1987, _centuries_from_1900(year))
    if year >= 1800:
        return _polynomial(COEFFICIENTS_1800_TO_1899, _centuries_from_1900(year))
    if year >= 1700:
        return _polynomial(COEFFICIENTS_1700_TO_1799, float(year - 1700)) / SECONDS_PER_DAY
    if year >= 1620:
        return _polynomial(COEFFICIENTS_1620_TO_1699, float(year - 1600)) / SECONDS_PER_DAY
    return _default_correction(year)


def julian_centuries(moment):
    dynamical = moment + _ephemeris_correction(moment)
    return (dynamical - NOON_2000_JAN_01) / DAYS_IN_UNIFORM_LENGTH_CENTURY


def _equation_of_time(time):
    centuries = julian_centuries(time)
    lam = _polynomial(LAMBDA_COEFFICIENTS, centuries)
    anomaly = _polynomial(ANOMALY_COEFFICIENTS, centuries)
    eccentricity = _polynomial(ECCENTRICITY_COEFFICIENTS, centuries)
    epsilon = _obliquity(centuries)
    tan_half_epsilon = _tan(epsilon / 2)
    y = tan_half_epsilon * tan_half_epsilon
    dividend = ((y * _sin(2 * lam))
                - (2 * eccentricity * _sin(anomaly))
                + (4 * eccentricity * y * _sin(anomaly) * _cos(2 * lam))
                - (0.5 * math.pow(y, 2) * _sin(4 * lam))
                - (1.25 * math.pow(eccentricity, 2) * _sin(2 * anomaly)))
    equation = dividend / (2 * math.pi)
    return math.copysign(min(abs(equation), TWELVE_HOURS), equation)


def _as_local_time(apparent_midday, longitude):
    universal = apparent_midday - as_day_fraction(longitude)
    return apparent_midday - _equation_of_time(universal)


def midday(date, longitude):
    return _as_local_time(date + TWELVE_HOURS, longitude) - as_day_fraction(longitude)


def _init_longitude(longitude):
    return _normalize_longitude(longitude + HALF_CIRCLE_OF_ARC) - HALF_CIRCLE_OF_ARC


def midday_at_persian_observation_site(date):
    return midday(date, _init_longitude(52.5))


def _sum_periodic_terms(centuries):
    total = 0.0
    for x, y, z in PERIODIC_TERMS:
        total += x * _sin(y + z * centuries)
    return total


def _aberration(centuries):
    return (0.0000974 * _cos(177.63 + (35999.01848 * centuries))) - 0.005575


def _nutation(centuries):
    a = _polynomial(COEFFICIENTS_A, centuries)
    b = _polynomial(COEFFICIENTS_B, centuries)
    return (-0.004778 * _sin(a)) - (0.0003667 * _sin(b))


def compute(time):
    centuries = julian_centuries(time)
    lam = 282.7771834 + (36000.76953744 * centuries) + (0.000005729577951308232 * _sum_periodic_terms(centuries))
    longitude = lam + _aberration(centuries) + _nutation(centuries)
    return _init_longitude(longitude)


def as_season(longitude):
    return longitude + FULL_CIRCLE_OF_ARC if longitude < 0 else longitude


def _estimate_prior(longitude, time):
    last = time - (MEAN_SPEED_OF_SUN * as_season(_init_longitude(compute(time) - longitude)))
    delta = _init_longitude(compute(last) - longitude)
    return min(time, last - (MEAN_SPEED_OF_SUN * delta))


def persian_new_year_on_or_before(number_of_days_):
    date = float(number_of_days_)
    approx = _estimate_prior(LONGITUDE_SPRING, midday_at_persian_observation_site(date))
    lower = int(math.floor(approx)) - 1
    upper = lower + 3
    day = lower
    while day != upper:
        longitude = compute(midday_at_persian_observation_site(float(day)))
        if LONGITUDE_SPRING <= longitude <= TWO_DEGREES_AFTER_SPRING:
            break
        day += 1
    return day - 1
