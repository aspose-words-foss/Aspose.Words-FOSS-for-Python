from aspose.foundation.bidi.arabicshapejoiningtype import ArabicShapeJoiningType
from aspose.foundation.collections.auto.inttochardictionary import IntToCharDictionary
from aspose.foundation.bidi.letterform import LetterForm
from aspose.foundation.bidi.unicodecharacterdataresolver import get_unicode_general_category
from aspose.foundation.bidi.unicodegeneralcategory import UnicodeGeneralCategory

__char_forms: IntToCharDictionary = IntToCharDictionary()


def _static_init() -> None:
    __char_forms[0x30671] = '\uFB50'
    __char_forms[0x20671] = '\uFB51'
    __char_forms[0x3067B] = '\uFB52'
    __char_forms[0x2067B] = '\uFB53'
    __char_forms[0x0067B] = '\uFB54'
    __char_forms[0x1067B] = '\uFB55'
    __char_forms[0x3067E] = '\uFB56'
    __char_forms[0x2067E] = '\uFB57'
    __char_forms[0x0067E] = '\uFB58'
    __char_forms[0x1067E] = '\uFB59'
    __char_forms[0x30680] = '\uFB5A'
    __char_forms[0x20680] = '\uFB5B'
    __char_forms[0x00680] = '\uFB5C'
    __char_forms[0x10680] = '\uFB5D'
    __char_forms[0x3067A] = '\uFB5E'
    __char_forms[0x2067A] = '\uFB5F'
    __char_forms[0x0067A] = '\uFB60'
    __char_forms[0x1067A] = '\uFB61'
    __char_forms[0x3067F] = '\uFB62'
    __char_forms[0x2067F] = '\uFB63'
    __char_forms[0x0067F] = '\uFB64'
    __char_forms[0x1067F] = '\uFB65'
    __char_forms[0x30679] = '\uFB66'
    __char_forms[0x20679] = '\uFB67'
    __char_forms[0x00679] = '\uFB68'
    __char_forms[0x10679] = '\uFB69'
    __char_forms[0x306A4] = '\uFB6A'
    __char_forms[0x206A4] = '\uFB6B'
    __char_forms[0x006A4] = '\uFB6C'
    __char_forms[0x106A4] = '\uFB6D'
    __char_forms[0x306A6] = '\uFB6E'
    __char_forms[0x206A6] = '\uFB6F'
    __char_forms[0x006A6] = '\uFB70'
    __char_forms[0x106A6] = '\uFB71'
    __char_forms[0x30684] = '\uFB72'
    __char_forms[0x20684] = '\uFB73'
    __char_forms[0x00684] = '\uFB74'
    __char_forms[0x10684] = '\uFB75'
    __char_forms[0x30683] = '\uFB76'
    __char_forms[0x20683] = '\uFB77'
    __char_forms[0x00683] = '\uFB78'
    __char_forms[0x10683] = '\uFB79'
    __char_forms[0x30686] = '\uFB7A'
    __char_forms[0x20686] = '\uFB7B'
    __char_forms[0x00686] = '\uFB7C'
    __char_forms[0x10686] = '\uFB7D'
    __char_forms[0x30687] = '\uFB7E'
    __char_forms[0x20687] = '\uFB7F'
    __char_forms[0x00687] = '\uFB80'
    __char_forms[0x10687] = '\uFB81'
    __char_forms[0x3068D] = '\uFB82'
    __char_forms[0x2068D] = '\uFB83'
    __char_forms[0x3068C] = '\uFB84'
    __char_forms[0x2068C] = '\uFB85'
    __char_forms[0x3068E] = '\uFB86'
    __char_forms[0x2068E] = '\uFB87'
    __char_forms[0x30688] = '\uFB88'
    __char_forms[0x20688] = '\uFB89'
    __char_forms[0x30698] = '\uFB8A'
    __char_forms[0x20698] = '\uFB8B'
    __char_forms[0x30691] = '\uFB8C'
    __char_forms[0x20691] = '\uFB8D'
    __char_forms[0x306A9] = '\uFB8E'
    __char_forms[0x206A9] = '\uFB8F'
    __char_forms[0x006A9] = '\uFB90'
    __char_forms[0x106A9] = '\uFB91'
    __char_forms[0x306AF] = '\uFB92'
    __char_forms[0x206AF] = '\uFB93'
    __char_forms[0x006AF] = '\uFB94'
    __char_forms[0x106AF] = '\uFB95'
    __char_forms[0x306B3] = '\uFB96'
    __char_forms[0x206B3] = '\uFB97'
    __char_forms[0x006B3] = '\uFB98'
    __char_forms[0x106B3] = '\uFB99'
    __char_forms[0x306B1] = '\uFB9A'
    __char_forms[0x206B1] = '\uFB9B'
    __char_forms[0x006B1] = '\uFB9C'
    __char_forms[0x106B1] = '\uFB9D'
    __char_forms[0x306BA] = '\uFB9E'
    __char_forms[0x206BA] = '\uFB9F'
    __char_forms[0x306BB] = '\uFBA0'
    __char_forms[0x206BB] = '\uFBA1'
    __char_forms[0x006BB] = '\uFBA2'
    __char_forms[0x106BB] = '\uFBA3'
    __char_forms[0x306C0] = '\uFBA4'
    __char_forms[0x206C0] = '\uFBA5'
    __char_forms[0x306C1] = '\uFBA6'
    __char_forms[0x206C1] = '\uFBA7'
    __char_forms[0x006C1] = '\uFBA8'
    __char_forms[0x106C1] = '\uFBA9'
    __char_forms[0x306BE] = '\uFBAA'
    __char_forms[0x206BE] = '\uFBAB'
    __char_forms[0x006BE] = '\uFBAC'
    __char_forms[0x106BE] = '\uFBAD'
    __char_forms[0x306D2] = '\uFBAE'
    __char_forms[0x206D2] = '\uFBAF'
    __char_forms[0x306D3] = '\uFBB0'
    __char_forms[0x206D3] = '\uFBB1'
    __char_forms[0x306AD] = '\uFBD3'
    __char_forms[0x206AD] = '\uFBD4'
    __char_forms[0x006AD] = '\uFBD5'
    __char_forms[0x106AD] = '\uFBD6'
    __char_forms[0x306C7] = '\uFBD7'
    __char_forms[0x206C7] = '\uFBD8'
    __char_forms[0x306C6] = '\uFBD9'
    __char_forms[0x206C6] = '\uFBDA'
    __char_forms[0x306C8] = '\uFBDB'
    __char_forms[0x206C8] = '\uFBDC'
    __char_forms[0x30677] = '\uFBDD'
    __char_forms[0x306CB] = '\uFBDE'
    __char_forms[0x206CB] = '\uFBDF'
    __char_forms[0x306C5] = '\uFBE0'
    __char_forms[0x206C5] = '\uFBE1'
    __char_forms[0x306C9] = '\uFBE2'
    __char_forms[0x206C9] = '\uFBE3'
    __char_forms[0x306D0] = '\uFBE4'
    __char_forms[0x206D0] = '\uFBE5'
    __char_forms[0x006D0] = '\uFBE6'
    __char_forms[0x106D0] = '\uFBE7'
    __char_forms[0x00649] = '\uFBE8'
    __char_forms[0x10649] = '\uFBE9'
    __char_forms[0x306CC] = '\uFBFC'
    __char_forms[0x206CC] = '\uFBFD'
    __char_forms[0x006CC] = '\uFBFE'
    __char_forms[0x106CC] = '\uFBFF'
    __char_forms[0x30621] = '\uFE80'
    __char_forms[0x30622] = '\uFE81'
    __char_forms[0x20622] = '\uFE82'
    __char_forms[0x30623] = '\uFE83'
    __char_forms[0x20623] = '\uFE84'
    __char_forms[0x30624] = '\uFE85'
    __char_forms[0x20624] = '\uFE86'
    __char_forms[0x30625] = '\uFE87'
    __char_forms[0x20625] = '\uFE88'
    __char_forms[0x30626] = '\uFE89'
    __char_forms[0x20626] = '\uFE8A'
    __char_forms[0x00626] = '\uFE8B'
    __char_forms[0x10626] = '\uFE8C'
    __char_forms[0x30627] = '\uFE8D'
    __char_forms[0x20627] = '\uFE8E'
    __char_forms[0x30628] = '\uFE8F'
    __char_forms[0x20628] = '\uFE90'
    __char_forms[0x00628] = '\uFE91'
    __char_forms[0x10628] = '\uFE92'
    __char_forms[0x30629] = '\uFE93'
    __char_forms[0x20629] = '\uFE94'
    __char_forms[0x3062A] = '\uFE95'
    __char_forms[0x2062A] = '\uFE96'
    __char_forms[0x0062A] = '\uFE97'
    __char_forms[0x1062A] = '\uFE98'
    __char_forms[0x3062B] = '\uFE99'
    __char_forms[0x2062B] = '\uFE9A'
    __char_forms[0x0062B] = '\uFE9B'
    __char_forms[0x1062B] = '\uFE9C'
    __char_forms[0x3062C] = '\uFE9D'
    __char_forms[0x2062C] = '\uFE9E'
    __char_forms[0x0062C] = '\uFE9F'
    __char_forms[0x1062C] = '\uFEA0'
    __char_forms[0x3062D] = '\uFEA1'
    __char_forms[0x2062D] = '\uFEA2'
    __char_forms[0x0062D] = '\uFEA3'
    __char_forms[0x1062D] = '\uFEA4'
    __char_forms[0x3062E] = '\uFEA5'
    __char_forms[0x2062E] = '\uFEA6'
    __char_forms[0x0062E] = '\uFEA7'
    __char_forms[0x1062E] = '\uFEA8'
    __char_forms[0x3062F] = '\uFEA9'
    __char_forms[0x2062F] = '\uFEAA'
    __char_forms[0x30630] = '\uFEAB'
    __char_forms[0x20630] = '\uFEAC'
    __char_forms[0x30631] = '\uFEAD'
    __char_forms[0x20631] = '\uFEAE'
    __char_forms[0x30632] = '\uFEAF'
    __char_forms[0x20632] = '\uFEB0'
    __char_forms[0x30633] = '\uFEB1'
    __char_forms[0x20633] = '\uFEB2'
    __char_forms[0x00633] = '\uFEB3'
    __char_forms[0x10633] = '\uFEB4'
    __char_forms[0x30634] = '\uFEB5'
    __char_forms[0x20634] = '\uFEB6'
    __char_forms[0x00634] = '\uFEB7'
    __char_forms[0x10634] = '\uFEB8'
    __char_forms[0x30635] = '\uFEB9'
    __char_forms[0x20635] = '\uFEBA'
    __char_forms[0x00635] = '\uFEBB'
    __char_forms[0x10635] = '\uFEBC'
    __char_forms[0x30636] = '\uFEBD'
    __char_forms[0x20636] = '\uFEBE'
    __char_forms[0x00636] = '\uFEBF'
    __char_forms[0x10636] = '\uFEC0'
    __char_forms[0x30637] = '\uFEC1'
    __char_forms[0x20637] = '\uFEC2'
    __char_forms[0x00637] = '\uFEC3'
    __char_forms[0x10637] = '\uFEC4'
    __char_forms[0x30638] = '\uFEC5'
    __char_forms[0x20638] = '\uFEC6'
    __char_forms[0x00638] = '\uFEC7'
    __char_forms[0x10638] = '\uFEC8'
    __char_forms[0x30639] = '\uFEC9'
    __char_forms[0x20639] = '\uFECA'
    __char_forms[0x00639] = '\uFECB'
    __char_forms[0x10639] = '\uFECC'
    __char_forms[0x3063A] = '\uFECD'
    __char_forms[0x2063A] = '\uFECE'
    __char_forms[0x0063A] = '\uFECF'
    __char_forms[0x1063A] = '\uFED0'
    __char_forms[0x30641] = '\uFED1'
    __char_forms[0x20641] = '\uFED2'
    __char_forms[0x00641] = '\uFED3'
    __char_forms[0x10641] = '\uFED4'
    __char_forms[0x30642] = '\uFED5'
    __char_forms[0x20642] = '\uFED6'
    __char_forms[0x00642] = '\uFED7'
    __char_forms[0x10642] = '\uFED8'
    __char_forms[0x30643] = '\uFED9'
    __char_forms[0x20643] = '\uFEDA'
    __char_forms[0x00643] = '\uFEDB'
    __char_forms[0x10643] = '\uFEDC'
    __char_forms[0x30644] = '\uFEDD'
    __char_forms[0x20644] = '\uFEDE'
    __char_forms[0x00644] = '\uFEDF'
    __char_forms[0x10644] = '\uFEE0'
    __char_forms[0x30645] = '\uFEE1'
    __char_forms[0x20645] = '\uFEE2'
    __char_forms[0x00645] = '\uFEE3'
    __char_forms[0x10645] = '\uFEE4'
    __char_forms[0x30646] = '\uFEE5'
    __char_forms[0x20646] = '\uFEE6'
    __char_forms[0x00646] = '\uFEE7'
    __char_forms[0x10646] = '\uFEE8'
    __char_forms[0x30647] = '\uFEE9'
    __char_forms[0x20647] = '\uFEEA'
    __char_forms[0x00647] = '\uFEEB'
    __char_forms[0x10647] = '\uFEEC'
    __char_forms[0x30648] = '\uFEED'
    __char_forms[0x20648] = '\uFEEE'
    __char_forms[0x30649] = '\uFEEF'
    __char_forms[0x20649] = '\uFEF0'
    __char_forms[0x3064A] = '\uFEF1'
    __char_forms[0x2064A] = '\uFEF2'
    __char_forms[0x0064A] = '\uFEF3'
    __char_forms[0x1064A] = '\uFEF4'


def get_arabic_character_by_letter_form(ch: str, form: LetterForm) -> str:
    key = ord(ch) | (int(form) << 16)
    value = __char_forms[key]
    return ch if IntToCharDictionary.is_null_substitute(value) else value


def get_arabic_shape_joining_type(c: str) -> ArabicShapeJoiningType:
    code = ord(c)
    if 0x0600 <= code <= 0x0603:
        return ArabicShapeJoiningType.U
    if code == 0x0608:
        return ArabicShapeJoiningType.U
    if code == 0x060B:
        return ArabicShapeJoiningType.U
    if code == 0x0621:
        return ArabicShapeJoiningType.U
    if 0x0622 <= code <= 0x0625:
        return ArabicShapeJoiningType.R
    if code == 0x0626:
        return ArabicShapeJoiningType.D
    if code == 0x0627:
        return ArabicShapeJoiningType.R
    if code == 0x0628:
        return ArabicShapeJoiningType.D
    if code == 0x0629:
        return ArabicShapeJoiningType.R
    if 0x062A <= code <= 0x062E:
        return ArabicShapeJoiningType.D
    if 0x062F <= code <= 0x0632:
        return ArabicShapeJoiningType.R
    if 0x0633 <= code <= 0x063F:
        return ArabicShapeJoiningType.D
    if code == 0x0640:
        return ArabicShapeJoiningType.C
    if 0x0641 <= code <= 0x0647:
        return ArabicShapeJoiningType.D
    if code == 0x0648:
        return ArabicShapeJoiningType.R
    if 0x0649 <= code <= 0x064A:
        return ArabicShapeJoiningType.D
    if 0x066E <= code <= 0x066F:
        return ArabicShapeJoiningType.D
    if 0x0671 <= code <= 0x0673:
        return ArabicShapeJoiningType.R
    if code == 0x0674:
        return ArabicShapeJoiningType.U
    if 0x0675 <= code <= 0x0677:
        return ArabicShapeJoiningType.R
    if 0x0678 <= code <= 0x0687:
        return ArabicShapeJoiningType.D
    if 0x0688 <= code <= 0x0699:
        return ArabicShapeJoiningType.R
    if 0x069A <= code <= 0x06BF:
        return ArabicShapeJoiningType.D
    if code == 0x06C0:
        return ArabicShapeJoiningType.R
    if 0x06C1 <= code <= 0x06C2:
        return ArabicShapeJoiningType.D
    if 0x06C3 <= code <= 0x06CB:
        return ArabicShapeJoiningType.R
    if code == 0x06CC:
        return ArabicShapeJoiningType.D
    if code == 0x06CD:
        return ArabicShapeJoiningType.R
    if code == 0x06CE:
        return ArabicShapeJoiningType.D
    if code == 0x06CF:
        return ArabicShapeJoiningType.R
    if 0x06D0 <= code <= 0x06D1:
        return ArabicShapeJoiningType.D
    if 0x06D2 <= code <= 0x06D3:
        return ArabicShapeJoiningType.R
    if code == 0x06D5:
        return ArabicShapeJoiningType.R
    if code == 0x06DD:
        return ArabicShapeJoiningType.U
    if 0x06EE <= code <= 0x06EF:
        return ArabicShapeJoiningType.R
    if 0x06FA <= code <= 0x06FC:
        return ArabicShapeJoiningType.D
    if code == 0x06FF:
        return ArabicShapeJoiningType.D
    if code == 0x0710:
        return ArabicShapeJoiningType.R
    if 0x0712 <= code <= 0x0714:
        return ArabicShapeJoiningType.D
    if 0x0715 <= code <= 0x0719:
        return ArabicShapeJoiningType.R
    if 0x071A <= code <= 0x071D:
        return ArabicShapeJoiningType.D
    if code == 0x071E:
        return ArabicShapeJoiningType.R
    if 0x071F <= code <= 0x0727:
        return ArabicShapeJoiningType.D
    if code == 0x0728:
        return ArabicShapeJoiningType.R
    if code == 0x0729:
        return ArabicShapeJoiningType.D
    if code == 0x072A:
        return ArabicShapeJoiningType.R
    if code == 0x072B:
        return ArabicShapeJoiningType.D
    if code == 0x072C:
        return ArabicShapeJoiningType.R
    if 0x072D <= code <= 0x072E:
        return ArabicShapeJoiningType.D
    if code == 0x072F:
        return ArabicShapeJoiningType.R
    if code == 0x074D:
        return ArabicShapeJoiningType.R
    if 0x074E <= code <= 0x0758:
        return ArabicShapeJoiningType.D
    if 0x0759 <= code <= 0x075B:
        return ArabicShapeJoiningType.R
    if 0x075C <= code <= 0x076A:
        return ArabicShapeJoiningType.D
    if 0x076B <= code <= 0x076C:
        return ArabicShapeJoiningType.R
    if 0x076D <= code <= 0x0770:
        return ArabicShapeJoiningType.D
    if code == 0x0771:
        return ArabicShapeJoiningType.R
    if code == 0x0772:
        return ArabicShapeJoiningType.D
    if 0x0773 <= code <= 0x0774:
        return ArabicShapeJoiningType.R
    if 0x0775 <= code <= 0x0777:
        return ArabicShapeJoiningType.D
    if 0x0778 <= code <= 0x0779:
        return ArabicShapeJoiningType.R
    if 0x077A <= code <= 0x077F:
        return ArabicShapeJoiningType.D
    if 0x07CA <= code <= 0x07EA:
        return ArabicShapeJoiningType.D
    if code == 0x07FA:
        return ArabicShapeJoiningType.C
    if code == 0x200D:
        return ArabicShapeJoiningType.C
    ugc = get_unicode_general_category(c)
    if (
        ugc == UnicodeGeneralCategory.Mn
        or ugc == UnicodeGeneralCategory.Me
        or ugc == UnicodeGeneralCategory.Cf
    ):
        return ArabicShapeJoiningType.T
    return ArabicShapeJoiningType.U


_static_init()