from __future__ import annotations
from aspose.foundation.bidi.unicodecharactercomposemap_partial_part_1 import UnicodeCharacterComposeMap_partial_part_1
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.inttochardictionary import IntToCharDictionary
    from aspose.foundation.collections.auto.stringtochardictionary import StringToCharDictionary
else:
    IntToCharDictionary = _lazy_import(globals(), 'IntToCharDictionary', 'aspose.foundation.collections.auto.inttochardictionary', 'IntToCharDictionary')
    StringToCharDictionary = _lazy_import(globals(), 'StringToCharDictionary', 'aspose.foundation.collections.auto.stringtochardictionary', 'StringToCharDictionary')


class UnicodeCharacterComposeMap(UnicodeCharacterComposeMap_partial_part_1):
    __keys_00_a_0: str = (
    ' \t ̈\ta\t ̄\t2\t3\t ́\tμ\t ̧\t1\to\t1⁄4\t1⁄2\t3⁄4\tÀ\tÁ\tÂ\tÃ\tÄ\tÅ\tÇ\tÈ\tÉ\tÊ\tË'
    '\tÌ\tÍ\tÎ\tÏ\tÑ\tÒ\tÓ\tÔ\tÕ\tÖ\tÙ\tÚ\tÛ\tÜ\tÝ\tà\tá\tâ\tã\tä\tå\tç\tè\t'
)
    __values_00_a_0: str = '\xa0¨ª¯²³´µ¸¹º¼½¾ÀÁÂÃÄÅÇÈÉÊËÌÍÎÏÑÒÓÔÕÖÙÚÛÜÝàáâãäåçè'
    __keys_00_e_9: str = (
    'é\tê\të\tì\tí\tî\tï\tñ\tò\tó\tô\tõ\tö\tù\tú\tû\tü\tý\tÿ\tĀ\tā\tĂ\tă\tĄ'
    '\tą\tĆ\tć\tĈ\tĉ\tĊ\tċ\tČ\tč\tĎ\tď\tĒ\tē\tĔ\tĕ\tĖ\tė\tĘ\tę\tĚ\tě\tĜ\tĝ\t'
    'Ğ\t'
)
    __values_00_e_9: str = 'éêëìíîïñòóôõöùúûüýÿĀāĂăĄąĆćĈĉĊċČčĎďĒēĔĕĖėĘęĚěĜĝĞ'
    __keys_011_f: str = (
    'ğ\tĠ\tġ\tĢ\tģ\tĤ\tĥ\tĨ\tĩ\tĪ\tī\tĬ\tĭ\tĮ\tį\tİ\tIJ\tij\tĴ\tĵ\tĶ\tķ\tĹ\tĺ'
    '\tĻ\tļ\tĽ\tľ\tL·\tl·\tŃ\tń\tŅ\tņ\tŇ\tň\tʼn\tŌ\tō\tŎ\tŏ\tŐ\tő\tŔ\tŕ\tŖ\tŗ\t'
    'Ř\t'
)
    __values_011_f: str = 'ğĠġĢģĤĥĨĩĪīĬĭĮįİĲĳĴĵĶķĹĺĻļĽľĿŀŃńŅņŇňŉŌōŎŏŐőŔŕŖŗŘ'
    __keys_0159: str = (
    'ř\tŚ\tś\tŜ\tŝ\tŞ\tş\tŠ\tš\tŢ\tţ\tŤ\tť\tŨ\tũ\tŪ\tū\tŬ\tŭ\tŮ\tů\tŰ\tű\tŲ'
    '\tų\tŴ\tŵ\tŶ\tŷ\tŸ\tŹ\tź\tŻ\tż\tŽ\tž\ts\tƠ\tơ\tƯ\tư\tDŽ\tDž\tdž\tLJ\tLj\tlj\tN'
    'J\t'
)
    __values_0159: str = 'řŚśŜŝŞşŠšŢţŤťŨũŪūŬŭŮůŰűŲųŴŵŶŷŸŹźŻżŽžſƠơƯưǄǅǆǇǈǉǊ'
    __keys_01_cb: str = (
    'Nj\tnj\tǍ\tǎ\tǏ\tǐ\tǑ\tǒ\tǓ\tǔ\tǕ\tǖ\tǗ\tǘ\tǙ\tǚ\tǛ\tǜ\tǞ\tǟ\tǠ\tǡ\tǢ\tǣ'
    '\tǦ\tǧ\tǨ\tǩ\tǪ\tǫ\tǬ\tǭ\tǮ\tǯ\tǰ\tDZ\tDz\tdz\tǴ\tǵ\tǸ\tǹ\tǺ\tǻ\tǼ\tǽ\tǾ\t'
    'ǿ\t'
)
    __values_01_cb: str = 'ǋǌǍǎǏǐǑǒǓǔǕǖǗǘǙǚǛǜǞǟǠǡǢǣǦǧǨǩǪǫǬǭǮǯǰǱǲǳǴǵǸǹǺǻǼǽǾǿ'
    __keys_0200: str = (
    'Ȁ\tȁ\tȂ\tȃ\tȄ\tȅ\tȆ\tȇ\tȈ\tȉ\tȊ\tȋ\tȌ\tȍ\tȎ\tȏ\tȐ\tȑ\tȒ\tȓ\tȔ\tȕ\tȖ\tȗ'
    '\tȘ\tș\tȚ\tț\tȞ\tȟ\tȦ\tȧ\tȨ\tȩ\tȪ\tȫ\tȬ\tȭ\tȮ\tȯ\tȰ\tȱ\tȲ\tȳ\th\tɦ\tj\tr\t'
)
    __values_0200: str = 'ȀȁȂȃȄȅȆȇȈȉȊȋȌȍȎȏȐȑȒȓȔȕȖȗȘșȚțȞȟȦȧȨȩȪȫȬȭȮȯȰȱȲȳʰʱʲʳ'
    __keys_02_b_4: str = (
    'ɹ\tɻ\tʁ\tw\ty\t ̆\t ̇\t ̊\t ̨\t ̃\t ̋\tɣ\tl\ts\tx\tʕ\t̀\t́\t̓\ẗ́\tʹ\t ͅ\t;\t ́\t΅\tΆ\t·\tΈ'
    '\tΉ\tΊ\tΌ\tΎ\tΏ\tΐ\tΪ\tΫ\tά\tέ\tή\tί\tΰ\tϊ\tϋ\tό\tύ\tώ\tβ\tθ\t'
)
    __values_02_b_4: str = 'ʴʵʶʷʸ˘˙˚˛˜˝ˠˡˢˣˤ̀́̓̈́ʹͺ;΄΅Ά·ΈΉΊΌΎΏΐΪΫάέήίΰϊϋόύώϐϑ'
    __keys_03_d_2: str = (
    'Υ\tϓ\tϔ\tφ\tπ\tκ\tρ\tς\tΘ\tε\tΣ\tЀ\tЁ\tЃ\tЇ\tЌ\tЍ\tЎ\tЙ\tй\tѐ\tё\tѓ\tї\tќ\tѝ'
    '\tў\tѶ\tѷ\tӁ\tӂ\tӐ\tӑ\tӒ\tӓ\tӖ\tӗ\tӚ\tӛ\tӜ\tӝ\tӞ\tӟ\tӢ\tӣ\tӤ\tӥ\tӦ\t'
)
    __values_03_d_2: str = 'ϒϓϔϕϖϰϱϲϴϵϹЀЁЃЇЌЍЎЙйѐёѓїќѝўѶѷӁӂӐӑӒӓӖӗӚӛӜӝӞӟӢӣӤӥӦ'
    __keys_04_e_7: str = (
    'ӧ\tӪ\tӫ\tӬ\tӭ\tӮ\tӯ\tӰ\tӱ\tӲ\tӳ\tӴ\tӵ\tӸ\tӹ\tեւ\tآ\tأ\tؤ\tإ\tئ\tاٴ\tوٴ\tۇٴ'
    '\tيٴ\tۀ\tۂ\tۓ\tऩ\tऱ\tऴ\tো\tৌ\tୈ\tୋ\tୌ\tஔ\tொ\tோ\tௌ\tై\tೀ\tೇ\tೈ\tೊ\tೋ\tൊ\t'
    'ോ\t'
)
    __values_04_e_7: str = 'ӧӪӫӬӭӮӯӰӱӲӳӴӵӸӹևآأؤإئٵٶٷٸۀۂۓऩऱऴোৌୈୋୌஔொோௌైೀೇೈೊೋൊോ'
    __keys_0_d_4_c: str = (
    'ൌ\tේ\tො\tෝ\tෞ\tํา\tໍາ\tຫນ\tຫມ\t་\tཱི\tཱུ\tྲཱྀ\tླཱྀ\tཱྀ\tဦ\tნ\tᬆ\tᬈ\tᬊ\tᬌ\tᬎ\tᬒ\tᬻ\t'
    'ᬽ\tᭀ\tᭁ\tᭃ\tA\tÆ\tB\tD\tE\tƎ\tG\tH\tI\tJ\tK\tL\tM\tN\tO\tȢ\tP\tR\tT\tU\t'
)
    __values_0_d_4_c: str = 'ൌේොෝෞำຳໜໝ༌ཱཱིུཷཹཱྀဦჼᬆᬈᬊᬌᬎᬒᬻᬽᭀᭁᭃᴬᴭᴮᴰᴱᴲᴳᴴᴵᴶᴷᴸᴹᴺᴼᴽᴾᴿᵀᵁ'
    __keys_1_d_42: str = (
    'W\ta\tɐ\tɑ\tᴂ\tb\td\te\tə\tɛ\tɜ\tg\tk\tm\tŋ\to\tɔ\tᴖ\tᴗ\tp\tt\tu\tᴝ\tɯ\tv\tᴥ\tβ\tγ\tδ\tφ\tχ\ti'
    '\tr\tu\tv\tβ\tγ\tρ\tφ\tχ\tн\tɒ\tc\tɕ\tð\tɜ\tf\tɟ\t'
)
    __values_1_d_42: str = 'ᵂᵃᵄᵅᵆᵇᵈᵉᵊᵋᵌᵍᵏᵐᵑᵒᵓᵔᵕᵖᵗᵘᵙᵚᵛᵜᵝᵞᵟᵠᵡᵢᵣᵤᵥᵦᵧᵨᵩᵪᵸᶛᶜᶝᶞᶟᶠᶡ'
    __keys_1_da_2: str = (
    'ɡ\tɥ\tɨ\tɩ\tɪ\tᵻ\tʝ\tɭ\tᶅ\tʟ\tɱ\tɰ\tɲ\tɳ\tɴ\tɵ\tɸ\tʂ\tʃ\tƫ\tʉ\tʊ\tᴜ\tʋ\tʌ\tz\tʐ\tʑ\tʒ\tθ\tḀ\t'
    'ḁ\tḂ\tḃ\tḄ\tḅ\tḆ\tḇ\tḈ\tḉ\tḊ\tḋ\tḌ\tḍ\tḎ\tḏ\tḐ\tḑ\t'
)
    __values_1_da_2: str = 'ᶢᶣᶤᶥᶦᶧᶨᶩᶪᶫᶬᶭᶮᶯᶰᶱᶲᶳᶴᶵᶶᶷᶸᶹᶺᶻᶼᶽᶾᶿḀḁḂḃḄḅḆḇḈḉḊḋḌḍḎḏḐḑ'
    __keys_1_e_12: str = (
    'Ḓ\tḓ\tḔ\tḕ\tḖ\tḗ\tḘ\tḙ\tḚ\tḛ\tḜ\tḝ\tḞ\tḟ\tḠ\tḡ\tḢ\tḣ\tḤ\tḥ\tḦ\tḧ\tḨ\tḩ'
    '\tḪ\tḫ\tḬ\tḭ\tḮ\tḯ\tḰ\tḱ\tḲ\tḳ\tḴ\tḵ\tḶ\tḷ\tḸ\tḹ\tḺ\tḻ\tḼ\tḽ\tḾ\tḿ\tṀ\t'
    'ṁ\t'
)
    __values_1_e_12: str = 'ḒḓḔḕḖḗḘḙḚḛḜḝḞḟḠḡḢḣḤḥḦḧḨḩḪḫḬḭḮḯḰḱḲḳḴḵḶḷḸḹḺḻḼḽḾḿṀṁ'
    __keys_1_e_42: str = (
    'Ṃ\tṃ\tṄ\tṅ\tṆ\tṇ\tṈ\tṉ\tṊ\tṋ\tṌ\tṍ\tṎ\tṏ\tṐ\tṑ\tṒ\tṓ\tṔ\tṕ\tṖ\tṗ\tṘ\tṙ'
    '\tṚ\tṛ\tṜ\tṝ\tṞ\tṟ\tṠ\tṡ\tṢ\tṣ\tṤ\tṥ\tṦ\tṧ\tṨ\tṩ\tṪ\tṫ\tṬ\tṭ\tṮ\tṯ\tṰ\t'
    'ṱ\t'
)
    __values_1_e_42: str = 'ṂṃṄṅṆṇṈṉṊṋṌṍṎṏṐṑṒṓṔṕṖṗṘṙṚṛṜṝṞṟṠṡṢṣṤṥṦṧṨṩṪṫṬṭṮṯṰṱ'
    __keys_1_e_72: str = (
    'Ṳ\tṳ\tṴ\tṵ\tṶ\tṷ\tṸ\tṹ\tṺ\tṻ\tṼ\tṽ\tṾ\tṿ\tẀ\tẁ\tẂ\tẃ\tẄ\tẅ\tẆ\tẇ\tẈ\tẉ'
    '\tẊ\tẋ\tẌ\tẍ\tẎ\tẏ\tẐ\tẑ\tẒ\tẓ\tẔ\tẕ\tẖ\tẗ\tẘ\tẙ\taʾ\tẛ\tẠ\tạ\tẢ\tả\tẤ\t'
    'ấ\t'
)
    __values_1_e_72: str = 'ṲṳṴṵṶṷṸṹṺṻṼṽṾṿẀẁẂẃẄẅẆẇẈẉẊẋẌẍẎẏẐẑẒẓẔẕẖẗẘẙẚẛẠạẢảẤấ'
    __keys_1_ea_6: str = (
    'Ầ\tầ\tẨ\tẩ\tẪ\tẫ\tẬ\tậ\tẮ\tắ\tẰ\tằ\tẲ\tẳ\tẴ\tẵ\tẶ\tặ\tẸ\tẹ\tẺ\tẻ\tẼ\tẽ'
    '\tẾ\tế\tỀ\tề\tỂ\tể\tỄ\tễ\tỆ\tệ\tỈ\tỉ\tỊ\tị\tỌ\tọ\tỎ\tỏ\tỐ\tố\tỒ\tồ\tỔ\t'
    'ổ\t'
)
    __values_1_ea_6: str = 'ẦầẨẩẪẫẬậẮắẰằẲẳẴẵẶặẸẹẺẻẼẽẾếỀềỂểỄễỆệỈỉỊịỌọỎỏỐốỒồỔổ'
    __keys_1_ed_6: str = (
    'Ỗ\tỗ\tỘ\tộ\tỚ\tớ\tỜ\tờ\tỞ\tở\tỠ\tỡ\tỢ\tợ\tỤ\tụ\tỦ\tủ\tỨ\tứ\tỪ\từ\tỬ\tử'
    '\tỮ\tữ\tỰ\tự\tỲ\tỳ\tỴ\tỵ\tỶ\tỷ\tỸ\tỹ\tἀ\tἁ\tἂ\tἃ\tἄ\tἅ\tἆ\tἇ\tἈ\tἉ\tἊ\t'
    'Ἃ\t'
)
    __values_1_ed_6: str = 'ỖỗỘộỚớỜờỞởỠỡỢợỤụỦủỨứỪừỬửỮữỰựỲỳỴỵỶỷỸỹἀἁἂἃἄἅἆἇἈἉἊἋ'
    __keys_1_f_0_c: str = (
    'Ἄ\tἍ\tἎ\tἏ\tἐ\tἑ\tἒ\tἓ\tἔ\tἕ\tἘ\tἙ\tἚ\tἛ\tἜ\tἝ\tἠ\tἡ\tἢ\tἣ\tἤ\tἥ\tἦ\tἧ'
    '\tἨ\tἩ\tἪ\tἫ\tἬ\tἭ\tἮ\tἯ\tἰ\tἱ\tἲ\tἳ\tἴ\tἵ\tἶ\tἷ\tἸ\tἹ\tἺ\tἻ\tἼ\tἽ\tἾ\t'
    'Ἷ\t'
)
    __values_1_f_0_c: str = 'ἌἍἎἏἐἑἒἓἔἕἘἙἚἛἜἝἠἡἢἣἤἥἦἧἨἩἪἫἬἭἮἯἰἱἲἳἴἵἶἷἸἹἺἻἼἽἾἿ'
    __keys_1_f_40: str = (
    'ὀ\tὁ\tὂ\tὃ\tὄ\tὅ\tὈ\tὉ\tὊ\tὋ\tὌ\tὍ\tὐ\tὑ\tὒ\tὓ\tὔ\tὕ\tὖ\tὗ\tὙ\tὛ\tὝ\tὟ'
    '\tὠ\tὡ\tὢ\tὣ\tὤ\tὥ\tὦ\tὧ\tὨ\tὩ\tὪ\tὫ\tὬ\tὭ\tὮ\tὯ\tὰ\tά\tὲ\tέ\tὴ\tή\tὶ\tί\t'
)
    __values_1_f_40: str = 'ὀὁὂὃὄὅὈὉὊὋὌὍὐὑὒὓὔὕὖὗὙὛὝὟὠὡὢὣὤὥὦὧὨὩὪὫὬὭὮὯὰάὲέὴήὶί'
    __keys_1_f_78: str = (
    'ὸ\tό\tὺ\tύ\tὼ\tώ\tᾀ\tᾁ\tᾂ\tᾃ\tᾄ\tᾅ\tᾆ\tᾇ\tᾈ\tᾉ\tᾊ\tᾋ\tᾌ\tᾍ\tᾎ\tᾏ\tᾐ\tᾑ\tᾒ'
    '\tᾓ\tᾔ\tᾕ\tᾖ\tᾗ\tᾘ\tᾙ\tᾚ\tᾛ\tᾜ\tᾝ\tᾞ\tᾟ\tᾠ\tᾡ\tᾢ\tᾣ\tᾤ\tᾥ\tᾦ\tᾧ\tᾨ\tᾩ\t'
)
    __values_1_f_78: str = 'ὸόὺύὼώᾀᾁᾂᾃᾄᾅᾆᾇᾈᾉᾊᾋᾌᾍᾎᾏᾐᾑᾒᾓᾔᾕᾖᾗᾘᾙᾚᾛᾜᾝᾞᾟᾠᾡᾢᾣᾤᾥᾦᾧᾨᾩ'
    __keys_1_faa: str = (
    'ᾪ\tᾫ\tᾬ\tᾭ\tᾮ\tᾯ\tᾰ\tᾱ\tᾲ\tᾳ\tᾴ\tᾶ\tᾷ\tᾸ\tᾹ\tᾺ\tΆ\tᾼ\t ̓\tι\t ̓\t ͂\t῁\tῂ\t'
    'ῃ\tῄ\tῆ\tῇ\tῈ\tΈ\tῊ\tΉ\tῌ\t῍\t῎\t῏\tῐ\tῑ\tῒ\tΐ\tῖ\tῗ\tῘ\tῙ\tῚ\tΊ\t῝\t῞\t'
)
    __values_1_faa: str = 'ᾪᾫᾬᾭᾮᾯᾰᾱᾲᾳᾴᾶᾷᾸᾹᾺΆᾼ᾽ι᾿῀῁ῂῃῄῆῇῈΈῊΉῌ῍῎῏ῐῑῒΐῖῗῘῙῚΊ῝῞'
    __keys_1_fdf: str = (
    '῟\tῠ\tῡ\tῢ\tΰ\tῤ\tῥ\tῦ\tῧ\tῨ\tῩ\tῪ\tΎ\tῬ\t῭\t΅\t`\tῲ\tῳ\tῴ\tῶ\tῷ\tῸ\tΌ\tῺ'
    '\tΏ\tῼ\t´\t ̔\t\u2002\t\u2003\t \t \t \t \t \t \t \t \t \t‐\t ̳\t.\t..\t...\t \t′′\t′′′\t'
)
    __values_1_fdf: str = (
    '῟ῠῡῢΰῤῥῦῧῨῩῪΎῬ῭΅`ῲῳῴῶῷῸΌῺΏῼ´῾\u2000\u2001\u2002\u2003\u2004\u2005\u2006\u2007\u2008\u2009'
    '\u200a‑‗․‥…\u202f″‴'
)
    __keys_2036: str = (
    '‵‵\t‵‵‵\t!!\t ̅\t??\t?!\t!?\t′′′′\t \t0\ti\t4\t5\t6\t7\t8\t9\t+\t−\t=\t(\t)\tn\t0\t1\t2\t3\t4'
    '\t5\t6\t7\t8\t9\t+\t−\t=\t(\t)\ta\te\to\tx\tə\tRs\ta/c\ta/s\tC\t°C\t'
)
    __values_2036: str = '‶‷‼‾⁇⁈⁉⁗\u205f⁰ⁱ⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾ⁿ₀₁₂₃₄₅₆₇₈₉₊₋₌₍₎ₐₑₒₓₔ₨℀℁ℂ℃'
    __keys_2105: str = (
    'c/o\tc/u\tƐ\t°F\tg\tH\tH\tH\th\tħ\tI\tI\tL\tl\tN\tNo\tP\tQ\tR\tR\tR\tSM\tTEL\tTM\tZ\tΩ\tZ\tK\t'
    'Å\tB\tC\te\tE\tF\tM\to\tא\tב\tג\tד\ti\tFAX\tπ\tγ\tΓ\tΠ\t∑\tD\t'
)
    __values_2105: str = '℅℆ℇ℉ℊℋℌℍℎℏℐℑℒℓℕ№ℙℚℛℜℝ℠℡™ℤΩℨKÅℬℭℯℰℱℳℴℵℶℷℸℹ℻ℼℽℾℿ⅀ⅅ'
    __keys_2146: str = (
    'd\te\ti\tj\t1⁄3\t2⁄3\t1⁄5\t2⁄5\t3⁄5\t4⁄5\t1⁄6\t5⁄6\t1⁄8\t3⁄8\t5⁄8\t7⁄8\t1⁄\tI\tII\tIII\tIV\tV'
    '\tVI\tVII\tVIII\tIX\tX\tXI\tXII\tL\tC\tD\tM\ti\tii\tiii\tiv\tv\tvi\tvii\tviii\tix\tx\txi\txii'
    '\tl\tc\td\t'
)
    __values_2146: str = 'ⅆⅇⅈⅉ⅓⅔⅕⅖⅗⅘⅙⅚⅛⅜⅝⅞⅟ⅠⅡⅢⅣⅤⅥⅦⅧⅨⅩⅪⅫⅬⅭⅮⅯⅰⅱⅲⅳⅴⅵⅶⅷⅸⅹⅺⅻⅼⅽⅾ'
    __keys_217_f: str = (
    'm\t↚\t↛\t↮\t⇍\t⇎\t⇏\t∄\t∉\t∌\t∤\t∦\t∫∫\t∫∫∫\t∮∮\t∮∮∮\t≁\t≄\t≇\t≉\t≠\t≢\t≭\t≮'
    '\t≯\t≰\t≱\t≴\t≵\t≸\t≹\t⊀\t⊁\t⊄\t⊅\t⊈\t⊉\t⊬\t⊭\t⊮\t⊯\t⋠\t⋡\t⋢\t⋣\t⋪\t⋫\t'
    '⋬\t'
)
    __values_217_f: str = 'ⅿ↚↛↮⇍⇎⇏∄∉∌∤∦∬∭∯∰≁≄≇≉≠≢≭≮≯≰≱≴≵≸≹⊀⊁⊄⊅⊈⊉⊬⊭⊮⊯⋠⋡⋢⋣⋪⋫⋬'
    __keys_22_ed: str = (
    '⋭\t〈\t〉\t1\t2\t3\t4\t5\t6\t7\t8\t9\t10\t11\t12\t13\t14\t15\t16\t17\t18\t19\t20\t(1)\t(2)\t(3)'
    '\t(4)\t(5)\t(6)\t(7)\t(8)\t(9)\t(10)\t(11)\t(12)\t(13)\t(14)\t(15)\t(16)\t(17)\t(18)\t(19)\t(2'
    '0)\t1.\t2.\t3.\t4.\t5.\t'
)
    __values_22_ed: str = '⋭〈〉①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳⑴⑵⑶⑷⑸⑹⑺⑻⑼⑽⑾⑿⒀⒁⒂⒃⒄⒅⒆⒇⒈⒉⒊⒋⒌'
    __keys_248_d: str = (
    '6.\t7.\t8.\t9.\t10.\t11.\t12.\t13.\t14.\t15.\t16.\t17.\t18.\t19.\t20.\t(a)\t(b)\t(c)\t(d)\t(e)'
    '\t(f)\t(g)\t(h)\t(i)\t(j)\t(k)\t(l)\t(m)\t(n)\t(o)\t(p)\t(q)\t(r)\t(s)\t(t)\t(u)\t(v)\t(w)\t(x'
    ')\t(y)\t(z)\tA\tB\tC\tD\tE\tF\tG\t'
)
    __values_248_d: str = '⒍⒎⒏⒐⒑⒒⒓⒔⒕⒖⒗⒘⒙⒚⒛⒜⒝⒞⒟⒠⒡⒢⒣⒤⒥⒦⒧⒨⒩⒪⒫⒬⒭⒮⒯⒰⒱⒲⒳⒴⒵ⒶⒷⒸⒹⒺⒻⒼ'
    __keys_24_bd: str = (
    'H\tI\tJ\tK\tL\tM\tN\tO\tP\tQ\tR\tS\tT\tU\tV\tW\tX\tY\tZ\ta\tb\tc\td\te\tf\tg\th\ti\tj\tk\tl\tm'
    '\tn\to\tp\tq\tr\ts\tt\tu\tv\tw\tx\ty\tz\t0\t∫∫∫∫\t::=\t'
)
    __values_24_bd: str = 'ⒽⒾⒿⓀⓁⓂⓃⓄⓅⓆⓇⓈⓉⓊⓋⓌⓍⓎⓏⓐⓑⓒⓓⓔⓕⓖⓗⓘⓙⓚⓛⓜⓝⓞⓟⓠⓡⓢⓣⓤⓥⓦⓧⓨⓩ⓪⨌⩴'
    __keys_2_a_75: str = (
    '==\t===\t⫝̸\tj\tV\tⵡ\t母\t龟\t一\t丨\t丶\t丿\t乙\t亅\t二\t亠\t人\t儿\t入\t八\t冂\t冖\t冫\t几\t凵\t刀\t力\t勹\t匕\t匚\t'
    '匸\t十\t卜\t卩\t厂\t厶\t又\t口\t囗\t土\t士\t夂\t夊\t夕\t大\t女\t子\t宀\t'
)
    __values_2_a_75: str = '⩵⩶⫝̸ⱼⱽⵯ⺟⻳⼀⼁⼂⼃⼄⼅⼆⼇⼈⼉⼊⼋⼌⼍⼎⼏⼐⼑⼒⼓⼔⼕⼖⼗⼘⼙⼚⼛⼜⼝⼞⼟⼠⼡⼢⼣⼤⼥⼦⼧'
    __keys_2_f_28: str = (
    '寸\t小\t尢\t尸\t屮\t山\t巛\t工\t己\t巾\t干\t幺\t广\t廴\t廾\t弋\t弓\t彐\t彡\t彳\t心\t戈\t戶\t手\t支\t攴\t文\t斗\t斤\t方\t无\t日'
    '\t曰\t月\t木\t欠\t止\t歹\t殳\t毋\t比\t毛\t氏\t气\t水\t火\t爪\t父\t'
)
    __values_2_f_28: str = '⼨⼩⼪⼫⼬⼭⼮⼯⼰⼱⼲⼳⼴⼵⼶⼷⼸⼹⼺⼻⼼⼽⼾⼿⽀⽁⽂⽃⽄⽅⽆⽇⽈⽉⽊⽋⽌⽍⽎⽏⽐⽑⽒⽓⽔⽕⽖⽗'
    __keys_2_f_58: str = (
    '爻\t爿\t片\t牙\t牛\t犬\t玄\t玉\t瓜\t瓦\t甘\t生\t用\t田\t疋\t疒\t癶\t白\t皮\t皿\t目\t矛\t矢\t石\t示\t禸\t禾\t穴\t立\t竹\t米\t糸'
    '\t缶\t网\t羊\t羽\t老\t而\t耒\t耳\t聿\t肉\t臣\t自\t至\t臼\t舌\t舛\t'
)
    __values_2_f_58: str = '⽘⽙⽚⽛⽜⽝⽞⽟⽠⽡⽢⽣⽤⽥⽦⽧⽨⽩⽪⽫⽬⽭⽮⽯⽰⽱⽲⽳⽴⽵⽶⽷⽸⽹⽺⽻⽼⽽⽾⽿⾀⾁⾂⾃⾄⾅⾆⾇'
    __keys_2_f_88: str = (
    '舟\t艮\t色\t艸\t虍\t虫\t血\t行\t衣\t襾\t見\t角\t言\t谷\t豆\t豕\t豸\t貝\t赤\t走\t足\t身\t車\t辛\t辰\t辵\t邑\t酉\t釆\t里\t金\t長'
    '\t門\t阜\t隶\t隹\t雨\t靑\t非\t面\t革\t韋\t韭\t音\t頁\t風\t飛\t食\t'
)
    __values_2_f_88: str = '⾈⾉⾊⾋⾌⾍⾎⾏⾐⾑⾒⾓⾔⾕⾖⾗⾘⾙⾚⾛⾜⾝⾞⾟⾠⾡⾢⾣⾤⾥⾦⾧⾨⾩⾪⾫⾬⾭⾮⾯⾰⾱⾲⾳⾴⾵⾶⾷'
    __keys_2_fb_8: str = (
    '首\t香\t馬\t骨\t高\t髟\t鬥\t鬯\t鬲\t鬼\t魚\t鳥\t鹵\t鹿\t麥\t麻\t黃\t黍\t黑\t黹\t黽\t鼎\t鼓\t鼠\t鼻\t齊\t齒\t龍\t龜\t龠\t \t〒'
    '\t十\t卄\t卅\tが\tぎ\tぐ\tげ\tご\tざ\tじ\tず\tぜ\tぞ\tだ\tぢ\tづ\t'
)
    __values_2_fb_8: str = '⾸⾹⾺⾻⾼⾽⾾⾿⿀⿁⿂⿃⿄⿅⿆⿇⿈⿉⿊⿋⿌⿍⿎⿏⿐⿑⿒⿓⿔⿕\u3000〶〸〹〺がぎぐげござじずぜぞだぢづ'
    __keys_3067: str = (
    'で\tど\tば\tぱ\tび\tぴ\tぶ\tぷ\tべ\tぺ\tぼ\tぽ\tゔ\t ゙\t ゚\tゞ\tより\tガ\tギ\tグ\tゲ\tゴ\tザ\tジ'
    '\tズ\tゼ\tゾ\tダ\tヂ\tヅ\tデ\tド\tバ\tパ\tビ\tピ\tブ\tプ\tベ\tペ\tボ\tポ\tヴ\tヷ\tヸ\tヹ\tヺ\t'
    'ヾ\t'
)
    __values_3067: str = 'でどばぱびぴぶぷべぺぼぽゔ゛゜ゞゟガギグゲゴザジズゼゾダヂヅデドバパビピブプベペボポヴヷヸヹヺヾ'
    __keys_30_ff: str = (
    'コト\tᄀ\tᄁ\tᆪ\tᄂ\tᆬ\tᆭ\tᄃ\tᄄ\tᄅ\tᆰ\tᆱ\tᆲ\tᆳ\tᆴ\tᆵ\tᄚ\tᄆ\tᄇ\tᄈ\tᄡ\tᄉ\tᄊ\tᄋ\tᄌ\tᄍ\tᄎ\tᄏ\tᄐ\tᄑ\tᄒ\t'
    'ᅡ\tᅢ\tᅣ\tᅤ\tᅥ\tᅦ\tᅧ\tᅨ\tᅩ\tᅪ\tᅫ\tᅬ\tᅭ\tᅮ\tᅯ\tᅰ\tᅱ\t'
)
    __values_30_ff: str = 'ヿㄱㄲㄳㄴㄵㄶㄷㄸㄹㄺㄻㄼㄽㄾㄿㅀㅁㅂㅃㅄㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟ'
    __keys_3160: str = (
    'ᅲ\tᅳ\tᅴ\tᅵ\tᅠ\tᄔ\tᄕ\tᇇ\tᇈ\tᇌ\tᇎ\tᇓ\tᇗ\tᇙ\tᄜ\tᇝ\tᇟ\tᄝ\tᄞ\tᄠ\tᄢ\tᄣ\tᄧ\tᄩ\tᄫ\tᄬ\tᄭ\tᄮ\tᄯ\tᄲ\tᄶ\tᅀ'
    '\tᅇ\tᅌ\tᇱ\tᇲ\tᅗ\tᅘ\tᅙ\tᆄ\tᆅ\tᆈ\tᆑ\tᆒ\tᆔ\tᆞ\tᆡ\t一\t'
)
    __values_3160: str = 'ㅠㅡㅢㅣㅤㅥㅦㅧㅨㅩㅪㅫㅬㅭㅮㅯㅰㅱㅲㅳㅴㅵㅶㅷㅸㅹㅺㅻㅼㅽㅾㅿㆀㆁㆂㆃㆄㆅㆆㆇㆈㆉㆊㆋㆌㆍㆎ㆒'
    __keys_3193: str = (
    '二\t三\t四\t上\t中\t下\t甲\t乙\t丙\t丁\t天\t地\t人\t(ᄀ)\t(ᄂ)\t(ᄃ)\t(ᄅ)\t(ᄆ)\t(ᄇ)\t(ᄉ)\t(ᄋ)\t(ᄌ)\t(ᄎ)\t(ᄏ)\t'
    '(ᄐ)\t(ᄑ)\t(ᄒ)\t(가)\t(나)\t(다)\t(라)\t(마)\t(바)\t(사)\t(아)\t(자)\t(차)\t(카)\t(타)\t(파)\t('
    '하)\t(주)\t(오전)\t(오후)\t(一)\t(二)\t(三)\t(四)\t'
)
    __values_3193: str = '㆓㆔㆕㆖㆗㆘㆙㆚㆛㆜㆝㆞㆟㈀㈁㈂㈃㈄㈅㈆㈇㈈㈉㈊㈋㈌㈍㈎㈏㈐㈑㈒㈓㈔㈕㈖㈗㈘㈙㈚㈛㈜㈝㈞㈠㈡㈢㈣'
    __keys_3224: str = (
    '(五)\t(六)\t(七)\t(八)\t(九)\t(十)\t(月)\t(火)\t(水)\t(木)\t(金)\t(土)\t(日)\t(株)\t(有)\t(社)\t(名)\t(特)\t(財)'
    '\t(祝)\t(労)\t(代)\t(呼)\t(学)\t(監)\t(企)\t(資)\t(協)\t(祭)\t(休)\t(自)\t(至)\tPTE\t21\t22\t23\t24\t25\t26'
    '\t27\t28\t29\t30\t31\t32\t33\t34\t35\t'
)
    __values_3224: str = '㈤㈥㈦㈧㈨㈩㈪㈫㈬㈭㈮㈯㈰㈱㈲㈳㈴㈵㈶㈷㈸㈹㈺㈻㈼㈽㈾㈿㉀㉁㉂㉃㉐㉑㉒㉓㉔㉕㉖㉗㉘㉙㉚㉛㉜㉝㉞㉟'
    __keys_3260: str = (
    'ᄀ\tᄂ\tᄃ\tᄅ\tᄆ\tᄇ\tᄉ\tᄋ\tᄌ\tᄎ\tᄏ\tᄐ\tᄑ\tᄒ\t가\t나\t다\t라\t마\t바\t사\t아\t자\t차\t카\t타\t파\t'
    '하\t참고\t주의\t우\t一\t二\t三\t四\t五\t六\t七\t八\t九\t十\t月\t火\t水\t木\t金\t土\t日\t'
)
    __values_3260: str = '㉠㉡㉢㉣㉤㉥㉦㉧㉨㉩㉪㉫㉬㉭㉮㉯㉰㉱㉲㉳㉴㉵㉶㉷㉸㉹㉺㉻㉼㉽㉾㊀㊁㊂㊃㊄㊅㊆㊇㊈㊉㊊㊋㊌㊍㊎㊏㊐'
    __keys_3291: str = (
    '株\t有\t社\t名\t特\t財\t祝\t労\t秘\t男\t女\t適\t優\t印\t注\t項\t休\t写\t正\t上\t中\t下\t左\t右\t医\t宗\t学\t監\t企\t資\t協\t夜'
    '\t36\t37\t38\t39\t40\t41\t42\t43\t44\t45\t46\t47\t48\t49\t50\t1月\t'
)
    __values_3291: str = '㊑㊒㊓㊔㊕㊖㊗㊘㊙㊚㊛㊜㊝㊞㊟㊠㊡㊢㊣㊤㊥㊦㊧㊨㊩㊪㊫㊬㊭㊮㊯㊰㊱㊲㊳㊴㊵㊶㊷㊸㊹㊺㊻㊼㊽㊾㊿㋀'
    __keys_32_c_1: str = (
    '2月\t3月\t4月\t5月\t6月\t7月\t8月\t9月\t10月\t11月\t12月\tHg\terg\teV\tLTD\tア\tイ\tウ\tエ\tオ\tカ\tキ\tク\tケ\tコ'
    '\tサ\tシ\tス\tセ\tソ\tタ\tチ\tツ\tテ\tト\tナ\tニ\tヌ\tネ\tノ\tハ\tヒ\tフ\tヘ\tホ\tマ\tミ\tム\t'
)
    __values_32_c_1: str = '㋁㋂㋃㋄㋅㋆㋇㋈㋉㋊㋋㋌㋍㋎㋏㋐㋑㋒㋓㋔㋕㋖㋗㋘㋙㋚㋛㋜㋝㋞㋟㋠㋡㋢㋣㋤㋥㋦㋧㋨㋩㋪㋫㋬㋭㋮㋯㋰'
    __keys_32_f_1: str = (
    'メ\tモ\tヤ\tユ\tヨ\tラ\tリ\tル\tレ\tロ\tワ\tヰ\tヱ\tヲ\tアパート\tアルファ\tアンペア\tアール\tイニング\tインチ\tウォン\tエスクード\tエーカー\t'
    'オンス\tオーム\tカイリ\tカラット\tカロリー\tガロン\tガンマ\tギガ\tギニー\tキュリー\tギルダー\tキロ\tキログラム\tキロメートル\tキロワット\tグラム\tグラムトン'
    '\tクルゼイロ\tクローネ\tケース\tコルナ\tコーポ\tサイクル\tサンチーム\tシリング\t'
)
    __values_32_f_1: str = '㋱㋲㋳㋴㋵㋶㋷㋸㋹㋺㋻㋼㋽㋾㌀㌁㌂㌃㌄㌅㌆㌇㌈㌉㌊㌋㌌㌍㌎㌏㌐㌑㌒㌓㌔㌕㌖㌗㌘㌙㌚㌛㌜㌝㌞㌟㌠㌡'
    __keys_3322: str = (
    'センチ\tセント\tダース\tデシ\tドル\tトン\tナノ\tノット\tハイツ\tパーセント\tパーツ\tバーレル\tピアストル\tピクル\tピコ\tビル\tファラッド\tフィート\tブッ'
    'シェル\tフラン\tヘクタール\tペソ\tペニヒ\tヘルツ\tペンス\tページ\tベータ\tポイント\tボルト\tホン\tポンド\tホール\tホーン\tマイクロ\tマイル\tマッハ\tマル'
    'ク\tマンション\tミクロン\tミリ\tミリバール\tメガ\tメガトン\tメートル\tヤード\tヤール\tユアン\tリットル\t'
)
    __values_3322: str = '㌢㌣㌤㌥㌦㌧㌨㌩㌪㌫㌬㌭㌮㌯㌰㌱㌲㌳㌴㌵㌶㌷㌸㌹㌺㌻㌼㌽㌾㌿㍀㍁㍂㍃㍄㍅㍆㍇㍈㍉㍊㍋㍌㍍㍎㍏㍐㍑'
    __keys_3352: str = (
    'リラ\tルピー\tルーブル\tレム\tレントゲン\tワット\t0点\t1点\t2点\t3点\t4点\t5点\t6点\t7点\t8点\t9点\t10点\t11点\t12点\t13点\t14点'
    '\t15点\t16点\t17点\t18点\t19点\t20点\t21点\t22点\t23点\t24点\thPa\tda\tAU\tbar\toV\tpc\tdm\tdm²\tdm³\tIU'
    '\t平成\t昭和\t大正\t明治\t株式会社\tpA\tnA\t'
)
    __values_3352: str = '㍒㍓㍔㍕㍖㍗㍘㍙㍚㍛㍜㍝㍞㍟㍠㍡㍢㍣㍤㍥㍦㍧㍨㍩㍪㍫㍬㍭㍮㍯㍰㍱㍲㍳㍴㍵㍶㍷㍸㍹㍺㍻㍼㍽㍾㍿㎀㎁'
    __keys_3382: str = (
    'μA\tmA\tkA\tKB\tMB\tGB\tcal\tkcal\tpF\tnF\tμF\tμg\tmg\tkg\tHz\tkHz\tMHz\tGHz\tTHz\tμℓ\tmℓ\tdℓ'
    '\tkℓ\tfm\tnm\tμm\tmm\tcm\tkm\tmm²\tcm²\tm²\tkm²\tmm³\tcm³\tm³\tkm³\tm∕s\tm∕s²\tPa\tkPa\tMPa\tG'
    'Pa\trad\trad∕s\trad∕s²\tps\tns\t'
)
    __values_3382: str = '㎂㎃㎄㎅㎆㎇㎈㎉㎊㎋㎌㎍㎎㎏㎐㎑㎒㎓㎔㎕㎖㎗㎘㎙㎚㎛㎜㎝㎞㎟㎠㎡㎢㎣㎤㎥㎦㎧㎨㎩㎪㎫㎬㎭㎮㎯㎰㎱'
    __keys_33_b_2: str = (
    'μs\tms\tpV\tnV\tμV\tmV\tkV\tMV\tpW\tnW\tμW\tmW\tkW\tMW\tkΩ\tMΩ\ta.m.\tBq\tcc\tcd\tC∕kg\tCo.\td'
    'B\tGy\tha\tHP\tin\tKK\tKM\tkt\tlm\tln\tlog\tlx\tmb\tmil\tmol\tPH\tp.m.\tPPM\tPR\tsr\tSv\tWb\tV'
    '∕m\tA∕m\t1日\t2日\t'
)
    __values_33_b_2: str = '㎲㎳㎴㎵㎶㎷㎸㎹㎺㎻㎼㎽㎾㎿㏀㏁㏂㏃㏄㏅㏆㏇㏈㏉㏊㏋㏌㏍㏎㏏㏐㏑㏒㏓㏔㏕㏖㏗㏘㏙㏚㏛㏜㏝㏞㏟㏠㏡'
    __keys_33_e_2: str = (
    '3日\t4日\t5日\t6日\t7日\t8日\t9日\t10日\t11日\t12日\t13日\t14日\t15日\t16日\t17日\t18日\t19日\t20日\t21日\t22日\t2'
    '3日\t24日\t25日\t26日\t27日\t28日\t29日\t30日\t31日\tgal\tꝯ\t豈\t更\t車\t賈\t滑\t串\t句\t龜\t龜\t契\t金\t喇\t奈\t懶\t'
    '癩\t羅\t蘿\t'
)
    __values_33_e_2: str = '㏢㏣㏤㏥㏦㏧㏨㏩㏪㏫㏬㏭㏮㏯㏰㏱㏲㏳㏴㏵㏶㏷㏸㏹㏺㏻㏼㏽㏾㏿ꝰ豈更車賈滑串句龜龜契金喇奈懶癩羅蘿'
    __keys_f_911: str = (
    '螺\t裸\t邏\t樂\t洛\t烙\t珞\t落\t酪\t駱\t亂\t卵\t欄\t爛\t蘭\t鸞\t嵐\t濫\t藍\t襤\t拉\t臘\t蠟\t廊\t朗\t浪\t狼\t郎\t來\t冷\t勞\t擄'
    '\t櫓\t爐\t盧\t老\t蘆\t虜\t路\t露\t魯\t鷺\t碌\t祿\t綠\t菉\t錄\t鹿\t'
)
    __values_f_911: str = '螺裸邏樂洛烙珞落酪駱亂卵欄爛蘭鸞嵐濫藍襤拉臘蠟廊朗浪狼郎來冷勞擄櫓爐盧老蘆虜路露魯鷺碌祿綠菉錄鹿'
    __keys_f_941: str = (
    '論\t壟\t弄\t籠\t聾\t牢\t磊\t賂\t雷\t壘\t屢\t樓\t淚\t漏\t累\t縷\t陋\t勒\t肋\t凜\t凌\t稜\t綾\t菱\t陵\t讀\t拏\t樂\t諾\t丹\t寧\t怒'
    '\t率\t異\t北\t磻\t便\t復\t不\t泌\t數\t索\t參\t塞\t省\t葉\t說\t殺\t'
)
    __values_f_941: str = '論壟弄籠聾牢磊賂雷壘屢樓淚漏累縷陋勒肋凜凌稜綾菱陵讀拏樂諾丹寧怒率異北磻便復不泌數索參塞省葉說殺'
    __keys_f_971: str = (
    '辰\t沈\t拾\t若\t掠\t略\t亮\t兩\t凉\t梁\t糧\t良\t諒\t量\t勵\t呂\t女\t廬\t旅\t濾\t礪\t閭\t驪\t麗\t黎\t力\t曆\t歷\t轢\t年\t憐\t戀'
    '\t撚\t漣\t煉\t璉\t秊\t練\t聯\t輦\t蓮\t連\t鍊\t列\t劣\t咽\t烈\t裂\t'
)
    __values_f_971: str = '辰沈拾若掠略亮兩凉梁糧良諒量勵呂女廬旅濾礪閭驪麗黎力曆歷轢年憐戀撚漣煉璉秊練聯輦蓮連鍊列劣咽烈裂'
    __keys_f_9_a_1: str = (
    '說\t廉\t念\t捻\t殮\t簾\t獵\t令\t囹\t寧\t嶺\t怜\t玲\t瑩\t羚\t聆\t鈴\t零\t靈\t領\t例\t禮\t醴\t隸\t惡\t了\t僚\t寮\t尿\t料\t樂\t燎'
    '\t療\t蓼\t遼\t龍\t暈\t阮\t劉\t杻\t柳\t流\t溜\t琉\t留\t硫\t紐\t類\t'
)
    __values_f_9_a_1: str = '說廉念捻殮簾獵令囹寧嶺怜玲瑩羚聆鈴零靈領例禮醴隸惡了僚寮尿料樂燎療蓼遼龍暈阮劉杻柳流溜琉留硫紐類'
    __keys_f_9_d_1: str = (
    '六\t戮\t陸\t倫\t崙\t淪\t輪\t律\t慄\t栗\t率\t隆\t利\t吏\t履\t易\t李\t梨\t泥\t理\t痢\t罹\t裏\t裡\t里\t離\t匿\t溺\t吝\t燐\t璘\t藺'
    '\t隣\t鱗\t麟\t林\t淋\t臨\t立\t笠\t粒\t狀\t炙\t識\t什\t茶\t刺\t切\t'
)
    __values_f_9_d_1: str = '六戮陸倫崙淪輪律慄栗率隆利吏履易李梨泥理痢罹裏裡里離匿溺吝燐璘藺隣鱗麟林淋臨立笠粒狀炙識什茶刺切'
    __keys_fa_01: str = (
    '度\t拓\t糖\t宅\t洞\t暴\t輻\t行\t降\t見\t廓\t兀\t嗀\t塚\t晴\t凞\t猪\t益\t礼\t神\t祥\t福\t靖\t精\t羽\t蘒\t諸\t逸\t都\t飯\t飼\t館'
    '\t鶴\t侮\t僧\t免\t勉\t勤\t卑\t喝\t嘆\t器\t塀\t墨\t層\t屮\t悔\t慨\t'
)
    __values_fa_01: str = '度拓糖宅洞暴輻行降見廓兀嗀塚晴凞猪益礼神祥福靖精羽蘒諸逸都飯飼館鶴侮僧免勉勤卑喝嘆器塀墨層屮悔慨'
    __keys_fa_3_f: str = (
    '憎\t懲\t敏\t既\t暑\t梅\t海\t渚\t漢\t煮\t爫\t琢\t碑\t社\t祉\t祈\t祐\t祖\t祝\t禍\t禎\t穀\t突\t節\t練\t縉\t繁\t署\t者\t臭\t艹\t艹'
    '\t著\t褐\t視\t謁\t謹\t賓\t贈\t辶\t逸\t難\t響\t頻\t並\t况\t全\t侀\t'
)
    __values_fa_3_f: str = '憎懲敏既暑梅海渚漢煮爫琢碑社祉祈祐祖祝禍禎穀突節練縉繁署者臭艹艹著褐視謁謹賓贈辶逸難響頻並况全侀'
    __keys_fa_74: str = (
    '充\t冀\t勇\t勺\t喝\t啕\t喙\t嗢\t塚\t墳\t奄\t奔\t婢\t嬨\t廒\t廙\t彩\t徭\t惘\t慎\t愈\t憎\t慠\t懲\t戴\t揄\t搜\t摒\t敖\t晴\t朗\t望'
    '\t杖\t歹\t殺\t流\t滛\t滋\t漢\t瀞\t煮\t瞧\t爵\t犯\t猪\t瑱\t甆\t画\t'
)
    __values_fa_74: str = '充冀勇勺喝啕喙嗢塚墳奄奔婢嬨廒廙彩徭惘慎愈憎慠懲戴揄搜摒敖晴朗望杖歹殺流滛滋漢瀞煮瞧爵犯猪瑱甆画'
    __keys_faa_4: str = (
    '瘝\t瘟\t益\t盛\t直\t睊\t着\t磌\t窱\t節\t类\t絛\t練\t缾\t者\t荒\t華\t蝹\t襁\t覆\t視\t調\t諸\t請\t謁\t諾\t諭\t謹\t變\t贈\t輸\t遲'
    '\t醙\t鉶\t陼\t難\t靖\t韛\t響\t頋\t頻\t鬒\t龜\t⊄A\t⊄4\t⌽5\t㮝\t䀘\t'
)
    __values_faa_4: str = '瘝瘟益盛直睊着磌窱節类絛練缾者荒華蝹襁覆視調諸請謁諾諭謹變贈輸遲醙鉶陼難靖韛響頋頻鬒龜𢡊𢡄𣏕㮝䀘'
    __keys_fad_4: str = (
    '䀹\t┤9\t◍0\t⟭3\t齃\t龎\tff\tfi\tfl\tffi\tffl\tſt\tst\tմն\tմե\tմի\tվն\tմխ\tע\tא\tד\tה\tכ\tל\tם\tר'
    '\tת\t+\tאל\tٱ\tٱ\tٻ\tٻ\tٻ\tٻ\tپ\tپ\tپ\tپ\tڀ\tڀ\tڀ\tڀ\tٺ\tٺ\tٺ\tٺ\tٿ\t'
)
    __values_fad_4: str = '䀹𥉉𥳐𧻓齃龎ﬀﬁﬂﬃﬄﬅﬆﬓﬔﬕﬖﬗﬠﬡﬢﬣﬤﬥﬦﬧﬨ﬩ﭏﭐﭑﭒﭓﭔﭕﭖﭗﭘﭙﭚﭛﭜﭝﭞﭟﭠﭡﭢ'
    __keys_fb_63: str = (
    'ٿ\tٿ\tٿ\tٹ\tٹ\tٹ\tٹ\tڤ\tڤ\tڤ\tڤ\tڦ\tڦ\tڦ\tڦ\tڄ\tڄ\tڄ\tڄ\tڃ\tڃ\tڃ\tڃ\tچ\tچ\tچ\tچ\tڇ\tڇ\tڇ\tڇ\tڍ'
    '\tڍ\tڌ\tڌ\tڎ\tڎ\tڈ\tڈ\tژ\tژ\tڑ\tڑ\tک\tک\tک\tک\tگ\t'
)
    __values_fb_63: str = 'ﭣﭤﭥﭦﭧﭨﭩﭪﭫﭬﭭﭮﭯﭰﭱﭲﭳﭴﭵﭶﭷﭸﭹﭺﭻﭼﭽﭾﭿﮀﮁﮂﮃﮄﮅﮆﮇﮈﮉﮊﮋﮌﮍﮎﮏﮐﮑﮒ'
    __keys_fb_93: str = (
    'گ\tگ\tگ\tڳ\tڳ\tڳ\tڳ\tڱ\tڱ\tڱ\tڱ\tں\tں\tڻ\tڻ\tڻ\tڻ\tۀ\tۀ\tہ\tہ\tہ\tہ\tھ\tھ\tھ\tھ\tے\tے\tۓ\tۓ\tڭ'
    '\tڭ\tڭ\tڭ\tۇ\tۇ\tۆ\tۆ\tۈ\tۈ\tٷ\tۋ\tۋ\tۅ\tۅ\tۉ\tۉ\t'
)
    __values_fb_93: str = 'ﮓﮔﮕﮖﮗﮘﮙﮚﮛﮜﮝﮞﮟﮠﮡﮢﮣﮤﮥﮦﮧﮨﮩﮪﮫﮬﮭﮮﮯﮰﮱﯓﯔﯕﯖﯗﯘﯙﯚﯛﯜﯝﯞﯟﯠﯡﯢﯣ'
    __keys_fbe_4: str = (
    'ې\tې\tې\tې\tى\tى\tئا\tئا\tئە\tئە\tئو\tئو\tئۇ\tئۇ\tئۆ\tئۆ\tئۈ\tئۈ\tئې\tئې\tئې\tئى\tئى\tئى\tی\tی'
    '\tی\tی\tئج\tئح\tئم\tئى\tئي\tبج\tبح\tبخ\tبم\tبى\tبي\tتج\tتح\tتخ\tتم\tتى\tتي\tثج\tثم\tثى\t'
)
    __values_fbe_4: str = 'ﯤﯥﯦﯧﯨﯩﯪﯫﯬﯭﯮﯯﯰﯱﯲﯳﯴﯵﯶﯷﯸﯹﯺﯻﯼﯽﯾﯿﰀﰁﰂﰃﰄﰅﰆﰇﰈﰉﰊﰋﰌﰍﰎﰏﰐﰑﰒﰓ'
    __keys_fc_14: str = (
    'ثي\tجح\tجم\tحج\tحم\tخج\tخح\tخم\tسج\tسح\tسخ\tسم\tصح\tصم\tضج\tضح\tضخ\tضم\tطح\tطم\tظم\tعج\tعم\tغج'
    '\tغم\tفج\tفح\tفخ\tفم\tفى\tفي\tقح\tقم\tقى\tقي\tكا\tكج\tكح\tكخ\tكل\tكم\tكى\tكي\tلج\tلح\tلخ\tلم\t'
    'لى\t'
)
    __values_fc_14: str = 'ﰔﰕﰖﰗﰘﰙﰚﰛﰜﰝﰞﰟﰠﰡﰢﰣﰤﰥﰦﰧﰨﰩﰪﰫﰬﰭﰮﰯﰰﰱﰲﰳﰴﰵﰶﰷﰸﰹﰺﰻﰼﰽﰾﰿﱀﱁﱂﱃ'
    __keys_fc_44: str = (
    'لي\tمج\tمح\tمخ\tمم\tمى\tمي\tنج\tنح\tنخ\tنم\tنى\tني\tهج\tهم\tهى\tهي\tيج\tيح\tيخ\tيم\tيى\tيي\tذٰ'
    '\tرٰ\tىٰ\t ٌّ\t ٍّ\t َّ\t ُّ\t ِّ\t ّٰ\tئر\tئز\tئم\tئن\tئى\tئي\tبر\tبز\tبم\tبن\tبى\tبي\tتر\tتز'
    '\tتم\tتن\t'
)
    __values_fc_44: str = 'ﱄﱅﱆﱇﱈﱉﱊﱋﱌﱍﱎﱏﱐﱑﱒﱓﱔﱕﱖﱗﱘﱙﱚﱛﱜﱝﱞﱟﱠﱡﱢﱣﱤﱥﱦﱧﱨﱩﱪﱫﱬﱭﱮﱯﱰﱱﱲﱳ'
    __keys_fc_74: str = (
    'تى\tتي\tثر\tثز\tثم\tثن\tثى\tثي\tفى\tفي\tقى\tقي\tكا\tكل\tكم\tكى\tكي\tلم\tلى\tلي\tما\tمم\tنر\tنز'
    '\tنم\tنن\tنى\tني\tىٰ\tير\tيز\tيم\tين\tيى\tيي\tئج\tئح\tئخ\tئم\tئه\tبج\tبح\tبخ\tبم\tبه\tتج\tتح\t'
    'تخ\t'
)
    __values_fc_74: str = 'ﱴﱵﱶﱷﱸﱹﱺﱻﱼﱽﱾﱿﲀﲁﲂﲃﲄﲅﲆﲇﲈﲉﲊﲋﲌﲍﲎﲏﲐﲑﲒﲓﲔﲕﲖﲗﲘﲙﲚﲛﲜﲝﲞﲟﲠﲡﲢﲣ'
    __keys_fca_4: str = (
    'تم\tته\tثم\tجح\tجم\tحج\tحم\tخج\tخم\tسج\tسح\tسخ\tسم\tصح\tصخ\tصم\tضج\tضح\tضخ\tضم\tطح\tظم\tعج\tعم'
    '\tغج\tغم\tفج\tفح\tفخ\tفم\tقح\tقم\tكج\tكح\tكخ\tكل\tكم\tلج\tلح\tلخ\tلم\tله\tمج\tمح\tمخ\tمم\tنج\t'
    'نح\t'
)
    __values_fca_4: str = 'ﲤﲥﲦﲧﲨﲩﲪﲫﲬﲭﲮﲯﲰﲱﲲﲳﲴﲵﲶﲷﲸﲹﲺﲻﲼﲽﲾﲿﳀﳁﳂﳃﳄﳅﳆﳇﳈﳉﳊﳋﳌﳍﳎﳏﳐﳑﳒﳓ'
    __keys_fcd_4: str = (
    'نخ\tنم\tنه\tهج\tهم\tهٰ\tيج\tيح\tيخ\tيم\tيه\tئم\tئه\tبم\tبه\tتم\tته\tثم\tثه\tسم\tسه\tشم\tشه\tكل'
    '\tكم\tلم\tنم\tنه\tيم\tيه\tـَّ\tـُّ\tـِّ\tطى\tطي\tعى\tعي\tغى\tغي\tسى\tسي\tشى\tشي\tحى\tحي\tجى\tج'
    'ي\tخى\t'
)
    __values_fcd_4: str = 'ﳔﳕﳖﳗﳘﳙﳚﳛﳜﳝﳞﳟﳠﳡﳢﳣﳤﳥﳦﳧﳨﳩﳪﳫﳬﳭﳮﳯﳰﳱﳲﳳﳴﳵﳶﳷﳸﳹﳺﳻﳼﳽﳾﳿﴀﴁﴂﴃ'
    __keys_fd_04: str = (
    'خي\tصى\tصي\tضى\tضي\tشج\tشح\tشخ\tشم\tشر\tسر\tصر\tضر\tطى\tطي\tعى\tعي\tغى\tغي\tسى\tسي\tشى\tشي\tحى'
    '\tحي\tجى\tجي\tخى\tخي\tصى\tصي\tضى\tضي\tشج\tشح\tشخ\tشم\tشر\tسر\tصر\tضر\tشج\tشح\tشخ\tشم\tسه\tشه\t'
    'طم\t'
)
    __values_fd_04: str = 'ﴄﴅﴆﴇﴈﴉﴊﴋﴌﴍﴎﴏﴐﴑﴒﴓﴔﴕﴖﴗﴘﴙﴚﴛﴜﴝﴞﴟﴠﴡﴢﴣﴤﴥﴦﴧﴨﴩﴪﴫﴬﴭﴮﴯﴰﴱﴲﴳ'
    __keys_fd_34: str = (
    'سج\tسح\tسخ\tشج\tشح\tشخ\tطم\tظم\tاً\tاً\tتجم\tتحج\tتحج\tتحم\tتخم\tتمج\tتمح\tتمخ\tجمح\tجمح\tحمي'
    '\tحمى\tسحج\tسجح\tسجى\tسمح\tسمح\tسمج\tسمم\tسمم\tصحح\tصحح\tصمم\tشحم\tشحم\tشجي\tشمخ\tشمخ\tشمم\tشم'
    'م\tضحى\tضخم\tضخم\tطمح\tطمح\tطمم\tطمي\tعجم\t'
)
    __values_fd_34: str = 'ﴴﴵﴶﴷﴸﴹﴺﴻﴼﴽﵐﵑﵒﵓﵔﵕﵖﵗﵘﵙﵚﵛﵜﵝﵞﵟﵠﵡﵢﵣﵤﵥﵦﵧﵨﵩﵪﵫﵬﵭﵮﵯﵰﵱﵲﵳﵴﵵ'
    __keys_fd_76: str = (
    'عمم\tعمم\tعمى\tغمم\tغمي\tغمى\tفخم\tفخم\tقمح\tقمم\tلحم\tلحي\tلحى\tلجج\tلجج\tلخم\tلخم\tلمح\tلمح'
    '\tمحج\tمحم\tمحي\tمجح\tمجم\tمخج\tمخم\tمجخ\tهمج\tهمم\tنحم\tنحى\tنجم\tنجم\tنجى\tنمي\tنمى\tيمم\tيم'
    'م\tبخي\tتجي\tتجى\tتخي\tتخى\tتمي\tتمى\tجمي\tجحى\tجمى\t'
)
    __values_fd_76: str = 'ﵶﵷﵸﵹﵺﵻﵼﵽﵾﵿﶀﶁﶂﶃﶄﶅﶆﶇﶈﶉﶊﶋﶌﶍﶎﶏﶒﶓﶔﶕﶖﶗﶘﶙﶚﶛﶜﶝﶞﶟﶠﶡﶢﶣﶤﶥﶦﶧ'
    __keys_fda_8: str = (
    'سخى\tصحي\tشحي\tضحي\tلجي\tلمي\tيحي\tيجي\tيمي\tممي\tقمي\tنحي\tقمح\tلحم\tعمي\tكمي\tنجح\tمخي\tلجم'
    '\tكمم\tلجم\tنجح\tجحي\tحجي\tمجي\tفمي\tبحي\tكمم\tعجم\tصمم\tسخي\tنجي\tصلے\tقلے\tالله\tاكبر\tمحمد'
    '\tصلعم\tرسول\tعليه\tوسلم\tصلى\tصلى الله عليه وسلم\tجل جلاله\tریال\t,\t、\t。\t'
)
    __values_fda_8: str = 'ﶨﶩﶪﶫﶬﶭﶮﶯﶰﶱﶲﶳﶴﶵﶶﶷﶸﶹﶺﶻﶼﶽﶾﶿﷀﷁﷂﷃﷄﷅﷆﷇﷰﷱﷲﷳﷴﷵﷶﷷﷸﷹﷺﷻ﷼︐︑︒'
    __keys_fe_13: str = (
    ':\t;\t!\t?\t〖\t〗\t…\t‥\t—\t–\t_\t_\t(\t)\t{\t}\t〔\t〕\t【\t】\t《\t》\t〈\t〉\t「\t」\t『\t』\t[\t]\t‾\t‾'
    '\t‾\t‾\t_\t_\t_\t,\t、\t.\t;\t:\t?\t!\t—\t(\t)\t{\t'
)
    __values_fe_13: str = '︓︔︕︖︗︘︙︰︱︲︳︴︵︶︷︸︹︺︻︼︽︾︿﹀﹁﹂﹃﹄﹇﹈﹉﹊﹋﹌﹍﹎﹏﹐﹑﹒﹔﹕﹖﹗﹘﹙﹚﹛'
    __keys_fe_5_c: str = (
    '}\t〔\t〕\t#\t&\t*\t+\t-\t<\t>\t=\t\\\t$\t%\t@\t ً\tـً\t ٌ\t ٍ\t َ\tـَ\t ُ\tـُ\t ِ\tـِ\t ّ\tـّ\t'
    ' ْ\tـْ\tء\tآ\tآ\tأ\tأ\tؤ\tؤ\tإ\tإ\tئ\tئ\tئ\tئ\tا\tا\tب\tب\tب\tب\t'
)
    __values_fe_5_c: str = '﹜﹝﹞﹟﹠﹡﹢﹣﹤﹥﹦﹨﹩﹪﹫ﹰﹱﹲﹴﹶﹷﹸﹹﹺﹻﹼﹽﹾﹿﺀﺁﺂﺃﺄﺅﺆﺇﺈﺉﺊﺋﺌﺍﺎﺏﺐﺑﺒ'
    __keys_fe_93: str = (
    'ة\tة\tت\tت\tت\tت\tث\tث\tث\tث\tج\tج\tج\tج\tح\tح\tح\tح\tخ\tخ\tخ\tخ\tد\tد\tذ\tذ\tر\tر\tز\tز\tس\tس'
    '\tس\tس\tش\tش\tش\tش\tص\tص\tص\tص\tض\tض\tض\tض\tط\tط\t'
)
    __values_fe_93: str = 'ﺓﺔﺕﺖﺗﺘﺙﺚﺛﺜﺝﺞﺟﺠﺡﺢﺣﺤﺥﺦﺧﺨﺩﺪﺫﺬﺭﺮﺯﺰﺱﺲﺳﺴﺵﺶﺷﺸﺹﺺﺻﺼﺽﺾﺿﻀﻁﻂ'
    __keys_fec_3: str = (
    'ط\tط\tظ\tظ\tظ\tظ\tع\tع\tع\tع\tغ\tغ\tغ\tغ\tف\tف\tف\tف\tق\tق\tق\tق\tك\tك\tك\tك\tل\tل\tل\tل\tم\tم'
    '\tم\tم\tن\tن\tن\tن\tه\tه\tه\tه\tو\tو\tى\tى\tي\tي\t'
)
    __values_fec_3: str = 'ﻃﻄﻅﻆﻇﻈﻉﻊﻋﻌﻍﻎﻏﻐﻑﻒﻓﻔﻕﻖﻗﻘﻙﻚﻛﻜﻝﻞﻟﻠﻡﻢﻣﻤﻥﻦﻧﻨﻩﻪﻫﻬﻭﻮﻯﻰﻱﻲ'
    __keys_fef_3: str = (
    'ي\tي\tلآ\tلآ\tلأ\tلأ\tلإ\tلإ\tلا\tلا\t!\t"\t#\t$\t%\t&\t\'\t(\t)\t*\t+\t,\t-\t.\t/\t0\t1\t2\t3'
    '\t4\t5\t6\t7\t8\t9\t:\t;\t<\t=\t>\t?\t@\tA\tB\tC\tD\tE\tF\t'
)
    __values_fef_3: str = 'ﻳﻴﻵﻶﻷﻸﻹﻺﻻﻼ！＂＃＄％＆＇（）＊＋，－．／０１２３４５６７８９：；＜＝＞？＠ＡＢＣＤＥＦ'
    __keys_ff_27: str = (
    'G\tH\tI\tJ\tK\tL\tM\tN\tO\tP\tQ\tR\tS\tT\tU\tV\tW\tX\tY\tZ\t[\t\\\t]\t^\t_\t`\ta\tb\tc\td\te\t'
    'f\tg\th\ti\tj\tk\tl\tm\tn\to\tp\tq\tr\ts\tt\tu\tv\t'
)
    __values_ff_27: str = 'ＧＨＩＪＫＬＭＮＯＰＱＲＳＴＵＶＷＸＹＺ［＼］＾＿｀ａｂｃｄｅｆｇｈｉｊｋｌｍｎｏｐｑｒｓｔｕｖ'
    __keys_ff_57: str = (
    'w\tx\ty\tz\t{\t|\t}\t~\t⦅\t⦆\t。\t「\t」\t、\t・\tヲ\tァ\tィ\tゥ\tェ\tォ\tャ\tュ\tョ\tッ\tー\tア\tイ\tウ\tエ\tオ\tカ'
    '\tキ\tク\tケ\tコ\tサ\tシ\tス\tセ\tソ\tタ\tチ\tツ\tテ\tト\tナ\tニ\t'
)
    __values_ff_57: str = 'ｗｘｙｚ｛｜｝～｟｠｡｢｣､･ｦｧｨｩｪｫｬｭｮｯｰｱｲｳｴｵｶｷｸｹｺｻｼｽｾｿﾀﾁﾂﾃﾄﾅﾆ'
    __keys_ff_87: str = (
    'ヌ\tネ\tノ\tハ\tヒ\tフ\tヘ\tホ\tマ\tミ\tム\tメ\tモ\tヤ\tユ\tヨ\tラ\tリ\tル\tレ\tロ\tワ\tン\t゙\t゚\tㅤ\tㄱ\tㄲ\tㄳ\tㄴ\tㄵ\tㄶ'
    '\tㄷ\tㄸ\tㄹ\tㄺ\tㄻ\tㄼ\tㄽ\tㄾ\tㄿ\tㅀ\tㅁ\tㅂ\tㅃ\tㅄ\tㅅ\tㅆ\t'
)
    __values_ff_87: str = 'ﾇﾈﾉﾊﾋﾌﾍﾎﾏﾐﾑﾒﾓﾔﾕﾖﾗﾘﾙﾚﾛﾜﾝﾞﾟﾠﾡﾢﾣﾤﾥﾦﾧﾨﾩﾪﾫﾬﾭﾮﾯﾰﾱﾲﾳﾴﾵﾶ'
    __keys_ffb_7: str = (
    'ㅇ\tㅈ\tㅉ\tㅊ\tㅋ\tㅌ\tㅍ\tㅎ\tㅏ\tㅐ\tㅑ\tㅒ\tㅓ\tㅔ\tㅕ\tㅖ\tㅗ\tㅘ\tㅙ\tㅚ\tㅛ\tㅜ\tㅝ\tㅞ\tㅟ\tㅠ\tㅡ\tㅢ\tㅣ\t¢\t£\t¬'
    '\t¯\t¦\t¥\t₩\t│\t←\t↑\t→\t↓\t■\t○'
)
    __values_ffb_7: str = 'ﾷﾸﾹﾺﾻﾼﾽﾾￂￃￄￅￆￇￊￋￌￍￎￏￒￓￔￕￖￗￚￛￜ￠￡￢￣￤￥￦￨￩￪￫￬￭￮'
    __keys: str = (
    ' \t ̈\ta\t ̄\t2\t3\t ́\tμ\t ̧\t1\to\t1⁄4\t1⁄2\t3⁄4\tÀ\tÁ\tÂ\tÃ\tÄ\tÅ\tÇ\tÈ\tÉ\tÊ\tË'
    '\tÌ\tÍ\tÎ\tÏ\tÑ\tÒ\tÓ\tÔ\tÕ\tÖ\tÙ\tÚ\tÛ\tÜ\tÝ\tà\tá\tâ\tã\tä\tå\tç\tè\t'
    'é\tê\të\tì\tí\tî\tï\tñ\tò\tó\tô\tõ\tö\tù\tú\tû\tü\tý\tÿ\tĀ\tā\tĂ\tă\tĄ'
    '\tą\tĆ\tć\tĈ\tĉ\tĊ\tċ\tČ\tč\tĎ\tď\tĒ\tē\tĔ\tĕ\tĖ\tė\tĘ\tę\tĚ\tě\tĜ\tĝ\t'
    'Ğ\tğ\tĠ\tġ\tĢ\tģ\tĤ\tĥ\tĨ\tĩ\tĪ\tī\tĬ\tĭ\tĮ\tį\tİ\tIJ\tij\tĴ\tĵ\tĶ\tķ\tĹ'
    '\tĺ\tĻ\tļ\tĽ\tľ\tL·\tl·\tŃ\tń\tŅ\tņ\tŇ\tň\tʼn\tŌ\tō\tŎ\tŏ\tŐ\tő\tŔ\tŕ\tŖ\t'
    'ŗ\tŘ\tř\tŚ\tś\tŜ\tŝ\tŞ\tş\tŠ\tš\tŢ\tţ\tŤ\tť\tŨ\tũ\tŪ\tū\tŬ\tŭ\tŮ\tů\tŰ'
    '\tű\tŲ\tų\tŴ\tŵ\tŶ\tŷ\tŸ\tŹ\tź\tŻ\tż\tŽ\tž\ts\tƠ\tơ\tƯ\tư\tDŽ\tDž\tdž\tLJ\tL'
    'j\tlj\tNJ\tNj\tnj\tǍ\tǎ\tǏ\tǐ\tǑ\tǒ\tǓ\tǔ\tǕ\tǖ\tǗ\tǘ\tǙ\tǚ\tǛ\tǜ\tǞ\tǟ\tǠ'
    '\tǡ\tǢ\tǣ\tǦ\tǧ\tǨ\tǩ\tǪ\tǫ\tǬ\tǭ\tǮ\tǯ\tǰ\tDZ\tDz\tdz\tǴ\tǵ\tǸ\tǹ\tǺ\tǻ\t'
    'Ǽ\tǽ\tǾ\tǿ\tȀ\tȁ\tȂ\tȃ\tȄ\tȅ\tȆ\tȇ\tȈ\tȉ\tȊ\tȋ\tȌ\tȍ\tȎ\tȏ\tȐ\tȑ\tȒ\tȓ'
    '\tȔ\tȕ\tȖ\tȗ\tȘ\tș\tȚ\tț\tȞ\tȟ\tȦ\tȧ\tȨ\tȩ\tȪ\tȫ\tȬ\tȭ\tȮ\tȯ\tȰ\tȱ\tȲ\t'
    'ȳ\th\tɦ\tj\tr\tɹ\tɻ\tʁ\tw\ty\t ̆\t ̇\t ̊\t ̨\t ̃\t ̋\tɣ\tl\ts\tx\tʕ\t̀\t́\t̓\ẗ́\tʹ\t ͅ\t;\t ́'
    '\t΅\tΆ\t·\tΈ\tΉ\tΊ\tΌ\tΎ\tΏ\tΐ\tΪ\tΫ\tά\tέ\tή\tί\tΰ\tϊ\tϋ\tό\tύ\tώ\tβ\tθ'
    '\tΥ\tϓ\tϔ\tφ\tπ\tκ\tρ\tς\tΘ\tε\tΣ\tЀ\tЁ\tЃ\tЇ\tЌ\tЍ\tЎ\tЙ\tй\tѐ\tё\tѓ\tї\tќ\tѝ'
    '\tў\tѶ\tѷ\tӁ\tӂ\tӐ\tӑ\tӒ\tӓ\tӖ\tӗ\tӚ\tӛ\tӜ\tӝ\tӞ\tӟ\tӢ\tӣ\tӤ\tӥ\tӦ\tӧ\t'
    'Ӫ\tӫ\tӬ\tӭ\tӮ\tӯ\tӰ\tӱ\tӲ\tӳ\tӴ\tӵ\tӸ\tӹ\tեւ\tآ\tأ\tؤ\tإ\tئ\tاٴ\tوٴ\tۇٴ\tيٴ'
    '\tۀ\tۂ\tۓ\tऩ\tऱ\tऴ\tো\tৌ\tୈ\tୋ\tୌ\tஔ\tொ\tோ\tௌ\tై\tೀ\tೇ\tೈ\tೊ\tೋ\tൊ\tോ\t'
    'ൌ\tේ\tො\tෝ\tෞ\tํา\tໍາ\tຫນ\tຫມ\t་\tཱི\tཱུ\tྲཱྀ\tླཱྀ\tཱྀ\tဦ\tნ\tᬆ\tᬈ\tᬊ\tᬌ\tᬎ\tᬒ\tᬻ\t'
    'ᬽ\tᭀ\tᭁ\tᭃ\tA\tÆ\tB\tD\tE\tƎ\tG\tH\tI\tJ\tK\tL\tM\tN\tO\tȢ\tP\tR\tT\tU\tW\ta\tɐ\tɑ\tᴂ\tb\t'
    'd\te\tə\tɛ\tɜ\tg\tk\tm\tŋ\to\tɔ\tᴖ\tᴗ\tp\tt\tu\tᴝ\tɯ\tv\tᴥ\tβ\tγ\tδ\tφ\tχ\ti\tr\tu\tv\tβ\tγ\tρ'
    '\tφ\tχ\tн\tɒ\tc\tɕ\tð\tɜ\tf\tɟ\tɡ\tɥ\tɨ\tɩ\tɪ\tᵻ\tʝ\tɭ\tᶅ\tʟ\tɱ\tɰ\tɲ\tɳ\tɴ\tɵ\tɸ\tʂ\tʃ\tƫ\tʉ'
    '\tʊ\tᴜ\tʋ\tʌ\tz\tʐ\tʑ\tʒ\tθ\tḀ\tḁ\tḂ\tḃ\tḄ\tḅ\tḆ\tḇ\tḈ\tḉ\tḊ\tḋ\tḌ\tḍ\tḎ\tḏ\tḐ'
    '\tḑ\tḒ\tḓ\tḔ\tḕ\tḖ\tḗ\tḘ\tḙ\tḚ\tḛ\tḜ\tḝ\tḞ\tḟ\tḠ\tḡ\tḢ\tḣ\tḤ\tḥ\tḦ\tḧ\t'
    'Ḩ\tḩ\tḪ\tḫ\tḬ\tḭ\tḮ\tḯ\tḰ\tḱ\tḲ\tḳ\tḴ\tḵ\tḶ\tḷ\tḸ\tḹ\tḺ\tḻ\tḼ\tḽ\tḾ\tḿ'
    '\tṀ\tṁ\tṂ\tṃ\tṄ\tṅ\tṆ\tṇ\tṈ\tṉ\tṊ\tṋ\tṌ\tṍ\tṎ\tṏ\tṐ\tṑ\tṒ\tṓ\tṔ\tṕ\tṖ\t'
    'ṗ\tṘ\tṙ\tṚ\tṛ\tṜ\tṝ\tṞ\tṟ\tṠ\tṡ\tṢ\tṣ\tṤ\tṥ\tṦ\tṧ\tṨ\tṩ\tṪ\tṫ\tṬ\tṭ\tṮ'
    '\tṯ\tṰ\tṱ\tṲ\tṳ\tṴ\tṵ\tṶ\tṷ\tṸ\tṹ\tṺ\tṻ\tṼ\tṽ\tṾ\tṿ\tẀ\tẁ\tẂ\tẃ\tẄ\tẅ\t'
    'Ẇ\tẇ\tẈ\tẉ\tẊ\tẋ\tẌ\tẍ\tẎ\tẏ\tẐ\tẑ\tẒ\tẓ\tẔ\tẕ\tẖ\tẗ\tẘ\tẙ\taʾ\tẛ\tẠ\tạ'
    '\tẢ\tả\tẤ\tấ\tẦ\tầ\tẨ\tẩ\tẪ\tẫ\tẬ\tậ\tẮ\tắ\tẰ\tằ\tẲ\tẳ\tẴ\tẵ\tẶ\tặ\tẸ\t'
    'ẹ\tẺ\tẻ\tẼ\tẽ\tẾ\tế\tỀ\tề\tỂ\tể\tỄ\tễ\tỆ\tệ\tỈ\tỉ\tỊ\tị\tỌ\tọ\tỎ\tỏ\tỐ'
    '\tố\tỒ\tồ\tỔ\tổ\tỖ\tỗ\tỘ\tộ\tỚ\tớ\tỜ\tờ\tỞ\tở\tỠ\tỡ\tỢ\tợ\tỤ\tụ\tỦ\tủ\t'
    'Ứ\tứ\tỪ\từ\tỬ\tử\tỮ\tữ\tỰ\tự\tỲ\tỳ\tỴ\tỵ\tỶ\tỷ\tỸ\tỹ\tἀ\tἁ\tἂ\tἃ\tἄ\tἅ'
    '\tἆ\tἇ\tἈ\tἉ\tἊ\tἋ\tἌ\tἍ\tἎ\tἏ\tἐ\tἑ\tἒ\tἓ\tἔ\tἕ\tἘ\tἙ\tἚ\tἛ\tἜ\tἝ\tἠ\t'
    'ἡ\tἢ\tἣ\tἤ\tἥ\tἦ\tἧ\tἨ\tἩ\tἪ\tἫ\tἬ\tἭ\tἮ\tἯ\tἰ\tἱ\tἲ\tἳ\tἴ\tἵ\tἶ\tἷ\tἸ'
    '\tἹ\tἺ\tἻ\tἼ\tἽ\tἾ\tἿ\tὀ\tὁ\tὂ\tὃ\tὄ\tὅ\tὈ\tὉ\tὊ\tὋ\tὌ\tὍ\tὐ\tὑ\tὒ\tὓ\t'
    'ὔ\tὕ\tὖ\tὗ\tὙ\tὛ\tὝ\tὟ\tὠ\tὡ\tὢ\tὣ\tὤ\tὥ\tὦ\tὧ\tὨ\tὩ\tὪ\tὫ\tὬ\tὭ\tὮ\tὯ'
    '\tὰ\tά\tὲ\tέ\tὴ\tή\tὶ\tί\tὸ\tό\tὺ\tύ\tὼ\tώ\tᾀ\tᾁ\tᾂ\tᾃ\tᾄ\tᾅ\tᾆ\tᾇ\tᾈ\tᾉ\tᾊ'
    '\tᾋ\tᾌ\tᾍ\tᾎ\tᾏ\tᾐ\tᾑ\tᾒ\tᾓ\tᾔ\tᾕ\tᾖ\tᾗ\tᾘ\tᾙ\tᾚ\tᾛ\tᾜ\tᾝ\tᾞ\tᾟ\tᾠ\tᾡ\t'
    'ᾢ\tᾣ\tᾤ\tᾥ\tᾦ\tᾧ\tᾨ\tᾩ\tᾪ\tᾫ\tᾬ\tᾭ\tᾮ\tᾯ\tᾰ\tᾱ\tᾲ\tᾳ\tᾴ\tᾶ\tᾷ\tᾸ\tᾹ\tᾺ'
    '\tΆ\tᾼ\t ̓\tι\t ̓\t ͂\t῁\tῂ\tῃ\tῄ\tῆ\tῇ\tῈ\tΈ\tῊ\tΉ\tῌ\t῍\t῎\t῏\tῐ\tῑ\tῒ\tΐ\tῖ'
    '\tῗ\tῘ\tῙ\tῚ\tΊ\t῝\t῞\t῟\tῠ\tῡ\tῢ\tΰ\tῤ\tῥ\tῦ\tῧ\tῨ\tῩ\tῪ\tΎ\tῬ\t῭\t΅\t`\tῲ'
    '\tῳ\tῴ\tῶ\tῷ\tῸ\tΌ\tῺ\tΏ\tῼ\t´\t ̔\t\u2002\t\u2003\t \t \t \t \t \t \t \t \t \t‐\t ̳\t.'
    '\t..\t...\t \t′′\t′′′\t‵‵\t‵‵‵\t!!\t ̅\t??\t?!\t!?\t′′′′\t \t0\ti\t4\t5\t6\t7\t8\t9\t+\t−\t=\t'
    '(\t)\tn\t0\t1\t2\t3\t4\t5\t6\t7\t8\t9\t+\t−\t=\t(\t)\ta\te\to\tx\tə\tRs\ta/c\ta/s\tC\t°C\tc/o'
    '\tc/u\tƐ\t°F\tg\tH\tH\tH\th\tħ\tI\tI\tL\tl\tN\tNo\tP\tQ\tR\tR\tR\tSM\tTEL\tTM\tZ\tΩ\tZ\tK\tÅ\t'
    'B\tC\te\tE\tF\tM\to\tא\tב\tג\tד\ti\tFAX\tπ\tγ\tΓ\tΠ\t∑\tD\td\te\ti\tj\t1⁄3\t2⁄3\t1⁄5\t2⁄5\t3⁄5'
    '\t4⁄5\t1⁄6\t5⁄6\t1⁄8\t3⁄8\t5⁄8\t7⁄8\t1⁄\tI\tII\tIII\tIV\tV\tVI\tVII\tVIII\tIX\tX\tXI\tXII\tL\t'
    'C\tD\tM\ti\tii\tiii\tiv\tv\tvi\tvii\tviii\tix\tx\txi\txii\tl\tc\td\tm\t↚\t↛\t↮\t⇍\t⇎\t⇏'
    '\t∄\t∉\t∌\t∤\t∦\t∫∫\t∫∫∫\t∮∮\t∮∮∮\t≁\t≄\t≇\t≉\t≠\t≢\t≭\t≮\t≯\t≰\t≱\t≴\t≵\t≸'
    '\t≹\t⊀\t⊁\t⊄\t⊅\t⊈\t⊉\t⊬\t⊭\t⊮\t⊯\t⋠\t⋡\t⋢\t⋣\t⋪\t⋫\t⋬\t⋭\t〈\t〉\t1\t2\t3\t4'
    '\t5\t6\t7\t8\t9\t10\t11\t12\t13\t14\t15\t16\t17\t18\t19\t20\t(1)\t(2)\t(3)\t(4)\t(5)\t(6)\t(7)'
    '\t(8)\t(9)\t(10)\t(11)\t(12)\t(13)\t(14)\t(15)\t(16)\t(17)\t(18)\t(19)\t(20)\t1.\t2.\t3.\t4.\t'
    '5.\t6.\t7.\t8.\t9.\t10.\t11.\t12.\t13.\t14.\t15.\t16.\t17.\t18.\t19.\t20.\t(a)\t(b)\t(c)\t(d)'
    '\t(e)\t(f)\t(g)\t(h)\t(i)\t(j)\t(k)\t(l)\t(m)\t(n)\t(o)\t(p)\t(q)\t(r)\t(s)\t(t)\t(u)\t(v)\t(w'
    ')\t(x)\t(y)\t(z)\tA\tB\tC\tD\tE\tF\tG\tH\tI\tJ\tK\tL\tM\tN\tO\tP\tQ\tR\tS\tT\tU\tV\tW\tX\tY\tZ'
    '\ta\tb\tc\td\te\tf\tg\th\ti\tj\tk\tl\tm\tn\to\tp\tq\tr\ts\tt\tu\tv\tw\tx\ty\tz\t0\t∫∫∫∫\t::=\t'
    '==\t===\t⫝̸\tj\tV\tⵡ\t母\t龟\t一\t丨\t丶\t丿\t乙\t亅\t二\t亠\t人\t儿\t入\t八\t冂\t冖\t冫\t几\t凵\t刀\t力\t勹\t匕\t匚\t'
    '匸\t十\t卜\t卩\t厂\t厶\t又\t口\t囗\t土\t士\t夂\t夊\t夕\t大\t女\t子\t宀\t寸\t小\t尢\t尸\t屮\t山\t巛\t工\t己\t巾\t干\t幺\t广\t廴'
    '\t廾\t弋\t弓\t彐\t彡\t彳\t心\t戈\t戶\t手\t支\t攴\t文\t斗\t斤\t方\t无\t日\t曰\t月\t木\t欠\t止\t歹\t殳\t毋\t比\t毛\t氏\t气\t水'
    '\t火\t爪\t父\t爻\t爿\t片\t牙\t牛\t犬\t玄\t玉\t瓜\t瓦\t甘\t生\t用\t田\t疋\t疒\t癶\t白\t皮\t皿\t目\t矛\t矢\t石\t示\t禸\t禾\t穴'
    '\t立\t竹\t米\t糸\t缶\t网\t羊\t羽\t老\t而\t耒\t耳\t聿\t肉\t臣\t自\t至\t臼\t舌\t舛\t舟\t艮\t色\t艸\t虍\t虫\t血\t行\t衣\t襾\t見'
    '\t角\t言\t谷\t豆\t豕\t豸\t貝\t赤\t走\t足\t身\t車\t辛\t辰\t辵\t邑\t酉\t釆\t里\t金\t長\t門\t阜\t隶\t隹\t雨\t靑\t非\t面\t革\t韋'
    '\t韭\t音\t頁\t風\t飛\t食\t首\t香\t馬\t骨\t高\t髟\t鬥\t鬯\t鬲\t鬼\t魚\t鳥\t鹵\t鹿\t麥\t麻\t黃\t黍\t黑\t黹\t黽\t鼎\t鼓\t鼠\t鼻'
    '\t齊\t齒\t龍\t龜\t龠\t \t〒\t十\t卄\t卅\tが\tぎ\tぐ\tげ\tご\tざ\tじ\tず\tぜ\tぞ\tだ\tぢ\tづ\tで\tど\tば'
    '\tぱ\tび\tぴ\tぶ\tぷ\tべ\tぺ\tぼ\tぽ\tゔ\t ゙\t ゚\tゞ\tより\tガ\tギ\tグ\tゲ\tゴ\tザ\tジ\tズ\tゼ\t'
    'ゾ\tダ\tヂ\tヅ\tデ\tド\tバ\tパ\tビ\tピ\tブ\tプ\tベ\tペ\tボ\tポ\tヴ\tヷ\tヸ\tヹ\tヺ\tヾ\tコト\tᄀ'
    '\tᄁ\tᆪ\tᄂ\tᆬ\tᆭ\tᄃ\tᄄ\tᄅ\tᆰ\tᆱ\tᆲ\tᆳ\tᆴ\tᆵ\tᄚ\tᄆ\tᄇ\tᄈ\tᄡ\tᄉ\tᄊ\tᄋ\tᄌ\tᄍ\tᄎ\tᄏ\tᄐ\tᄑ\tᄒ\tᅡ\tᅢ'
    '\tᅣ\tᅤ\tᅥ\tᅦ\tᅧ\tᅨ\tᅩ\tᅪ\tᅫ\tᅬ\tᅭ\tᅮ\tᅯ\tᅰ\tᅱ\tᅲ\tᅳ\tᅴ\tᅵ\tᅠ\tᄔ\tᄕ\tᇇ\tᇈ\tᇌ\tᇎ\tᇓ\tᇗ\tᇙ\tᄜ\tᇝ'
    '\tᇟ\tᄝ\tᄞ\tᄠ\tᄢ\tᄣ\tᄧ\tᄩ\tᄫ\tᄬ\tᄭ\tᄮ\tᄯ\tᄲ\tᄶ\tᅀ\tᅇ\tᅌ\tᇱ\tᇲ\tᅗ\tᅘ\tᅙ\tᆄ\tᆅ\tᆈ\tᆑ\tᆒ\tᆔ\tᆞ\tᆡ'
    '\t一\t二\t三\t四\t上\t中\t下\t甲\t乙\t丙\t丁\t天\t地\t人\t(ᄀ)\t(ᄂ)\t(ᄃ)\t(ᄅ)\t(ᄆ)\t(ᄇ)\t(ᄉ)\t(ᄋ)\t(ᄌ)\t(ᄎ)\t'
    '(ᄏ)\t(ᄐ)\t(ᄑ)\t(ᄒ)\t(가)\t(나)\t(다)\t(라)\t(마)\t(바)\t(사)\t(아)\t(자)\t(차)\t(카)\t(타)\t(ᄑ'
    'ᅡ)\t(하)\t(주)\t(오전)\t(오후)\t(一)\t(二)\t(三)\t(四)\t(五)\t(六)\t(七)\t(八)\t(九)\t(十)\t(月)\t(火)\t('
    '水)\t(木)\t(金)\t(土)\t(日)\t(株)\t(有)\t(社)\t(名)\t(特)\t(財)\t(祝)\t(労)\t(代)\t(呼)\t(学)\t(監)\t(企)\t(資)\t'
    '(協)\t(祭)\t(休)\t(自)\t(至)\tPTE\t21\t22\t23\t24\t25\t26\t27\t28\t29\t30\t31\t32\t33\t34\t35\tᄀ\tᄂ'
    '\tᄃ\tᄅ\tᄆ\tᄇ\tᄉ\tᄋ\tᄌ\tᄎ\tᄏ\tᄐ\tᄑ\tᄒ\t가\t나\t다\t라\t마\t바\t사\t아\t자\t차\t카\t타\t파\t하\t'
    '참고\t주의\t우\t一\t二\t三\t四\t五\t六\t七\t八\t九\t十\t月\t火\t水\t木\t金\t土\t日\t株\t有\t社\t名\t特\t財\t祝\t労\t秘'
    '\t男\t女\t適\t優\t印\t注\t項\t休\t写\t正\t上\t中\t下\t左\t右\t医\t宗\t学\t監\t企\t資\t協\t夜\t36\t37\t38\t39\t40\t41'
    '\t42\t43\t44\t45\t46\t47\t48\t49\t50\t1月\t2月\t3月\t4月\t5月\t6月\t7月\t8月\t9月\t10月\t11月\t12月\tHg\te'
    'rg\teV\tLTD\tア\tイ\tウ\tエ\tオ\tカ\tキ\tク\tケ\tコ\tサ\tシ\tス\tセ\tソ\tタ\tチ\tツ\tテ\tト\tナ\tニ\tヌ\tネ\tノ\tハ\tヒ\t'
    'フ\tヘ\tホ\tマ\tミ\tム\tメ\tモ\tヤ\tユ\tヨ\tラ\tリ\tル\tレ\tロ\tワ\tヰ\tヱ\tヲ\tアパート\tアルファ\tアンペア\tアール\tイニング\tインチ\t'
    'ウォン\tエスクード\tエーカー\tオンス\tオーム\tカイリ\tカラット\tカロリー\tガロン\tガンマ\tギガ\tギニー\tキュリー\tギルダー\tキロ\tキログラム\tキロメートル'
    '\tキロワット\tグラム\tグラムトン\tクルゼイロ\tクローネ\tケース\tコルナ\tコーポ\tサイクル\tサンチーム\tシリング\tセンチ\tセント\tダース\tデシ\tドル\tトン'
    '\tナノ\tノット\tハイツ\tパーセント\tパーツ\tバーレル\tピアストル\tピクル\tピコ\tビル\tファラッド\tフィート\tブッシェル\tフラン\tヘクタール\tペソ\tペニヒ'
    '\tヘルツ\tペンス\tページ\tベータ\tポイント\tボルト\tホン\tポンド\tホール\tホーン\tマイクロ\tマイル\tマッハ\tマルク\tマンション\tミクロン\tミリ\tミリバー'
    'ル\tメガ\tメガトン\tメートル\tヤード\tヤール\tユアン\tリットル\tリラ\tルピー\tルーブル\tレム\tレントゲン\tワット\t0点\t1点\t2点\t3点\t4点\t5点'
    '\t6点\t7点\t8点\t9点\t10点\t11点\t12点\t13点\t14点\t15点\t16点\t17点\t18点\t19点\t20点\t21点\t22点\t23点\t24点\th'
    'Pa\tda\tAU\tbar\toV\tpc\tdm\tdm²\tdm³\tIU\t平成\t昭和\t大正\t明治\t株式会社\tpA\tnA\tμA\tmA\tkA\tKB\tMB\tG'
    'B\tcal\tkcal\tpF\tnF\tμF\tμg\tmg\tkg\tHz\tkHz\tMHz\tGHz\tTHz\tμℓ\tmℓ\tdℓ\tkℓ\tfm\tnm\tμm\tmm\t'
    'cm\tkm\tmm²\tcm²\tm²\tkm²\tmm³\tcm³\tm³\tkm³\tm∕s\tm∕s²\tPa\tkPa\tMPa\tGPa\trad\trad∕s\trad∕s²'
    '\tps\tns\tμs\tms\tpV\tnV\tμV\tmV\tkV\tMV\tpW\tnW\tμW\tmW\tkW\tMW\tkΩ\tMΩ\ta.m.\tBq\tcc\tcd\tC∕'
    'kg\tCo.\tdB\tGy\tha\tHP\tin\tKK\tKM\tkt\tlm\tln\tlog\tlx\tmb\tmil\tmol\tPH\tp.m.\tPPM\tPR\tsr'
    '\tSv\tWb\tV∕m\tA∕m\t1日\t2日\t3日\t4日\t5日\t6日\t7日\t8日\t9日\t10日\t11日\t12日\t13日\t14日\t15日\t16日\t17日'
    '\t18日\t19日\t20日\t21日\t22日\t23日\t24日\t25日\t26日\t27日\t28日\t29日\t30日\t31日\tgal\tꝯ\t豈\t更\t車\t賈\t滑'
    '\t串\t句\t龜\t龜\t契\t金\t喇\t奈\t懶\t癩\t羅\t蘿\t螺\t裸\t邏\t樂\t洛\t烙\t珞\t落\t酪\t駱\t亂\t卵\t欄\t爛\t蘭\t鸞\t嵐\t濫\t藍'
    '\t襤\t拉\t臘\t蠟\t廊\t朗\t浪\t狼\t郎\t來\t冷\t勞\t擄\t櫓\t爐\t盧\t老\t蘆\t虜\t路\t露\t魯\t鷺\t碌\t祿\t綠\t菉\t錄\t鹿\t論\t壟'
    '\t弄\t籠\t聾\t牢\t磊\t賂\t雷\t壘\t屢\t樓\t淚\t漏\t累\t縷\t陋\t勒\t肋\t凜\t凌\t稜\t綾\t菱\t陵\t讀\t拏\t樂\t諾\t丹\t寧\t怒\t率'
    '\t異\t北\t磻\t便\t復\t不\t泌\t數\t索\t參\t塞\t省\t葉\t說\t殺\t辰\t沈\t拾\t若\t掠\t略\t亮\t兩\t凉\t梁\t糧\t良\t諒\t量\t勵\t呂'
    '\t女\t廬\t旅\t濾\t礪\t閭\t驪\t麗\t黎\t力\t曆\t歷\t轢\t年\t憐\t戀\t撚\t漣\t煉\t璉\t秊\t練\t聯\t輦\t蓮\t連\t鍊\t列\t劣\t咽\t烈'
    '\t裂\t說\t廉\t念\t捻\t殮\t簾\t獵\t令\t囹\t寧\t嶺\t怜\t玲\t瑩\t羚\t聆\t鈴\t零\t靈\t領\t例\t禮\t醴\t隸\t惡\t了\t僚\t寮\t尿\t料'
    '\t樂\t燎\t療\t蓼\t遼\t龍\t暈\t阮\t劉\t杻\t柳\t流\t溜\t琉\t留\t硫\t紐\t類\t六\t戮\t陸\t倫\t崙\t淪\t輪\t律\t慄\t栗\t率\t隆\t利'
    '\t吏\t履\t易\t李\t梨\t泥\t理\t痢\t罹\t裏\t裡\t里\t離\t匿\t溺\t吝\t燐\t璘\t藺\t隣\t鱗\t麟\t林\t淋\t臨\t立\t笠\t粒\t狀\t炙\t識'
    '\t什\t茶\t刺\t切\t度\t拓\t糖\t宅\t洞\t暴\t輻\t行\t降\t見\t廓\t兀\t嗀\t塚\t晴\t凞\t猪\t益\t礼\t神\t祥\t福\t靖\t精\t羽\t蘒\t諸'
    '\t逸\t都\t飯\t飼\t館\t鶴\t侮\t僧\t免\t勉\t勤\t卑\t喝\t嘆\t器\t塀\t墨\t層\t屮\t悔\t慨\t憎\t懲\t敏\t既\t暑\t梅\t海\t渚\t漢\t煮'
    '\t爫\t琢\t碑\t社\t祉\t祈\t祐\t祖\t祝\t禍\t禎\t穀\t突\t節\t練\t縉\t繁\t署\t者\t臭\t艹\t艹\t著\t褐\t視\t謁\t謹\t賓\t贈\t辶\t逸'
    '\t難\t響\t頻\t並\t况\t全\t侀\t充\t冀\t勇\t勺\t喝\t啕\t喙\t嗢\t塚\t墳\t奄\t奔\t婢\t嬨\t廒\t廙\t彩\t徭\t惘\t慎\t愈\t憎\t慠\t懲'
    '\t戴\t揄\t搜\t摒\t敖\t晴\t朗\t望\t杖\t歹\t殺\t流\t滛\t滋\t漢\t瀞\t煮\t瞧\t爵\t犯\t猪\t瑱\t甆\t画\t瘝\t瘟\t益\t盛\t直\t睊\t着'
    '\t磌\t窱\t節\t类\t絛\t練\t缾\t者\t荒\t華\t蝹\t襁\t覆\t視\t調\t諸\t請\t謁\t諾\t諭\t謹\t變\t贈\t輸\t遲\t醙\t鉶\t陼\t難\t靖\t韛'
    '\t響\t頋\t頻\t鬒\t龜\t⊄A\t⊄4\t⌽5\t㮝\t䀘\t䀹\t┤9\t◍0\t⟭3\t齃\t龎\tff\tfi\tfl\tffi\tffl\tſt\tst\tմն\tմե\t'
    'մի\tվն\tմխ\tע\tא\tד\tה\tכ\tל\tם\tר\tת\t+\tאל\tٱ\tٱ\tٻ\tٻ\tٻ\tٻ\tپ\tپ\tپ\tپ\tڀ\tڀ\tڀ\tڀ\tٺ\tٺ\t'
    'ٺ\tٺ\tٿ\tٿ\tٿ\tٿ\tٹ\tٹ\tٹ\tٹ\tڤ\tڤ\tڤ\tڤ\tڦ\tڦ\tڦ\tڦ\tڄ\tڄ\tڄ\tڄ\tڃ\tڃ\tڃ\tڃ\tچ\tچ\tچ\tچ\tڇ\tڇ'
    '\tڇ\tڇ\tڍ\tڍ\tڌ\tڌ\tڎ\tڎ\tڈ\tڈ\tژ\tژ\tڑ\tڑ\tک\tک\tک\tک\tگ\tگ\tگ\tگ\tڳ\tڳ\tڳ\tڳ\tڱ\tڱ\tڱ\tڱ\tں'
    '\tں\tڻ\tڻ\tڻ\tڻ\tۀ\tۀ\tہ\tہ\tہ\tہ\tھ\tھ\tھ\tھ\tے\tے\tۓ\tۓ\tڭ\tڭ\tڭ\tڭ\tۇ\tۇ\tۆ\tۆ\tۈ\tۈ\tٷ\tۋ'
    '\tۋ\tۅ\tۅ\tۉ\tۉ\tې\tې\tې\tې\tى\tى\tئا\tئا\tئە\tئە\tئو\tئو\tئۇ\tئۇ\tئۆ\tئۆ\tئۈ\tئۈ\tئې\tئې\tئې'
    '\tئى\tئى\tئى\tی\tی\tی\tی\tئج\tئح\tئم\tئى\tئي\tبج\tبح\tبخ\tبم\tبى\tبي\tتج\tتح\tتخ\tتم\tتى\tتي\t'
    'ثج\tثم\tثى\tثي\tجح\tجم\tحج\tحم\tخج\tخح\tخم\tسج\tسح\tسخ\tسم\tصح\tصم\tضج\tضح\tضخ\tضم\tطح\tطم\tظم'
    '\tعج\tعم\tغج\tغم\tفج\tفح\tفخ\tفم\tفى\tفي\tقح\tقم\tقى\tقي\tكا\tكج\tكح\tكخ\tكل\tكم\tكى\tكي\tلج\t'
    'لح\tلخ\tلم\tلى\tلي\tمج\tمح\tمخ\tمم\tمى\tمي\tنج\tنح\tنخ\tنم\tنى\tني\tهج\tهم\tهى\tهي\tيج\tيح\tيخ'
    '\tيم\tيى\tيي\tذٰ\tرٰ\tىٰ\t ٌّ\t ٍّ\t َّ\t ُّ\t ِّ\t ّٰ\tئر\tئز\tئم\tئن\tئى\tئي\tبر\tبز\tبم\tبن'
    '\tبى\tبي\tتر\tتز\tتم\tتن\tتى\tتي\tثر\tثز\tثم\tثن\tثى\tثي\tفى\tفي\tقى\tقي\tكا\tكل\tكم\tكى\tكي\t'
    'لم\tلى\tلي\tما\tمم\tنر\tنز\tنم\tنن\tنى\tني\tىٰ\tير\tيز\tيم\tين\tيى\tيي\tئج\tئح\tئخ\tئم\tئه\tبج'
    '\tبح\tبخ\tبم\tبه\tتج\tتح\tتخ\tتم\tته\tثم\tجح\tجم\tحج\tحم\tخج\tخم\tسج\tسح\tسخ\tسم\tصح\tصخ\tصم\t'
    'ضج\tضح\tضخ\tضم\tطح\tظم\tعج\tعم\tغج\tغم\tفج\tفح\tفخ\tفم\tقح\tقم\tكج\tكح\tكخ\tكل\tكم\tلج\tلح\tلخ'
    '\tلم\tله\tمج\tمح\tمخ\tمم\tنج\tنح\tنخ\tنم\tنه\tهج\tهم\tهٰ\tيج\tيح\tيخ\tيم\tيه\tئم\tئه\tبم\tبه\t'
    'تم\tته\tثم\tثه\tسم\tسه\tشم\tشه\tكل\tكم\tلم\tنم\tنه\tيم\tيه\tـَّ\tـُّ\tـِّ\tطى\tطي\tعى\tعي\tغى'
    '\tغي\tسى\tسي\tشى\tشي\tحى\tحي\tجى\tجي\tخى\tخي\tصى\tصي\tضى\tضي\tشج\tشح\tشخ\tشم\tشر\tسر\tصر\tضر\t'
    'طى\tطي\tعى\tعي\tغى\tغي\tسى\tسي\tشى\tشي\tحى\tحي\tجى\tجي\tخى\tخي\tصى\tصي\tضى\tضي\tشج\tشح\tشخ\tشم'
    '\tشر\tسر\tصر\tضر\tشج\tشح\tشخ\tشم\tسه\tشه\tطم\tسج\tسح\tسخ\tشج\tشح\tشخ\tطم\tظم\tاً\tاً\tتجم\tتحج'
    '\tتحج\tتحم\tتخم\tتمج\tتمح\tتمخ\tجمح\tجمح\tحمي\tحمى\tسحج\tسجح\tسجى\tسمح\tسمح\tسمج\tسمم\tسمم\tصح'
    'ح\tصحح\tصمم\tشحم\tشحم\tشجي\tشمخ\tشمخ\tشمم\tشمم\tضحى\tضخم\tضخم\tطمح\tطمح\tطمم\tطمي\tعجم\tعمم\tع'
    'مم\tعمى\tغمم\tغمي\tغمى\tفخم\tفخم\tقمح\tقمم\tلحم\tلحي\tلحى\tلجج\tلجج\tلخم\tلخم\tلمح\tلمح\tمحج\t'
    'محم\tمحي\tمجح\tمجم\tمخج\tمخم\tمجخ\tهمج\tهمم\tنحم\tنحى\tنجم\tنجم\tنجى\tنمي\tنمى\tيمم\tيمم\tبخي'
    '\tتجي\tتجى\tتخي\tتخى\tتمي\tتمى\tجمي\tجحى\tجمى\tسخى\tصحي\tشحي\tضحي\tلجي\tلمي\tيحي\tيجي\tيمي\tمم'
    'ي\tقمي\tنحي\tقمح\tلحم\tعمي\tكمي\tنجح\tمخي\tلجم\tكمم\tلجم\tنجح\tجحي\tحجي\tمجي\tفمي\tبحي\tكمم\tع'
    'جم\tصمم\tسخي\tنجي\tصلے\tقلے\tالله\tاكبر\tمحمد\tصلعم\tرسول\tعليه\tوسلم\tصلى\tصلى الله عليه وسلم'
    '\tجل جلاله\tریال\t,\t、\t。\t:\t;\t!\t?\t〖\t〗\t…\t‥\t—\t–\t_\t_\t(\t)\t{\t}\t〔\t〕\t【\t】\t《\t》\t〈'
    '\t〉\t「\t」\t『\t』\t[\t]\t‾\t‾\t‾\t‾\t_\t_\t_\t,\t、\t.\t;\t:\t?\t!\t—\t(\t)\t{\t}\t〔\t〕\t#\t&\t*'
    '\t+\t-\t<\t>\t=\t\\\t$\t%\t@\t ً\tـً\t ٌ\t ٍ\t َ\tـَ\t ُ\tـُ\t ِ\tـِ\t ّ\tـّ\t ْ\tـْ\tء\tآ\tآ'
    '\tأ\tأ\tؤ\tؤ\tإ\tإ\tئ\tئ\tئ\tئ\tا\tا\tب\tب\tب\tب\tة\tة\tت\tت\tت\tت\tث\tث\tث\tث\tج\tج\tج\tج\tح'
    '\tح\tح\tح\tخ\tخ\tخ\tخ\tد\tد\tذ\tذ\tر\tر\tز\tز\tس\tس\tس\tس\tش\tش\tش\tش\tص\tص\tص\tص\tض\tض\tض\tض'
    '\tط\tط\tط\tط\tظ\tظ\tظ\tظ\tع\tع\tع\tع\tغ\tغ\tغ\tغ\tف\tف\tف\tف\tق\tق\tق\tق\tك\tك\tك\tك\tل\tل\tل'
    '\tل\tم\tم\tم\tم\tن\tن\tن\tن\tه\tه\tه\tه\tو\tو\tى\tى\tي\tي\tي\tي\tلآ\tلآ\tلأ\tلأ\tلإ\tلإ\tلا\tل'
    'ا\t!\t"\t#\t$\t%\t&\t\'\t(\t)\t*\t+\t,\t-\t.\t/\t0\t1\t2\t3\t4\t5\t6\t7\t8\t9\t:\t;\t<\t=\t>\t'
    '?\t@\tA\tB\tC\tD\tE\tF\tG\tH\tI\tJ\tK\tL\tM\tN\tO\tP\tQ\tR\tS\tT\tU\tV\tW\tX\tY\tZ\t[\t\\\t]\t'
    '^\t_\t`\ta\tb\tc\td\te\tf\tg\th\ti\tj\tk\tl\tm\tn\to\tp\tq\tr\ts\tt\tu\tv\tw\tx\ty\tz\t{\t|\t}'
    '\t~\t⦅\t⦆\t。\t「\t」\t、\t・\tヲ\tァ\tィ\tゥ\tェ\tォ\tャ\tュ\tョ\tッ\tー\tア\tイ\tウ\tエ\tオ\tカ\tキ\tク\tケ\tコ\tサ\tシ'
    '\tス\tセ\tソ\tタ\tチ\tツ\tテ\tト\tナ\tニ\tヌ\tネ\tノ\tハ\tヒ\tフ\tヘ\tホ\tマ\tミ\tム\tメ\tモ\tヤ\tユ\tヨ\tラ\tリ\tル\tレ\tロ'
    '\tワ\tン\t゙\t゚\tㅤ\tㄱ\tㄲ\tㄳ\tㄴ\tㄵ\tㄶ\tㄷ\tㄸ\tㄹ\tㄺ\tㄻ\tㄼ\tㄽ\tㄾ\tㄿ\tㅀ\tㅁ\tㅂ\tㅃ\tㅄ\tㅅ\tㅆ\tㅇ\tㅈ\tㅉ\tㅊ'
    '\tㅋ\tㅌ\tㅍ\tㅎ\tㅏ\tㅐ\tㅑ\tㅒ\tㅓ\tㅔ\tㅕ\tㅖ\tㅗ\tㅘ\tㅙ\tㅚ\tㅛ\tㅜ\tㅝ\tㅞ\tㅟ\tㅠ\tㅡ\tㅢ\tㅣ\t¢\t£\t¬\t¯\t¦\t¥'
    '\t₩\t│\t←\t↑\t→\t↓\t■\t○'
)
    __values: str = (
    '\xa0¨ª¯²³´µ¸¹º¼½¾ÀÁÂÃÄÅÇÈÉÊËÌÍÎÏÑÒÓÔÕÖÙÚÛÜÝàáâãäåçèéêëìíîïñòóôõöùúûüýÿĀāĂăĄąĆćĈĉĊċČčĎďĒēĔĕĖėĘę'
    'ĚěĜĝĞğĠġĢģĤĥĨĩĪīĬĭĮįİĲĳĴĵĶķĹĺĻļĽľĿŀŃńŅņŇňŉŌōŎŏŐőŔŕŖŗŘřŚśŜŝŞşŠšŢţŤťŨũŪūŬŭŮůŰűŲųŴŵŶŷŸŹźŻżŽžſƠơƯư'
    'ǄǅǆǇǈǉǊǋǌǍǎǏǐǑǒǓǔǕǖǗǘǙǚǛǜǞǟǠǡǢǣǦǧǨǩǪǫǬǭǮǯǰǱǲǳǴǵǸǹǺǻǼǽǾǿȀȁȂȃȄȅȆȇȈȉȊȋȌȍȎȏȐȑȒȓȔȕȖȗȘșȚțȞȟȦȧȨȩȪȫȬȭȮ'
    'ȯȰȱȲȳʰʱʲʳʴʵʶʷʸ˘˙˚˛˜˝ˠˡˢˣˤ̀́̓̈́ʹͺ;΄΅Ά·ΈΉΊΌΎΏΐΪΫάέήίΰϊϋόύώϐϑϒϓϔϕϖϰϱϲϴϵϹЀЁЃЇЌЍЎЙйѐёѓїќѝўѶѷӁӂӐӑӒӓӖӗ'
    'ӚӛӜӝӞӟӢӣӤӥӦӧӪӫӬӭӮӯӰӱӲӳӴӵӸӹևآأؤإئٵٶٷٸۀۂۓऩऱऴোৌୈୋୌஔொோௌైೀೇೈೊೋൊോൌේොෝෞำຳໜໝ༌ཱཱིུཷཹཱྀဦჼᬆᬈᬊᬌᬎᬒᬻᬽᭀᭁᭃᴬᴭᴮᴰᴱᴲᴳ'
    'ᴴᴵᴶᴷᴸᴹᴺᴼᴽᴾᴿᵀᵁᵂᵃᵄᵅᵆᵇᵈᵉᵊᵋᵌᵍᵏᵐᵑᵒᵓᵔᵕᵖᵗᵘᵙᵚᵛᵜᵝᵞᵟᵠᵡᵢᵣᵤᵥᵦᵧᵨᵩᵪᵸᶛᶜᶝᶞᶟᶠᶡᶢᶣᶤᶥᶦᶧᶨᶩᶪᶫᶬᶭᶮᶯᶰᶱᶲᶳᶴᶵᶶᶷᶸᶹᶺᶻᶼᶽᶾᶿḀḁḂ'
    'ḃḄḅḆḇḈḉḊḋḌḍḎḏḐḑḒḓḔḕḖḗḘḙḚḛḜḝḞḟḠḡḢḣḤḥḦḧḨḩḪḫḬḭḮḯḰḱḲḳḴḵḶḷḸḹḺḻḼḽḾḿṀṁṂṃṄṅṆṇṈṉṊṋṌṍṎṏṐṑṒṓṔṕṖṗṘṙṚṛṜṝṞṟṠ'
    'ṡṢṣṤṥṦṧṨṩṪṫṬṭṮṯṰṱṲṳṴṵṶṷṸṹṺṻṼṽṾṿẀẁẂẃẄẅẆẇẈẉẊẋẌẍẎẏẐẑẒẓẔẕẖẗẘẙẚẛẠạẢảẤấẦầẨẩẪẫẬậẮắẰằẲẳẴẵẶặẸẹẺẻẼẽẾếỀềỂ'
    'ểỄễỆệỈỉỊịỌọỎỏỐốỒồỔổỖỗỘộỚớỜờỞởỠỡỢợỤụỦủỨứỪừỬửỮữỰựỲỳỴỵỶỷỸỹἀἁἂἃἄἅἆἇἈἉἊἋἌἍἎἏἐἑἒἓἔἕἘἙἚἛἜἝἠἡἢἣἤἥἦἧἨἩἪ'
    'ἫἬἭἮἯἰἱἲἳἴἵἶἷἸἹἺἻἼἽἾἿὀὁὂὃὄὅὈὉὊὋὌὍὐὑὒὓὔὕὖὗὙὛὝὟὠὡὢὣὤὥὦὧὨὩὪὫὬὭὮὯὰάὲέὴήὶίὸόὺύὼώᾀᾁᾂᾃᾄᾅᾆᾇᾈᾉᾊᾋᾌᾍᾎᾏᾐᾑᾒ'
    'ᾓᾔᾕᾖᾗᾘᾙᾚᾛᾜᾝᾞᾟᾠᾡᾢᾣᾤᾥᾦᾧᾨᾩᾪᾫᾬᾭᾮᾯᾰᾱᾲᾳᾴᾶᾷᾸᾹᾺΆᾼ᾽ι᾿῀῁ῂῃῄῆῇῈΈῊΉῌ῍῎῏ῐῑῒΐῖῗῘῙῚΊ῝῞῟ῠῡῢΰῤῥῦῧῨῩῪΎῬ῭΅`ῲῳῴῶῷῸ'
    'ΌῺΏῼ´῾\u2000\u2001\u2002\u2003\u2004\u2005\u2006\u2007\u2008\u2009\u200a‑‗․‥…\u202f″‴‶‷‼‾⁇⁈⁉⁗'
    '\u205f⁰ⁱ⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾ⁿ₀₁₂₃₄₅₆₇₈₉₊₋₌₍₎ₐₑₒₓₔ₨℀℁ℂ℃℅℆ℇ℉ℊℋℌℍℎℏℐℑℒℓℕ№ℙℚℛℜℝ℠℡™ℤΩℨKÅℬℭℯℰℱℳℴℵℶℷℸℹ℻ℼℽℾℿ⅀ⅅⅆ'
    'ⅇⅈⅉ⅓⅔⅕⅖⅗⅘⅙⅚⅛⅜⅝⅞⅟ⅠⅡⅢⅣⅤⅥⅦⅧⅨⅩⅪⅫⅬⅭⅮⅯⅰⅱⅲⅳⅴⅵⅶⅷⅸⅹⅺⅻⅼⅽⅾⅿ↚↛↮⇍⇎⇏∄∉∌∤∦∬∭∯∰≁≄≇≉≠≢≭≮≯≰≱≴≵≸≹⊀⊁⊄⊅⊈⊉⊬⊭⊮⊯⋠⋡⋢⋣⋪⋫'
    '⋬⋭〈〉①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳⑴⑵⑶⑷⑸⑹⑺⑻⑼⑽⑾⑿⒀⒁⒂⒃⒄⒅⒆⒇⒈⒉⒊⒋⒌⒍⒎⒏⒐⒑⒒⒓⒔⒕⒖⒗⒘⒙⒚⒛⒜⒝⒞⒟⒠⒡⒢⒣⒤⒥⒦⒧⒨⒩⒪⒫⒬⒭⒮⒯⒰⒱⒲⒳⒴⒵ⒶⒷⒸⒹ'
    'ⒺⒻⒼⒽⒾⒿⓀⓁⓂⓃⓄⓅⓆⓇⓈⓉⓊⓋⓌⓍⓎⓏⓐⓑⓒⓓⓔⓕⓖⓗⓘⓙⓚⓛⓜⓝⓞⓟⓠⓡⓢⓣⓤⓥⓦⓧⓨⓩ⓪⨌⩴⩵⩶⫝̸ⱼⱽⵯ⺟⻳⼀⼁⼂⼃⼄⼅⼆⼇⼈⼉⼊⼋⼌⼍⼎⼏⼐⼑⼒⼓⼔⼕⼖⼗⼘⼙⼚⼛⼜⼝⼞⼟⼠⼡⼢'
    '⼣⼤⼥⼦⼧⼨⼩⼪⼫⼬⼭⼮⼯⼰⼱⼲⼳⼴⼵⼶⼷⼸⼹⼺⼻⼼⼽⼾⼿⽀⽁⽂⽃⽄⽅⽆⽇⽈⽉⽊⽋⽌⽍⽎⽏⽐⽑⽒⽓⽔⽕⽖⽗⽘⽙⽚⽛⽜⽝⽞⽟⽠⽡⽢⽣⽤⽥⽦⽧⽨⽩⽪⽫⽬⽭⽮⽯⽰⽱⽲⽳⽴⽵⽶⽷⽸⽹⽺⽻⽼⽽⽾⽿⾀'
    '⾁⾂⾃⾄⾅⾆⾇⾈⾉⾊⾋⾌⾍⾎⾏⾐⾑⾒⾓⾔⾕⾖⾗⾘⾙⾚⾛⾜⾝⾞⾟⾠⾡⾢⾣⾤⾥⾦⾧⾨⾩⾪⾫⾬⾭⾮⾯⾰⾱⾲⾳⾴⾵⾶⾷⾸⾹⾺⾻⾼⾽⾾⾿⿀⿁⿂⿃⿄⿅⿆⿇⿈⿉⿊⿋⿌⿍⿎⿏⿐⿑⿒⿓⿔⿕\u3000〶〸〹'
    '〺がぎぐげござじずぜぞだぢづでどばぱびぴぶぷべぺぼぽゔ゛゜ゞゟガギグゲゴザジズゼゾダヂヅデドバパビピブプベペボポヴヷヸヹヺヾヿㄱㄲㄳㄴㄵㄶㄷㄸㄹㄺㄻㄼㄽㄾㄿㅀㅁㅂㅃㅄㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎㅏ'
    'ㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣㅤㅥㅦㅧㅨㅩㅪㅫㅬㅭㅮㅯㅰㅱㅲㅳㅴㅵㅶㅷㅸㅹㅺㅻㅼㅽㅾㅿㆀㆁㆂㆃㆄㆅㆆㆇㆈㆉㆊㆋㆌㆍㆎ㆒㆓㆔㆕㆖㆗㆘㆙㆚㆛㆜㆝㆞㆟㈀㈁㈂㈃㈄㈅㈆㈇㈈㈉㈊㈋㈌㈍㈎㈏㈐'
    '㈑㈒㈓㈔㈕㈖㈗㈘㈙㈚㈛㈜㈝㈞㈠㈡㈢㈣㈤㈥㈦㈧㈨㈩㈪㈫㈬㈭㈮㈯㈰㈱㈲㈳㈴㈵㈶㈷㈸㈹㈺㈻㈼㈽㈾㈿㉀㉁㉂㉃㉐㉑㉒㉓㉔㉕㉖㉗㉘㉙㉚㉛㉜㉝㉞㉟㉠㉡㉢㉣㉤㉥㉦㉧㉨㉩㉪㉫㉬㉭㉮㉯㉰㉱㉲㉳㉴㉵㉶㉷㉸㉹㉺㉻'
    '㉼㉽㉾㊀㊁㊂㊃㊄㊅㊆㊇㊈㊉㊊㊋㊌㊍㊎㊏㊐㊑㊒㊓㊔㊕㊖㊗㊘㊙㊚㊛㊜㊝㊞㊟㊠㊡㊢㊣㊤㊥㊦㊧㊨㊩㊪㊫㊬㊭㊮㊯㊰㊱㊲㊳㊴㊵㊶㊷㊸㊹㊺㊻㊼㊽㊾㊿㋀㋁㋂㋃㋄㋅㋆㋇㋈㋉㋊㋋㋌㋍㋎㋏㋐㋑㋒㋓㋔㋕㋖㋗㋘㋙㋚'
    '㋛㋜㋝㋞㋟㋠㋡㋢㋣㋤㋥㋦㋧㋨㋩㋪㋫㋬㋭㋮㋯㋰㋱㋲㋳㋴㋵㋶㋷㋸㋹㋺㋻㋼㋽㋾㌀㌁㌂㌃㌄㌅㌆㌇㌈㌉㌊㌋㌌㌍㌎㌏㌐㌑㌒㌓㌔㌕㌖㌗㌘㌙㌚㌛㌜㌝㌞㌟㌠㌡㌢㌣㌤㌥㌦㌧㌨㌩㌪㌫㌬㌭㌮㌯㌰㌱㌲㌳㌴㌵㌶㌷㌸㌹'
    '㌺㌻㌼㌽㌾㌿㍀㍁㍂㍃㍄㍅㍆㍇㍈㍉㍊㍋㍌㍍㍎㍏㍐㍑㍒㍓㍔㍕㍖㍗㍘㍙㍚㍛㍜㍝㍞㍟㍠㍡㍢㍣㍤㍥㍦㍧㍨㍩㍪㍫㍬㍭㍮㍯㍰㍱㍲㍳㍴㍵㍶㍷㍸㍹㍺㍻㍼㍽㍾㍿㎀㎁㎂㎃㎄㎅㎆㎇㎈㎉㎊㎋㎌㎍㎎㎏㎐㎑㎒㎓㎔㎕㎖㎗'
    '㎘㎙㎚㎛㎜㎝㎞㎟㎠㎡㎢㎣㎤㎥㎦㎧㎨㎩㎪㎫㎬㎭㎮㎯㎰㎱㎲㎳㎴㎵㎶㎷㎸㎹㎺㎻㎼㎽㎾㎿㏀㏁㏂㏃㏄㏅㏆㏇㏈㏉㏊㏋㏌㏍㏎㏏㏐㏑㏒㏓㏔㏕㏖㏗㏘㏙㏚㏛㏜㏝㏞㏟㏠㏡㏢㏣㏤㏥㏦㏧㏨㏩㏪㏫㏬㏭㏮㏯㏰㏱㏲㏳㏴㏵'
    '㏶㏷㏸㏹㏺㏻㏼㏽㏾㏿ꝰ豈更車賈滑串句龜龜契金喇奈懶癩羅蘿螺裸邏樂洛烙珞落酪駱亂卵欄爛蘭鸞嵐濫藍襤拉臘蠟廊朗浪狼郎來冷勞擄櫓爐盧老蘆虜路露魯鷺碌祿綠菉錄鹿論壟弄籠聾牢磊賂雷壘屢樓淚漏累縷陋勒'
    '肋凜凌稜綾菱陵讀拏樂諾丹寧怒率異北磻便復不泌數索參塞省葉說殺辰沈拾若掠略亮兩凉梁糧良諒量勵呂女廬旅濾礪閭驪麗黎力曆歷轢年憐戀撚漣煉璉秊練聯輦蓮連鍊列劣咽烈裂說廉念捻殮簾獵令囹寧嶺怜玲瑩羚聆'
    '鈴零靈領例禮醴隸惡了僚寮尿料樂燎療蓼遼龍暈阮劉杻柳流溜琉留硫紐類六戮陸倫崙淪輪律慄栗率隆利吏履易李梨泥理痢罹裏裡里離匿溺吝燐璘藺隣鱗麟林淋臨立笠粒狀炙識什茶刺切度拓糖宅洞暴輻行降見廓兀嗀塚'
    '晴凞猪益礼神祥福靖精羽蘒諸逸都飯飼館鶴侮僧免勉勤卑喝嘆器塀墨層屮悔慨憎懲敏既暑梅海渚漢煮爫琢碑社祉祈祐祖祝禍禎穀突節練縉繁署者臭艹艹著褐視謁謹賓贈辶逸難響頻並况全侀充冀勇勺喝啕喙嗢塚墳奄奔'
    '婢嬨廒廙彩徭惘慎愈憎慠懲戴揄搜摒敖晴朗望杖歹殺流滛滋漢瀞煮瞧爵犯猪瑱甆画瘝瘟益盛直睊着磌窱節类絛練缾者荒華蝹襁覆視調諸請謁諾諭謹變贈輸遲醙鉶陼難靖韛響頋頻鬒龜𢡊𢡄𣏕㮝䀘䀹𥉉𥳐𧻓齃龎ﬀﬁﬂﬃ'
    'ﬄﬅﬆﬓﬔﬕﬖﬗﬠﬡﬢﬣﬤﬥﬦﬧﬨ﬩ﭏﭐﭑﭒﭓﭔﭕﭖﭗﭘﭙﭚﭛﭜﭝﭞﭟﭠﭡﭢﭣﭤﭥﭦﭧﭨﭩﭪﭫﭬﭭﭮﭯﭰﭱﭲﭳﭴﭵﭶﭷﭸﭹﭺﭻﭼﭽﭾﭿﮀﮁﮂﮃﮄﮅﮆﮇﮈﮉﮊﮋﮌﮍﮎﮏﮐﮑﮒﮓﮔﮕﮖﮗﮘﮙﮚ'
    'ﮛﮜﮝﮞﮟﮠﮡﮢﮣﮤﮥﮦﮧﮨﮩﮪﮫﮬﮭﮮﮯﮰﮱﯓﯔﯕﯖﯗﯘﯙﯚﯛﯜﯝﯞﯟﯠﯡﯢﯣﯤﯥﯦﯧﯨﯩﯪﯫﯬﯭﯮﯯﯰﯱﯲﯳﯴﯵﯶﯷﯸﯹﯺﯻﯼﯽﯾﯿﰀﰁﰂﰃﰄﰅﰆﰇﰈﰉﰊﰋﰌﰍﰎﰏﰐﰑﰒﰓﰔﰕﰖﰗﰘﰙ'
    'ﰚﰛﰜﰝﰞﰟﰠﰡﰢﰣﰤﰥﰦﰧﰨﰩﰪﰫﰬﰭﰮﰯﰰﰱﰲﰳﰴﰵﰶﰷﰸﰹﰺﰻﰼﰽﰾﰿﱀﱁﱂﱃﱄﱅﱆﱇﱈﱉﱊﱋﱌﱍﱎﱏﱐﱑﱒﱓﱔﱕﱖﱗﱘﱙﱚﱛﱜﱝﱞﱟﱠﱡﱢﱣﱤﱥﱦﱧﱨﱩﱪﱫﱬﱭﱮﱯﱰﱱﱲﱳﱴﱵﱶﱷ'
    'ﱸﱹﱺﱻﱼﱽﱾﱿﲀﲁﲂﲃﲄﲅﲆﲇﲈﲉﲊﲋﲌﲍﲎﲏﲐﲑﲒﲓﲔﲕﲖﲗﲘﲙﲚﲛﲜﲝﲞﲟﲠﲡﲢﲣﲤﲥﲦﲧﲨﲩﲪﲫﲬﲭﲮﲯﲰﲱﲲﲳﲴﲵﲶﲷﲸﲹﲺﲻﲼﲽﲾﲿﳀﳁﳂﳃﳄﳅﳆﳇﳈﳉﳊﳋﳌﳍﳎﳏﳐﳑﳒﳓﳔﳕ'
    'ﳖﳗﳘﳙﳚﳛﳜﳝﳞﳟﳠﳡﳢﳣﳤﳥﳦﳧﳨﳩﳪﳫﳬﳭﳮﳯﳰﳱﳲﳳﳴﳵﳶﳷﳸﳹﳺﳻﳼﳽﳾﳿﴀﴁﴂﴃﴄﴅﴆﴇﴈﴉﴊﴋﴌﴍﴎﴏﴐﴑﴒﴓﴔﴕﴖﴗﴘﴙﴚﴛﴜﴝﴞﴟﴠﴡﴢﴣﴤﴥﴦﴧﴨﴩﴪﴫﴬﴭﴮﴯﴰﴱﴲﴳ'
    'ﴴﴵﴶﴷﴸﴹﴺﴻﴼﴽﵐﵑﵒﵓﵔﵕﵖﵗﵘﵙﵚﵛﵜﵝﵞﵟﵠﵡﵢﵣﵤﵥﵦﵧﵨﵩﵪﵫﵬﵭﵮﵯﵰﵱﵲﵳﵴﵵﵶﵷﵸﵹﵺﵻﵼﵽﵾﵿﶀﶁﶂﶃﶄﶅﶆﶇﶈﶉﶊﶋﶌﶍﶎﶏﶒﶓﶔﶕﶖﶗﶘﶙﶚﶛﶜﶝﶞﶟﶠﶡﶢﶣﶤﶥ'
    'ﶦﶧﶨﶩﶪﶫﶬﶭﶮﶯﶰﶱﶲﶳﶴﶵﶶﶷﶸﶹﶺﶻﶼﶽﶾﶿﷀﷁﷂﷃﷄﷅﷆﷇﷰﷱﷲﷳﷴﷵﷶﷷﷸﷹﷺﷻ﷼︐︑︒︓︔︕︖︗︘︙︰︱︲︳︴︵︶︷︸︹︺︻︼︽︾︿﹀﹁﹂﹃﹄﹇﹈﹉﹊﹋﹌﹍﹎﹏﹐﹑﹒﹔﹕﹖﹗'
    '﹘﹙﹚﹛﹜﹝﹞﹟﹠﹡﹢﹣﹤﹥﹦﹨﹩﹪﹫ﹰﹱﹲﹴﹶﹷﹸﹹﹺﹻﹼﹽﹾﹿﺀﺁﺂﺃﺄﺅﺆﺇﺈﺉﺊﺋﺌﺍﺎﺏﺐﺑﺒﺓﺔﺕﺖﺗﺘﺙﺚﺛﺜﺝﺞﺟﺠﺡﺢﺣﺤﺥﺦﺧﺨﺩﺪﺫﺬﺭﺮﺯﺰﺱﺲﺳﺴﺵﺶﺷﺸﺹﺺﺻﺼ'
    'ﺽﺾﺿﻀﻁﻂﻃﻄﻅﻆﻇﻈﻉﻊﻋﻌﻍﻎﻏﻐﻑﻒﻓﻔﻕﻖﻗﻘﻙﻚﻛﻜﻝﻞﻟﻠﻡﻢﻣﻤﻥﻦﻧﻨﻩﻪﻫﻬﻭﻮﻯﻰﻱﻲﻳﻴﻵﻶﻷﻸﻹﻺﻻﻼ！＂＃＄％＆＇（）＊＋，－．／０１２３４５６７８９：；＜＝＞'
    '？＠ＡＢＣＤＥＦＧＨＩＪＫＬＭＮＯＰＱＲＳＴＵＶＷＸＹＺ［＼］＾＿｀ａｂｃｄｅｆｇｈｉｊｋｌｍｎｏｐｑｒｓｔｕｖｗｘｙｚ｛｜｝～｟｠｡｢｣､･ｦｧｨｩｪｫｬｭｮｯｰｱｲｳｴｵｶｷｸｹｺｻｼ'
    'ｽｾｿﾀﾁﾂﾃﾄﾅﾆﾇﾈﾉﾊﾋﾌﾍﾎﾏﾐﾑﾒﾓﾔﾕﾖﾗﾘﾙﾚﾛﾜﾝﾞﾟﾠﾡﾢﾣﾤﾥﾦﾧﾨﾩﾪﾫﾬﾭﾮﾯﾰﾱﾲﾳﾴﾵﾶﾷﾸﾹﾺﾻﾼﾽﾾￂￃￄￅￆￇￊￋￌￍￎￏￒￓￔￕￖￗￚￛￜ￠￡￢￣￤￥￦'
    '￨￩￪￫￬￭￮'
)

    def __init__(self) -> None:
        self.__compose_map_1: IntToCharDictionary = IntToCharDictionary()
        self.__compose_map_2: StringToCharDictionary = StringToCharDictionary()
        values = self.__keys.split("\t")
        raw = self.__values.encode("utf-16-le", "surrogatepass")
        units = [chr(int.from_bytes(raw[i:i + 2], "little")) for i in range(0, len(raw), 2)]
        for i in range(len(values)):
            self.add_compose_map(values[i], units[i])