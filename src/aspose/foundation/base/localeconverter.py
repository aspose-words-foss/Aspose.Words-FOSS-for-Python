from aspose.foundation.base import language
from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
from aspose.foundation.collections.bidirectionalmaps.stringtointbidirectionalmap import StringToIntBidirectionalMap
from aspose.foundation.collections.auto.stringtointdictionary import StringToIntDictionary


def init_old_tag_to_code_dictionary_docx() -> StringToIntDictionary:
    old_tag_to_code_dictionary_docx = StringToIntDictionary(False)
    old_tag_to_code_dictionary_docx.add("ro-MO", int(language.Language.RomanianMoldova))
    old_tag_to_code_dictionary_docx.add("ru-MO", int(language.Language.RussianMoldova))
    return old_tag_to_code_dictionary_docx


def init_old_tag_to_code_dictionary_wml() -> StringToIntDictionary:
    old_tag_to_code_dictionary_wml = StringToIntDictionary(False)
    old_tag_to_code_dictionary_wml.add("RO-MO", int(language.Language.RomanianMoldova))
    old_tag_to_code_dictionary_wml.add("RU-MO", int(language.Language.RussianMoldova))
    return old_tag_to_code_dictionary_wml


__language_map_docx: StringToIntBidirectionalMap = StringToIntBidirectionalMap(False)
__language_map_wml: StringToIntBidirectionalMap = StringToIntBidirectionalMap(False)
__additional_language_map_wml: IntToObjDictionary[str] = IntToObjDictionary()
__old_tag_to_code_dictionary_docx: StringToIntDictionary = init_old_tag_to_code_dictionary_docx()
__old_tag_to_code_dictionary_wml: StringToIntDictionary = init_old_tag_to_code_dictionary_wml()
__docx_tags: list[str] = [
    'af', 'af-ZA', 'sq', 'sq-AL', 'gsw-FR', 'am-ET', 'ar', 'ar-DZ', 'ar-BH', 'ar-EG', 'ar-IQ',
    'ar-JO', 'ar-KW', 'ar-LB', 'ar-LY', 'ar-MA', 'ar-OM', 'ar-QA', 'ar-SA', 'ar-SY', 'ar-TN',
    'ar-AE', 'ar-YE', 'hy', 'hy-AM', 'as-IN', 'az', 'az-Cyrl-AZ', 'az-Latn-AZ', 'eu', 'eu-ES', 'be',
    'be-BY', 'bn-IN', 'bn-BD', 'bs-Cyrl-BA', 'bs-Latn-BA', 'br-FR', 'bg', 'bg-BG', 'my-MM', 'ca',
    'ca-ES', 'chr-US', 'zh-HK', 'zh-MO', 'zh-CN', 'zh-Hans', 'zh-SG', 'zh-TW', 'zh-Hant', 'hr',
    'hr-BA', 'hr-HR', 'cs', 'cs-CZ', 'da', 'da-DK', 'dv', 'dv-MV', 'nl', 'nl-NL', 'nl-BE', 'bin-NG',
    'en', 'en-AU', 'en-BZ', 'en-CA', 'en-029', 'en-HK', 'en-IN', 'en-ID', 'en-IE', 'en-JM', 'en-MY',
    'en-NZ', 'en-PH', 'en-SG', 'en-ZA', 'en-TT', 'en-GB', 'en-US', 'en-ZW', 'et', 'et-EE', 'fo',
    'fo-FO', 'fil-PH', 'fi', 'fi-FI', 'fr', 'fr-BE', 'fr-CM', 'fr-CA', 'fr-CD', 'fr-CI', 'fr-FR',
    'fr-HT', 'fr-LU', 'fr-ML', 'fr-MC', 'fr-MA', 'fr-RE', 'fr-SN', 'fr-CH', 'fr-WINDIES', 'fy-NL',
    'ff-NG', 'gd-GB', 'gl', 'gl-ES', 'ka', 'ka-GE', 'de', 'de-AT', 'de-DE', 'de-LI', 'de-LU',
    'de-CH', 'el', 'el-GR', 'gn-PY', 'gu', 'gu-IN', 'ha-Latn-NG', 'haw-US', 'he', 'he-IL', 'hi',
    'hi-IN', 'hu', 'hu-HU', 'ibb-NG', 'is', 'is-IS', 'ig-NG', 'id', 'id-ID', 'iu-Cans-CA',
    'iu-Latn-CA', 'ga-IE', 'it', 'it-IT', 'it-CH', 'ja', 'ja-JP', 'kn', 'kn-IN', 'kr-NG', 'ks-Deva',
    'ks-Arab', 'kk', 'kk-KZ', 'km-KH', 'sw', 'sw-KE', 'kok', 'kok-IN', 'ko', 'ko-KR', 'ky', 'ky-KG',
    'lo-LA', 'la-Latn', 'lv', 'lv-LV', 'lt', 'lt-LT', 'lb-LU', 'mk', 'mk-MK', 'ms', 'ms-MY',
    'ms-BN', 'ml-IN', 'mt-MT', 'mni-IN', 'mi-NZ', 'arn-CL', 'mr', 'mr-IN', 'moh-CA', 'mn', 'mn-MN',
    'mn-Mong-CN', 'ne-NP', 'ne-IN', 'no', 'nb-NO', 'nn-NO', 'or-IN', 'om-Ethi-ET', 'pap-AN',
    'ps-AF', 'fa', 'fa-IR', 'pl', 'pl-PL', 'pt', 'pt-BR', 'pt-PT', 'pa', 'pa-IN', 'pa-PK', 'quz-BO',
    'quz-EC', 'quz-PE', 'ro', 'ro-MD', 'ro-RO', 'rm-CH', 'ru', 'ru-MD', 'ru-RU', 'smn-FI', 'smj-NO',
    'smj-SE', 'se-FI', 'se-NO', 'se-SE', 'sms-FI', 'sma-NO', 'sma-SE', 'sa', 'sa-IN', 'nso-ZA',
    'sr', 'sr-Latn-RS', 'sr-Cyrl-BA', 'sr-Cyrl-CS', 'sr-Latn-BA', 'sr-Latn-CS', 'sd-Arab-PK',
    'sd-Deva-IN', 'si-LK', 'sk', 'sk-SK', 'sl', 'sl-SI', 'so-SO', 'hsb-DE', 'es', 'es-AR', 'es-BO',
    'es-CL', 'es-CO', 'es-CR', 'es-DO', 'es-EC', 'es-SV', 'es-GT', 'es-HN', 'es-MX', 'es-NI',
    'es-PA', 'es-PY', 'es-PE', 'es-PR', 'es-ES', 'es-ES_tradnl', 'es-UY', 'es-VE', 'st-ZA', 'sv',
    'sv-FI', 'sv-SE', 'syr', 'syr-SY', 'tg-Cyrl-TJ', 'tzm-Arab-MA', 'tzm-Latn-DZ', 'ta', 'ta-IN',
    'tt', 'tt-RU', 'te', 'te-IN', 'th', 'th-TH', 'bo-BT', 'bo-CN', 'ti-ER', 'ti-ET', 'ts-ZA',
    'tn-ZA', 'tr', 'tr-TR', 'tk-TM', 'uk', 'uk-UA', 'ur', 'ur-PK', 'ur-IN', 'uz', 'uz-Cyrl-UZ',
    'uz-Latn-UZ', 've-ZA', 'vi', 'vi-VN', 'cy-GB', 'xh-ZA', 'ii-CN', 'yi-Hebr', 'yo-NG', 'zu-ZA',
]
__docx_locales: list[int] = [
    54, 1078, 28, 1052, 1156, 1118, 1, 5121, 15361, 3073, 2049, 11265, 13313, 12289, 4097, 6145,
    8193, 16385, 1025, 10241, 7169, 14337, 9217, 43, 1067, 1101, 44, 2092, 1068, 45, 1069, 35, 1059,
    1093, 2117, 8218, 5146, 1150, 2, 1026, 1109, 3, 1027, 1116, 3076, 5124, 2052, 4, 4100, 1028,
    31748, 26, 4122, 1050, 5, 1029, 6, 1030, 101, 1125, 19, 1043, 2067, 1126, 9, 3081, 10249, 4105,
    9225, 15369, 16393, 14345, 6153, 8201, 17417, 5129, 13321, 18441, 7177, 11273, 2057, 1033,
    12297, 37, 1061, 56, 1080, 1124, 11, 1035, 12, 2060, 11276, 3084, 9228, 12300, 1036, 15372,
    5132, 13324, 6156, 14348, 8204, 10252, 4108, 7180, 1122, 1127, 1084, 86, 1110, 55, 1079, 7,
    3079, 1031, 5127, 4103, 2055, 8, 1032, 1140, 71, 1095, 1128, 1141, 13, 1037, 57, 1081, 14, 1038,
    1129, 15, 1039, 1136, 33, 1057, 1117, 2141, 2108, 16, 1040, 2064, 17, 1041, 75, 1099, 1137,
    2144, 1120, 63, 1087, 1107, 65, 1089, 87, 1111, 18, 1042, 64, 1088, 1108, 1142, 38, 1062, 39,
    1063, 1134, 47, 1071, 62, 1086, 2110, 1100, 1082, 1112, 1153, 1146, 78, 1102, 1148, 80, 1104,
    2128, 1121, 2145, 20, 1044, 2068, 1096, 1138, 1145, 1123, 41, 1065, 21, 1045, 22, 1046, 2070,
    70, 1094, 2118, 1131, 2155, 3179, 24, 2072, 1048, 1047, 25, 2073, 1049, 9275, 4155, 5179, 3131,
    1083, 2107, 8251, 6203, 7227, 79, 1103, 1132, 31770, 9242, 7194, 3098, 6170, 2074, 2137, 1113,
    1115, 27, 1051, 36, 1060, 1143, 1070, 10, 11274, 16394, 13322, 9226, 5130, 7178, 12298, 17418,
    4106, 18442, 2058, 19466, 6154, 15370, 10250, 20490, 3082, 1034, 14346, 8202, 1072, 29, 2077,
    1053, 90, 1114, 1064, 1119, 2143, 73, 1097, 68, 1092, 74, 1098, 30, 1054, 2129, 1105, 2163,
    1139, 1073, 1074, 31, 1055, 1090, 34, 1058, 32, 1056, 2080, 67, 2115, 1091, 1075, 42, 1066,
    1106, 1076, 1144, 1085, 1130, 1077,
]
__wml_tags: list[str] = [
    'AF', 'SQ', 'GSW-FR', 'AMH', 'AR-DZ', 'AR-BH', 'AR-EG', 'AR-IQ', 'AR-JO', 'AR-KW', 'AR-LB',
    'AR-LY', 'AR-MA', 'AR-OM', 'AR-QA', 'AR-SA', 'AR-SY', 'AR-TN', 'AR-AE', 'AR-YE', 'HY', 'AS',
    'AZ-CYR', 'AZ-LATIN', 'EU', 'BE', 'BN', '0845', '201A', '141A', 'BR-FR', 'BG', 'MY', 'CA',
    'CHR', 'ZH-HK', 'ZH-MO', 'ZH-CN', 'ZH-SG', 'ZH-TW', 'SH', 'HR', 'CS', 'DA', 'DIV', 'NL',
    'NL-BE', '0466', 'EN-AU', 'EN-BZ', 'EN-CA', 'EN-CARRIBEAN', 'EN-HK', 'EN-IN', 'EN-ID', 'EN-IE',
    'EN-JM', 'EN-MY', 'EN-NZ', 'EN-PH', 'EN-SG', 'EN-ZA', 'EN-TT', 'EN-GB', 'EN-US', 'EN-ZW', 'ET',
    'FO', '0464', 'FI', 'FR-BE', 'FR-CM', 'FR-CA', 'FR-CD', 'FR-CI', 'FR', 'FR-HT', 'FR-LU',
    'FR-ML', 'FR-MC', 'FR-MA', 'FR-RE', 'FR-SN', 'FR-CH', 'FR-WINDIES', 'FY', '0467', 'GD', 'GL',
    'GEO/KAT', 'DE-AT', 'DE', 'DE-LI', 'DE-LU', 'DE-CH', 'EL', 'GN', 'GU', 'HA', '0475', 'HE', 'HI',
    'HU', '0469', 'IS', '0470', 'IN', 'IKU', '085D', 'GA', 'IT', 'IT-CH', 'JA', 'KN', '0471',
    'KS-IN', 'KS', 'KZ', 'KHM', 'SW', 'KOK', 'KO', 'KY', 'LAO', 'LA', 'LV', 'LT', '046E', 'MK',
    'MS', 'MS-BN', 'ML', 'MT', 'MNI', '0481', '047A', 'MR', '047C', 'MN', 'MN-MN', 'NE', 'NE-IN',
    'NO-BOK', 'NO-NYN', 'OR', 'OM', '0479', '0463', 'FA', 'PL', 'PT-BR', 'PT', 'PA', '0846', '046B',
    '086B', '0C6B', 'RO-MD', 'RO', 'RM', 'RU-MD', 'RU', '243B', '103B', '143B', '0C3B', 'I-SAMI-NO',
    '083B', '203B', '183B', '1C3B', 'SA', '046C', '1C1A', 'SR-CYR', '181A', 'SR', '0859', 'SD',
    '045B', 'SK', 'SL', 'SO', 'SB', 'ES-AR', 'ES-BO', 'ES-CL', 'ES-CO', 'ES-CR', 'ES-DO', 'ES-EC',
    'ES-SV', 'ES-GT', 'ES-HN', 'ES-MX', 'ES-NI', 'ES-PA', 'ES-PY', 'ES-PE', 'ES-PR', 'ES',
    'ES-TRAD', 'ES-UY', 'ES-VE', 'SX', 'SV-FI', 'SV', 'SYR', 'TG', '045F', '085F', 'TA', 'TT', 'TE',
    'TH', '0851', 'BO', 'TI-ER', 'TI-ET', 'TS', 'TN', 'TR', 'TK', 'UK', 'ER', 'UZ-CYR', 'UZ', 'VEN',
    'VI', 'CY', 'XH', '0478', 'JI', 'YO', 'ZU',
]
__wml_locales: list[int] = [
    1078, 1052, 1156, 1118, 5121, 15361, 3073, 2049, 11265, 13313, 12289, 4097, 6145, 8193, 16385,
    1025, 10241, 7169, 14337, 9217, 1067, 1101, 2092, 1068, 1069, 1059, 1093, 2117, 8218, 5146,
    1150, 1026, 1109, 1027, 1116, 3076, 5124, 2052, 4100, 1028, 4122, 1050, 1029, 1030, 1125, 1043,
    2067, 1126, 3081, 10249, 4105, 9225, 15369, 16393, 14345, 6153, 8201, 17417, 5129, 13321, 18441,
    7177, 11273, 2057, 1033, 12297, 1061, 1080, 1124, 1035, 2060, 11276, 3084, 9228, 12300, 1036,
    15372, 5132, 13324, 6156, 14348, 8204, 10252, 4108, 7180, 1122, 1127, 1084, 1110, 1079, 3079,
    1031, 5127, 4103, 2055, 1032, 1140, 1095, 1128, 1141, 1037, 1081, 1038, 1129, 1039, 1136, 1057,
    1117, 2141, 2108, 1040, 2064, 1041, 1099, 1137, 2144, 1120, 1087, 1107, 1089, 1111, 1042, 1088,
    1108, 1142, 1062, 1063, 1134, 1071, 1086, 2110, 1100, 1082, 1112, 1153, 1146, 1102, 1148, 1104,
    2128, 1121, 2145, 1044, 2068, 1096, 1138, 1145, 1123, 1065, 1045, 1046, 2070, 1094, 2118, 1131,
    2155, 3179, 2072, 1048, 1047, 2073, 1049, 9275, 4155, 5179, 3131, 1083, 2107, 8251, 6203, 7227,
    1103, 1132, 7194, 3098, 6170, 2074, 2137, 1113, 1115, 1051, 1060, 1143, 1070, 11274, 16394,
    13322, 9226, 5130, 7178, 12298, 17418, 4106, 18442, 2058, 19466, 6154, 15370, 10250, 20490,
    3082, 1034, 14346, 8202, 1072, 2077, 1053, 1114, 1064, 1119, 2143, 1097, 1092, 1098, 1054, 2129,
    1105, 2163, 1139, 1073, 1074, 1055, 1090, 1058, 1056, 2115, 1091, 1075, 1066, 1106, 1076, 1144,
    1085, 1130, 1077,
]
__additional_wml_tags: list[str] = [
    'AF', 'SQ', 'AR-SA', 'HY', 'AZ-LATIN', 'EU', 'BE', 'BG', 'CA', 'HR', 'CS', 'DA', 'DIV', 'NL',
    'EN-US', 'ET', 'FO', 'FI', 'FR', 'GL', 'GEO/KAT', 'DE', 'EL', 'GU', 'HE', 'HI', 'HU', 'IS',
    'IN', 'IT', 'JA', 'KN', 'KZ', 'SW', 'KOK', 'KO', 'KY', 'LV', 'LT', 'MK', 'MS', 'MR', 'MN',
    'NO-BOK', 'FA', 'PL', 'PT-BR', 'PA', 'RO', 'RU', 'SA', 'SR', 'SK', 'SL', 'ES', 'SV', 'SYR',
    'TA', 'TT', 'TE', 'TH', 'TR', 'UK', 'ER', 'UZ', 'VI',
]
__additional_wml_locales: list[int] = [
    54, 28, 1, 43, 44, 45, 35, 2, 3, 26, 5, 6, 101, 19, 9, 37, 56, 11, 12, 86, 55, 7, 8, 71, 13, 57,
    14, 15, 33, 16, 17, 75, 63, 65, 87, 18, 64, 38, 39, 47, 62, 78, 80, 20, 41, 21, 22, 70, 24, 25,
    79, 31770, 27, 36, 10, 29, 90, 73, 68, 74, 30, 31, 34, 32, 67, 42,
]


def additional_language_to_map_wml(langCode: str, langId: int) -> None:
    __additional_language_map_wml.add(langId, langCode)


def docx_tag_to_locale(tag: str) -> int:
    return tag_to_locale(tag, __language_map_docx, __old_tag_to_code_dictionary_docx)


def locale_to_docx_tag(locale: int) -> str:
    return __language_map_docx.get_value(locale, "")


def locale_to_wml_tag(locale: int) -> str:
    code = __language_map_wml.try_get_value(locale)
    if code is None and __additional_language_map_wml.contains_key(locale):
        code = __additional_language_map_wml[locale]
    return "" if code is None else code


def tag_to_locale(
    tag: str, mainDictionary: StringToIntBidirectionalMap, oldTagToCodeDictionary: StringToIntDictionary
) -> int:
    code = mainDictionary.try_get_value(tag)
    if code != -2147483648:
        return code
    if oldTagToCodeDictionary.contains_key(tag):
        return oldTagToCodeDictionary[tag]
    return int(language.Language.InvariantCulture)


def wml_tag_to_locale(tag: str) -> int:
    return tag_to_locale(tag, __language_map_wml, __old_tag_to_code_dictionary_wml)


def _static_init() -> None:
    for i in range(len(__docx_tags)):
        __language_map_docx.add_entry(__docx_tags[i], __docx_locales[i])
    for i in range(len(__wml_tags)):
        __language_map_wml.add_entry(__wml_tags[i], __wml_locales[i])
    for i in range(len(__additional_wml_tags)):
        additional_language_to_map_wml(__additional_wml_tags[i], __additional_wml_locales[i])


_static_init()