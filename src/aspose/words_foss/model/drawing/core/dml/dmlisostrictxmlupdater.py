from aspose.foundation.xml.ixmlupdater import IXmlUpdater
from aspose.words_foss.model.nrx.docxnamespaces import DocxNamespaces


class DmlIsoStrictXmlUpdater(IXmlUpdater):
    def __init__(self, toIsoStrict: bool) -> None:
        self.__to_iso_strict: bool = toIsoStrict

    def replace_namespace(self, namespaceUrl: str) -> str:
        if self.__to_iso_strict:
            return DocxNamespaces.to_iso_strict(namespaceUrl)
        return DocxNamespaces.to_iso_transitional(namespaceUrl)