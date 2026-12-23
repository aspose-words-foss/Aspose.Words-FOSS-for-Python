from aspose.foundation.xml.anyxmltexthandling import AnyXmlTextHandling

TextAndSignificant: AnyXmlTextHandling = (
    AnyXmlTextHandling.Text | AnyXmlTextHandling.SignificantWhitespace
)

TextAndSignificantAndIgnorable: AnyXmlTextHandling = (
    AnyXmlTextHandling.Text
    | AnyXmlTextHandling.SignificantWhitespace
    | AnyXmlTextHandling.Whitespace
)

All: AnyXmlTextHandling = (
    AnyXmlTextHandling.Text
    | AnyXmlTextHandling.SignificantWhitespace
    | AnyXmlTextHandling.Whitespace
    | AnyXmlTextHandling.ProcessingInstruction
    | AnyXmlTextHandling.EntityReference
)