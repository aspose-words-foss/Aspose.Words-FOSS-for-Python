from aspose.foundation.bidi.bidiparagraph import BidiParagraph
from dotnet.encoding import StringBuilder


def logical_to_visual(logicalString: str) -> str:
    pars = BidiParagraph.split_string_to_paragraphs(logicalString)
    sb = StringBuilder()
    for p in pars:
        sb.append(p.bidi_text)
    return sb.to_string()